# assemblome on Windows

From the download to the first answer, and what helps when something is in the way.

You need Windows 10, version 1809 or newer, or Windows 11, on an Intel or AMD processor. There is no file for ARM: Windows 11 may be able to run this one there, but nobody has tried. You don't need administrator rights.

Windows is new here since 0.2.5 and has been used far less than Mac and Linux. If something goes wrong, please [tell us](../../../issues), but never with a key in it.

## Start it

Open the start menu, type `powershell`, and open **Windows PowerShell**. Paste these two lines with a right click, and press Enter:

```powershell
curl.exe -fL -o assemblome.exe https://github.com/SauersML/assemblome-releases/releases/latest/download/assemblome-windows-x86_64.exe
if ($?) { .\assemblome.exe }
```

The first line downloads the program into the folder you are in, which in a new window is your own, `C:\Users\YOU`. The second one starts it.

**With a browser instead:** take `assemblome-windows-x86_64.exe` from the [releases page](../../../releases/latest) and double-click it. Windows asks more questions then:

1. The browser may hold the file back. In Edge, open the list of downloads: the three dots beside the file, *Keep*, *Show more*, *Keep anyway*. Other browsers have words of their own.
2. A blue window says "Windows protected your PC". Click the small *More info*, then *Run anyway*. It asks because the program isn't signed with a certificate that Windows knows.

**There is no *Run anyway*?** On a computer of a company, a rule may forbid it: ask whoever looks after it. On some newer Windows 11, Smart App Control lets no unsigned program through and has no exception for a single one. assemblome doesn't run there for now. We don't advise you to turn that protection off for one program.

## The first answer

1. The window says who will live here and where, and asks for a key for a model. [Keys and money](keys-and-money.md) says which one to take and what it costs.
2. Press Enter, and the page for the key opens in your browser. Make a key there and copy it.
3. Go back to the window with assemblome and paste the key with Ctrl+V or **one** right click. You see only how many characters have arrived, never the key. In the old console window a small menu opens: take *Paste*. Press Enter.
4. The key is tried with one very short request. If it is wrong, you are asked again.
5. When you read "Say something, or /help", write something and press Enter.

`/quit` ends it. What was said stays.

## The next time

Open PowerShell again and type:

```powershell
.\assemblome.exe
```

**"assemblome is not recognized"?** Type it with `.\` in front, as above, in the folder where the file is. After the lines from above that is the folder in which PowerShell begins.

**To type just `assemblome` in any folder,** Windows has to know where the program is. The program can't do that by itself on Windows yet:

1. Make a folder for it, for example `C:\Users\YOU\assemblome`, and move `assemblome.exe` there. If you downloaded it with a browser, give it that name first.
2. Open the start menu, type `environment variables`, and open *Edit environment variables for your account*.
3. Choose *Path*, *Edit*, *New*, and enter that folder. Close everything with *OK*.
4. Open a new PowerShell window. The old ones don't know it yet.

On the other pages, `assemblome` stands for whatever you type: `.\assemblome.exe`, as long as you haven't done this.

## Good to know on Windows

- **OpenSSL isn't needed.** assemblome uses what Windows brings, also for the certificates and the proxy of a company.
- **The agent's commands run in Windows PowerShell,** with your rights and without asking first. If that worries you, give it a Windows account of its own.
- **Use Windows Terminal or PowerShell,** not the window of Git Bash. assemblome can't ask you anything there.
- **Where it is:** conversations and keys are in `%USERPROFILE%\.assemblome`. You can move the program without losing any of it.
- **Pasting:** Ctrl+V or a right click, both where you are asked for a key and where you write to your agent. In the old console window, a right click at the question for the key opens a menu: take *Paste*. Several lines stay one message, and Enter sends it.
- **To mark text with the mouse in the old console window,** press Ctrl+S first, and once more when you are done.
- **One window at a time.** If your agent is open in one window and you start assemblome in a second one, the second says that it is awake already, and ends at once. Your agent stays in the first window, and nothing is lost.
- **A file `.env`** in the folder where you start assemblome is read, too. Keep that in mind if you start it among your downloads.

## Awake without a window

```powershell
.\assemblome.exe service install
```

Do this after the first conversation. The agent then starts when you log in, and **ends when you log out**. On Windows it can't run while nobody is logged in, and it sleeps while the computer sleeps.

`.\assemblome.exe service status` says how it is, and `.\assemblome.exe service remove` takes that back. The conversations stay.

## Update and remove

[A page of its own](update-and-leave.md) has the lines for both.

## If something is wrong

```powershell
.\assemblome.exe doctor
```

It says what is wrong and what helps. More: [when something is wrong](trouble.md).
