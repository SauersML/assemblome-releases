#!/usr/bin/env python3
"""Can somebody on Windows get from the first start to the first answer?

    python smoke_screen.py PROGRAM.exe

smoke.py looks at the program without its screen. This opens real console
windows, starts the program in PowerShell 5, PowerShell 7 and cmd as a person
would, presses keys, and reads what stands in the window.

As in smoke.py nothing costs money or leaves this computer: the stand-in from
there answers, the key is a pretend one, and each home is a folder that is thrown
away at the end. While it runs, console windows open. Leave them alone.

Each check is one line: PASS, FAIL, or KNOWN for a fault that is listed in KNOWN
below. Under FAIL and KNOWN stands why, and the window without its empty rows. What
needs a check that failed isn't tried. The exit code is 0 only when nothing failed.

It needs Windows, Python 3.8 or newer, and smoke.py beside it.
"""

import argparse
import ctypes
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

from smoke import PRETEND_KEY, Model, Wrong, surroundings

SHELLS = (("PowerShell 5", "powershell.exe -NoLogo -NoProfile"),
          ("PowerShell 7", "pwsh.exe -NoLogo -NoProfile"),
          ("cmd", "cmd.exe /d"))
KNOWN = {"a second window"}     # faults that are known and not mended yet: they don't count as failures
WRONG_KEY = "sk-ant-wrong-0123456789"
START = ".\\assemblome.exe"

if os.name == "nt":
    from ctypes import wintypes
    import msvcrt

    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel.CreateFileW.restype = wintypes.HANDLE

    class Key(ctypes.Structure):
        _fields_ = [("down", wintypes.BOOL), ("repeat", wintypes.WORD), ("code", wintypes.WORD),
                    ("scan", wintypes.WORD), ("char", wintypes.WCHAR), ("state", wintypes.DWORD)]

    class Event(ctypes.Structure):
        _fields_ = [("kind", wintypes.WORD), ("key", Key)]

    class Buffer(ctypes.Structure):
        _fields_ = [("size", wintypes._COORD), ("cursor", wintypes._COORD), ("colour", wintypes.WORD),
                    ("window", wintypes.SMALL_RECT), ("most", wintypes._COORD)]


class Window:
    """A console window with a shell in it. This process can be at one console at a time, and goes to the one it needs."""

    at = None

    def __init__(self, shell, folder, env):
        kernel.FreeConsole()
        if not kernel.AllocConsole():
            raise ctypes.WinError(ctypes.get_last_error())
        Window.at = self
        self.open()
        for handle in (self.keys, self.cells):
            kernel.SetHandleInformation(handle, 1, 1)
        keys, cells = msvcrt.open_osfhandle(self.keys.value, os.O_RDONLY), msvcrt.open_osfhandle(self.cells.value, 0)
        self.shell = subprocess.Popen(shell, cwd=folder, env=env, stdin=keys, stdout=cells, stderr=cells)
        self.until(r">\s*$", 40, "the shell never showed its prompt")

    def open(self):
        def file(name):
            return wintypes.HANDLE(kernel.CreateFileW(name, 0xC0000000, 3, None, 3, 0, None))
        self.keys, self.cells = file("CONIN$"), file("CONOUT$")

    def here(self):
        if Window.at is not self:
            kernel.FreeConsole()
            Window.at = None
            if not kernel.AttachConsole(self.shell.pid):
                raise Wrong("the window is gone")
            self.open()
            Window.at = self

    def text(self):
        self.here()
        seen, rows = Buffer(), []
        kernel.GetConsoleScreenBufferInfo(self.cells, ctypes.byref(seen))
        for y in range(seen.window.Top, seen.window.Bottom + 1):
            row, got = ctypes.create_unicode_buffer(seen.size.X + 1), wintypes.DWORD()
            kernel.ReadConsoleOutputCharacterW(self.cells, row, seen.size.X, wintypes._COORD(0, y), ctypes.byref(got))
            rows.append(row.value.rstrip())
        text = "\n".join(rows).strip()
        for key in (PRETEND_KEY, WRONG_KEY):
            if key[7:19] in "".join(text.split()):
                raise Wrong("the key stands in the window")
        return text

    def modes(self):
        """How the console treats keys and text. The program changes that, and has to put it back."""
        self.here()
        found = []
        for handle in (self.keys, self.cells):
            mode = wintypes.DWORD()
            kernel.GetConsoleMode(handle, ctypes.byref(mode))
            found.append(mode.value)
        return found

    def until(self, pattern, seconds, wrong):
        end = time.monotonic() + seconds
        while not re.search(pattern, self.text()):
            if time.monotonic() > end:
                raise Wrong("%s (waited %d seconds)" % (wrong, seconds))
            time.sleep(0.1)

    def press(self, char, code=0, state=0):
        self.here()
        for down in (1, 0):
            event, done = Event(1, Key(down, 1, code, 0, char, state)), wintypes.DWORD()
            kernel.WriteConsoleInputW(self.keys, ctypes.byref(event), 1, ctypes.byref(done))

    def type(self, words):
        for char in words:
            self.press(char)
            time.sleep(0.005)

    def enter(self, words=""):
        self.type(words)
        self.press("\r", 0x0D)

    def back(self):
        self.press("\b", 0x08)

    def escape(self):
        self.press("\x1b", 0x1B)

    def ctrl_c(self):
        self.press("\x03", 0x43, 8)

    def close(self):
        """The shell and what runs in it. The window goes with them."""
        if Window.at is self:
            kernel.FreeConsole()
            Window.at = None
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(self.shell.pid)], stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class Screen:
    def __init__(self, name, shell, program, folder, model):
        self.name, self.shell, self.model = name, shell, model
        # What many homes on Windows have in their name, and a program may stumble over.
        self.home = folder / name / "Jörg Müller"
        self.home.mkdir(parents=True)
        shutil.copy(program, self.home / "assemblome.exe")
        self.env = surroundings(self.home, model)
        # The shells find their modules by themselves, and the key is what the program has to ask for.
        for name in ("ANTHROPIC_API_KEY", "TERM", "PSMODULEPATH"):
            self.env.pop(name, None)
        self.windows = []

    def window(self):
        self.windows.append(Window(self.shell, self.home, self.env))
        return self.windows[-1]

    def at_prompt(self, window):
        """Letters typed at the prompt can be seen and taken away. Gives back the console's modes then."""
        window.until(r">\s*$", 15, "the prompt didn't come back")
        window.type("abc")
        window.until(r">\s*abc$", 20, "what is typed at the prompt can't be seen")
        modes = window.modes()      # only now, as a shell sets them when it begins to read a line
        for _ in "abc":
            window.back()
        window.until(r">\s*$", 10, "Backspace doesn't work at the prompt")
        return modes

    def as_before(self, window):
        now = self.at_prompt(window)
        if now != self.before:
            raise Wrong("the console isn't as it was: %s before, %s now" % (self.before, now))

    def checks(self):
        yield "the first start asks for the key", self.asks
        yield "the key stays hidden, and Esc puts it off", self.hidden
        yield "a wrong key is refused, and asked for again", self.wrong
        yield "the right key, and the first answer", self.answer
        yield "/quit, and the console is as before", self.quit
        yield "coming back finds the conversation", self.again
        yield "a second window", self.second
        yield "Ctrl+C, and the console is as before", self.ctrl_c

    def asks(self):
        self.first = self.window()
        self.before = self.at_prompt(self.first)
        self.first.enter(START)
        self.first.until(r"nobody sees it[\s\S]*later:$|>\s*$", 30, "no question for the key")
        self.first.until(r"later:$", 2, "it ended without asking for the key")

    def hidden(self):
        self.first.type("abcdef")
        self.first.until(r"later: 6 characters$", 10, "it doesn't say how many characters have arrived")
        for _ in "abcdef":
            self.first.back()
        self.first.until(r"later:$", 10, "Backspace doesn't take them away")
        self.first.escape()
        self.first.until(r"The next start asks again", 10, "Esc doesn't end it")
        self.as_before(self.first)

    def wrong(self):
        self.first.enter("cls")
        self.first.until(r"\A\S[^\n]*>$", 20, "the window wasn't cleared")
        self.first.enter(START)
        self.first.until(r"later:$", 30, "the next start doesn't ask again")
        self.first.enter(WRONG_KEY)
        self.first.until(r"didn't take that key[\s\S]*later:$", 30, "it doesn't say that the key is wrong")

    def answer(self):
        self.first.enter(PRETEND_KEY)
        self.first.until(r"Say something", 40, "the screen didn't open")
        self.model.rule("Grüße aus " + self.name, "Grüße zurück an " + self.name)
        self.first.enter("Grüße aus " + self.name)
        self.first.until("Grüße zurück an " + self.name, 30, "the answer didn't come")

    def quit(self):
        self.first.enter("/quit")
        self.as_before(self.first)

    def again(self):
        self.first.enter(START)
        self.first.until("Grüße zurück an " + self.name + r"[\s\S]*Say something", 40, "what was said isn't there")

    def second(self):
        other = self.window()
        other.enter(START)
        other.until(r"who was awake already|Say something", 30, "it didn't start beside the first window")
        time.sleep(3)
        if re.search(r">\s*$", other.text()):
            raise Wrong("it ended by itself, no key was pressed")
        self.model.rule("Second window of " + self.name, "Both of " + self.name + " are heard")
        other.enter("Second window of " + self.name)
        other.until("Both of " + self.name + " are heard", 30, "the second window got no answer")

    def ctrl_c(self):
        self.first.until("Say something", 10, "the first window isn't open any more")
        self.first.ctrl_c()
        self.as_before(self.first)

    def run(self):
        failed, broken = 0, None
        try:
            for what, check in self.checks():
                begun, known = time.monotonic(), what in KNOWN
                if broken:
                    print("----  %s: %s, not tried, as it needs: %s" % (self.name, what, broken))
                    continue
                try:
                    check()
                except (Wrong, OSError) as error:
                    print("%s %s: %s\n      %s" % ("KNOWN" if known else "FAIL ", self.name, what, error))
                    for number, window in enumerate(self.windows, 1):
                        try:
                            shown = window.text()
                        except (Wrong, OSError) as gone:
                            shown = "not shown: %s" % gone
                        print("      window %d:" % number)
                        print("\n".join("      | " + row for row in shown.splitlines() if row))
                    if not known:
                        failed, broken = failed + 1, what
                else:
                    print("PASS  %s: %s (%.1f s)%s" % (self.name, what, time.monotonic() - begun,
                                                      ". It is mended, so take it out of KNOWN" if known else ""))
                sys.stdout.flush()
        finally:
            for window in self.windows:
                window.close()
        return failed


def main():
    words = argparse.ArgumentParser(description="Can somebody on Windows get from the first start to the first answer?")
    words.add_argument("program", type=pathlib.Path, help="the program to try")
    given = words.parse_args()
    if os.name != "nt":
        words.error("this is for Windows")
    if not given.program.is_file():
        words.error("there is no such file: %s" % given.program)
    if sys.stdout.isatty():
        # This process leaves its console for the ones it opens. Another one stays and passes on what is said.
        inner = subprocess.Popen([sys.executable, "-X", "utf8", __file__, str(given.program)], stdin=subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        for line in inner.stdout:
            print(line.decode("utf-8", "replace").rstrip())
        return inner.wait()
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    folder = pathlib.Path(tempfile.mkdtemp(prefix="smoke-")).resolve()
    model = Model()
    model.refused.add(WRONG_KEY)
    try:
        failed = sum(Screen(name, shell, given.program.resolve(), folder, model).run() for name, shell in SHELLS)
    finally:
        shutil.rmtree(folder, ignore_errors=True)
    print("%d failed" % failed if failed else "All of it works, but for what is KNOWN.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
