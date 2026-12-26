#!/usr/bin/env python3
"""Where does the time go when a script for the shell runs on Windows?

    python script_lab.py PROGRAM

A measurement, no test. The script writes the time into a file at each of its steps, with .NET
alone, because a command of PowerShell could start the very search that is to be measured.
"""

import datetime
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time

import smoke

smoke.ALL_OF_IT = 420
OWN = ('$env:PSModulePath="$PSHOME\\Modules\\Microsoft.PowerShell.Utility;'
       '$PSHOME\\Modules\\Microsoft.PowerShell.Management;$env:PSModulePath"')
FILE = "& powershell -NoProfile -ExecutionPolicy Bypass -File $env:LAB_SCRIPT; exit $LASTEXITCODE"
FIRST = ("try{Import-Module $PSHOME\\Modules\\Microsoft.PowerShell.Management,"
         "$PSHOME\\Modules\\Microsoft.PowerShell.Utility -ErrorAction Ignore}catch{}\n")


def now():
    return datetime.datetime.now(datetime.timezone.utc).timestamp()


def script(marks, steps):
    lines = []
    for name, line in steps:
        if line:
            lines.append(line)
        lines.append("[IO.File]::AppendAllText('%s', '%s ' + [DateTime]::UtcNow.ToString('o') + \"`n\")" % (marks, name))
    return "\n".join(lines) + "\nexit 7\n"


def show(title, begun, marks, last, total):
    end = time.monotonic() + 60
    text = ""
    while time.monotonic() < end:       # the house may have answered before the script was over
        text = marks.read_text("utf-8") if marks.exists() else ""
        if last + " " in text:
            break
        time.sleep(0.2)
    print("\n%s: %.1f s until the answer" % (title, total))
    before = begun
    for line in text.splitlines():
        name, when = line.rsplit(" ", 1)
        at = datetime.datetime.fromisoformat(when[:26] + "+00:00").timestamp()
        print("  %6.2f s  %s" % (at - before, name))
        before = at
    sys.stdout.flush()


def main():
    program = pathlib.Path(sys.argv[1]).resolve()
    top = pathlib.Path(tempfile.mkdtemp(prefix="lab-")).resolve()
    lab = smoke.Smoke(program, program, top)
    call = "$null = & $env:ASSEMBLOME call run '{\\\"command\\\": \\\"echo inside\\\"}'"
    plain = [("its first line", ""), ("echo", "echo honk"), ("the call of a tool", call), ("echo again", "echo honk")]
    mended = [("its first line", ""), ("own two modules first", OWN)] + plain[1:]
    turned = [("its first line", ""), ("the call of a tool", call), ("echo", "echo honk"), ("echo again", "echo honk")]
    try:
        print("PSModulePath: " + os.environ.get("PSMODULEPATH", "not set"))
        print("\n== In the program. The first number is from the message to the script's first line")
        number = 0
        for home, runs in (("plain", (("a new home", plain), ("the same home, second script", plain),
                                      ("the same home, third script", plain))),
                           ("mended", (("another new home, own two modules first", mended),)),
                           ("turned", (("another new home, the call before echo", turned),))):
            house = lab.home(home, program)
            lab.house = house
            house.begin("--new")
            for title, steps in runs:
                number += 1
                marks = house.folder / ("marks-%d.txt" % number)
                begun = now()
                try:
                    _, took = lab.results("lab%d" % number, ("code_execution", {
                        "language": "shell", "code": script(marks, steps)}))
                except smoke.Wrong as error:
                    print("%s: %s" % (title, error))
                    took = now() - begun
                show(title, begun, marks, steps[-1][0], took)
            house.close()
        print("\n== PowerShell alone, started as the program does it, each time in a new home")
        steps = [("its first line", ""), ("echo", "echo honk"), ("echo again", "echo honk")]
        for turn in (1, 2):
            for title, way in (("as in 0.2.8", FIRST + FILE), ("own two modules first", FIRST + OWN + "; " + FILE)):
                home = top / ("%s %d" % (title, turn))
                env = smoke.surroundings(home, lab.model)
                marks, file = home / "marks.txt", home / "script.ps1"
                file.write_text(script(marks, steps), "utf-8")
                begun, start = now(), time.monotonic()
                done = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", way],
                                      cwd=home, env=dict(env, LAB_SCRIPT=str(file)), stdin=subprocess.DEVNULL,
                                      stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=90)
                show("%s, exit code %d" % (title, done.returncode), begun, marks, steps[-1][0], time.monotonic() - start)
    finally:
        for house in lab.houses:
            house.close()
        shutil.rmtree(top, ignore_errors=True)


if __name__ == "__main__":
    main()
