# assemblome

An AI agent that lives in your terminal and remembers you from day to day. One file, written by hand in assembly.

## Install (Mac or Linux)

Paste this into a terminal:

```sh
f=assemblome-$(uname -s | sed 's/Darwin/macos/;s/Linux/linux/')-$(uname -m | sed 's/aarch64/arm64/')
curl -fL -o "$f" "https://github.com/SauersML/assemblome-releases/releases/latest/download/$f" && chmod +x "$f" && "./$f"
```

It asks for an API key for your model (Claude, OpenAI, Gemini or OpenRouter), and offers to let you type `assemblome` in any folder. Say yes to that. After that, `assemblome` brings your agent back, `/help` shows what there is, and `/quit` ends it.

You need macOS 11 or newer, or Linux with glibc 2.28 or newer and OpenSSL.

## Install (Windows)

Windows 10 (version 1809) or newer, on an Intel or AMD processor. Paste this into PowerShell:

```powershell
curl.exe -fL -o assemblome.exe https://github.com/SauersML/assemblome-releases/releases/latest/download/assemblome-windows-x86_64.exe
if ($?) { .\assemblome.exe }
```

If you download it with a browser instead, Windows warns that it doesn't know the publisher: "More info", then "Run anyway". Windows is new since 0.2.5, so please tell us what goes wrong.

## Good to know

- The agent can do on your computer whatever you can do, and runs commands without asking first. If that worries you, give it a user account of its own.
- You pay the model's company for what you use. A new home stops at 20 dollars a day. `/usage` shows the cost so far.
- What you write goes to that company. The conversation and the key stay in `~/.assemblome`.
- If something is wrong, type `assemblome doctor`.

The [releases page](../../releases) has all files and their checksums, and `INSTALL.txt` has the longer instructions.
