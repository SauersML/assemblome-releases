# A newer version, a copy, and how to leave

## Update

assemblome doesn't look for newer versions by itself. The [releases page](../../../releases) shows the newest one and what is new in it. Every conversation stays.

**On a Mac or Linux:** end your agent with `/quit`. If it runs from the downloaded file and is still open, it goes on, but the lines below fail: with "killed" on a Mac, with "Text file busy" on Linux. After `/quit` the same lines work.

```sh
f=assemblome-$(uname -s | sed 's/Darwin/macos/;s/Linux/linux/')-$(uname -m | sed 's/aarch64/arm64/')
curl -fL -o "$f" "https://github.com/SauersML/assemblome-releases/releases/latest/download/$f" && chmod +x "$f" && "./$f" install
```

These are the install lines with the word `install` at the end. It puts the new version in the place of the old one. Now type `assemblome`. This shows which one you have:

```sh
assemblome --version
```

If you want the version before back, this brings it, from 0.3.6 on. End your agent first, and afterwards start it with `assemblome`. What was said stays.

```sh
assemblome update back
```

**On Windows:** end your agent with `/quit`, go to the folder where `assemblome.exe` is, and download the new one over it. While it still runs, that fails with "Permission denied", and nothing is changed.

```powershell
curl.exe -fL -o assemblome.exe https://github.com/SauersML/assemblome-releases/releases/latest/download/assemblome-windows-x86_64.exe
.\assemblome.exe --version
```

If you want the version before back, end your agent with `/quit` and download that one over it in the same way. The number in the address says which one, here 0.3.7. What was said stays. `update back` can't do that here, because the old file is gone once the new one lies in its place.

```powershell
curl.exe -fL -o assemblome.exe https://github.com/SauersML/assemblome-releases/releases/download/v0.3.7/assemblome-windows-x86_64.exe
```

**If your agent runs as a service,** don't quit it. On a Mac or on Linux, paste this in a terminal:

```sh
curl -fLO https://github.com/SauersML/assemblome-releases/releases/latest/download/update-service.sh && sh update-service.sh
```

[This small script](https://github.com/SauersML/assemblome-releases/releases/latest/download/update-service.sh) fetches the new version and installs it with the words your service was installed with, such as `--recipe`. A question may come. Without a yes to what your agent can't do without, the old version goes on. For another home, put its folder at the end: `sh update-service.sh ~/.assemblome-heron`.

On Windows, don't quit it either. Go to the folder where `assemblome.exe` is, and paste this into PowerShell (in cmd, type `powershell` first):

```powershell
curl.exe -fLO https://github.com/SauersML/assemblome-releases/releases/latest/download/assemblome-windows-x86_64.exe
curl.exe -fLO https://github.com/SauersML/assemblome-releases/releases/latest/download/SHA256SUMS
(Get-Content SHA256SUMS) -contains "$((Get-FileHash assemblome-windows-x86_64.exe).Hash.ToLower())  assemblome-windows-x86_64.exe"
cmd /c "assemblome.exe update install > update.txt 2>&1"
notepad update.txt
```

If you installed the service with `--data`, name the same folder in the fourth line, too, without a `\` at its end:

```powershell
cmd /c "assemblome.exe --data ""C:\Users\you\my agent"" update install > update.txt 2>&1"
```

The third line has to say `True`. If it says `False`, stop here and paste the lines again. The agent goes on meanwhile. `update install` changes nothing yet. It shows a line that begins with `NEW`. Copy that whole line from the text, put `.\assemblome-windows-x86_64.exe` in place of `NEW`, and press Enter. If a question comes, Enter says yes, and Esc says no.

On every system your agent finishes what it is doing, and then the new version takes over. If that can't start, the old one comes back by itself. `assemblome update back` goes back later, too. If a tool server is missing afterwards, [this helps](trouble.md#a-tool-server-doesnt-start).

**A second agent,** such as heron, has a program of its own. Add `--data ~/.assemblome-heron` right behind the name of the program. `update-service.sh` takes only the folder, as shown above.

**If you come from 0.3.0 or older,** read "Before you update" in the [notes of 0.3.1](https://github.com/SauersML/assemblome-releases/releases/tag/v0.3.1) first.

## Take what was said with you

This writes the whole conversation, with memories and settings, into a new folder. There is a page for each day that you can read, and files for other programs. Keys aren't in it.

```sh
assemblome export ~/all-that-was-said
```

For heron: `assemblome --data ~/.assemblome-heron export ~/heron-said`.

## Remove it

**This deletes every conversation and the keys for good.** If you want to keep what was said, export it first. All your agents are here:

```sh
ls -d ~/.assemblome*
```

1. If you made a service of it, take that away. If not, `/quit` is enough:

   ```sh
   assemblome service remove
   ```

   For each other agent with a service: `assemblome --data ~/.assemblome-heron service remove`.

2. Then the files. If you have other agents, delete their folders in the same way as `~/.assemblome`.

   On a Mac:

   ```sh
   rm ~/.local/bin/assemblome
   rm -rf ~/.assemblome
   rm -rf ~/Library/"Application Support"/assemblome
   ```

   On Linux:

   ```sh
   rm ~/.local/bin/assemblome
   rm -rf ~/.assemblome
   rm -rf ~/.local/share/assemblome ~/.local/state/assemblome
   ```

   If you had made a service of it, it has also asked that your services run while you are logged out. If nothing else of yours needs that: `loginctl disable-linger`

   On Windows, in PowerShell. Then delete `assemblome.exe` as well:

   ```powershell
   Remove-Item -Recurse "$env:USERPROFILE\.assemblome", "$env:LOCALAPPDATA\assemblome"
   ```

3. **Switch the key off** where you got it, if nothing else uses it.

The file that you downloaded can go, too. If you delete only `~/.assemblome` and leave the last line out, the next start believes that somebody still lives here and only their folder is missing. What your agent has written into other folders stays.
