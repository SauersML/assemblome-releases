#!/usr/bin/env python3
"""How can a script start in a PowerShell of its own without the long search for modules?

    python scripts_lab.py

An experiment for Windows, no test. Each way runs the same scripts as -File does, and the
exit code and the output are put beside each other. Every time is taken in a new, empty
account, because only there nothing has been written down about the modules.
"""

import os
import pathlib
import shutil
import subprocess
import tempfile
import time

LIMIT = 90
ALL_OF_IT = 270
BEGUN = time.monotonic()

SHELL = "powershell -NoProfile -ExecutionPolicy Bypass "
FILE = "& " + SHELL + "-File $env:LAB_SCRIPT; exit $LASTEXITCODE"
OWN = ("$env:PSModulePath=\"$PSHOME\\Modules\\Microsoft.PowerShell.Utility;"
       "$PSHOME\\Modules\\Microsoft.PowerShell.Management;$env:PSModulePath\"; ")
LOAD = ("Import-Module $PSHOME\\Modules\\Microsoft.PowerShell.Management,"
        "$PSHOME\\Modules\\Microsoft.PowerShell.Utility; ")
WAYS = {
    "file": FILE,
    "own two first": OWN + FILE,
    "system first": "$env:PSModulePath=\"$PSHOME\\Modules;$env:PSModulePath\"; " + FILE,
    "command": "& " + SHELL + "-Command '" + LOAD + "& $env:LAB_SCRIPT; if($?){exit 0}; exit $LASTEXITCODE'; exit $LASTEXITCODE",
}

SCRIPTS = {
    "ends well": "echo honk",
    "exit 7": "echo honk; exit 7",
    "exit 0 after a program with 5": "cmd /c exit 5; exit 0",
    "a program with 5 at the end": "echo honk; cmd /c exit 5",
    "a program with 5 in the middle": "cmd /c exit 5; echo honk",
    "throw": "echo honk; throw 'goose'",
    "throw after a program with 5": "cmd /c exit 5; throw 'goose'",
    "a mistake in the text": "echo honk; if (",
    "an error that stops": "cmd /c exit 0; $ErrorActionPreference='Stop'; Get-Item no-such-goose; echo never",
    "the same after a program with 5": "cmd /c exit 5; $ErrorActionPreference='Stop'; Get-Item no-such-goose; echo never",
    "an error at the end": "echo honk; Get-Item no-such-goose",
    "divided by nothing, and on": "$n=0; 1/$n; echo honk",
    "no such command": "no-such-goose; echo honk",
    "param and using": "using namespace System.Text\nparam($a='pond')\necho $a ([Encoding]::ASCII.WebName)",
    "where it lies": "Split-Path -Leaf $PSCommandPath; Split-Path -Leaf $PSScriptRoot",
    "ends the whole program": "echo honk; [Environment]::Exit(9)",
    "exit in a function": "function f { exit 6 }; f; echo never",
    "exit -1": "exit -1",
    "a module of Windows": "(Get-Command Get-FileHash).Source; (Get-Module).Name -join ' '",
}


def surroundings(home):
    env = {k: v for k, v in os.environ.items() if k.upper() not in (
        "USERPROFILE", "LOCALAPPDATA", "APPDATA", "TEMP", "TMP", "HOME", "PSMODULEANALYSISCACHEPATH")}
    for part in ("AppData/Local", "AppData/Roaming", "tmp"):
        (home / part).mkdir(parents=True, exist_ok=True)
    env.update(USERPROFILE=str(home), HOME=str(home), LOCALAPPDATA=str(home / "AppData" / "Local"),
               APPDATA=str(home / "AppData" / "Roaming"), TEMP=str(home / "tmp"), TMP=str(home / "tmp"))
    return env


def run(way, script, env, folder):
    file = folder / "script.ps1"
    file.write_text(script, encoding="utf-8")
    start = time.monotonic()
    try:
        done = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", WAYS[way]],
                              cwd=folder, env=dict(env, LAB_SCRIPT=str(file)), stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=LIMIT)
    except subprocess.TimeoutExpired:
        return time.monotonic() - start, None, "too late"
    return time.monotonic() - start, done.returncode, done.stdout.decode("utf-8", "replace").replace("\r", "").strip()


def main():
    top = pathlib.Path(tempfile.mkdtemp(prefix="lab-")).resolve()
    try:
        print("In a new, empty account:")
        for script in ("ends well", "where it lies", "no such command"):
            for way in WAYS:
                if time.monotonic() - BEGUN > ALL_OF_IT - LIMIT:
                    print("  no time was left for the rest")
                    break
                home = top / ("%s, %s" % (way, script))
                took, code, _ = run(way, SCRIPTS[script], surroundings(home), home)
                print("  %5.1f s  %-14s %s (exit code %s)" % (took, way, script, code), flush=True)
        print("\nBeside -File, with the surroundings of whoever started this:")
        folder = top / "same"
        folder.mkdir()
        for name, script in SCRIPTS.items():
            if time.monotonic() - BEGUN > ALL_OF_IT:
                print("  no time was left for the rest")
                break
            _, code, said = run("file", script, os.environ, folder)
            print("  %s: %s, %r" % (name, code, said[:300]))
            for way in list(WAYS)[1:]:
                _, other, text = run(way, script, os.environ, folder)
                if other != code:
                    print("      OTHER EXIT CODE  %s: %s, %r" % (way, other, text[:300]))
                elif text != said:
                    print("      other output     %s: %r" % (way, text[:300]))
            print(end="", flush=True)
    finally:
        shutil.rmtree(top, ignore_errors=True)


if __name__ == "__main__":
    main()
