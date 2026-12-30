# assemblome on Linux

From the download to the first answer, on your own computer or on a server, and how it stays awake there.

You need Linux on Intel, AMD or ARM with 64 bits, with glibc 2.28 or newer: Debian 10, Ubuntu 20.04, Fedora 29, RHEL 8 and what came after. Alpine and other systems with musl have no glibc, and assemblome doesn't run there. You don't need `sudo` for assemblome itself.

## Start it

Paste this into a terminal:

```sh
f=assemblome-$(uname -s | sed 's/Darwin/macos/;s/Linux/linux/')-$(uname -m | sed 's/aarch64/arm64/')
curl -fL -o "$f" "https://github.com/SauersML/assemblome-releases/releases/latest/download/$f" && chmod +x "$f" && "./$f"
```

On a server, read [the part on servers](#on-a-server) first. If there is no `curl`: `sudo apt update && sudo apt install curl` on Debian and Ubuntu.

1. You read who will live here and where, and it asks for a key for a model. [Keys and money](keys-and-money.md) says which one to take and what it costs.
2. On a desktop, Enter opens the page for the key. Over ssh no browser can open: open the address on your own computer instead.
3. Make a key there, copy it, paste it into the terminal and press Enter. You see only how many characters have arrived, never the key. It is tried with one very short request.
4. It asks whether you want to type `assemblome` in any folder. Enter says yes. If your shell doesn't look in the right folder yet, it shows the line that helps, and with zsh or bash it offers to add it for you. After a yes to that, open a new terminal.
5. Your agent may speak first. When you read "Say something, or /help", write something and press Enter.

`/quit` ends it, and `assemblome` brings your agent back. What was said stays.

## If it doesn't start

**"A safe connection needs OpenSSL, and there is none here that I can use."** Your key is kept all the same. Install OpenSSL, start again, and write something: the old message may still stand there, but now you get an answer. On Debian and Ubuntu:

```sh
sudo apt update && sudo apt install openssl ca-certificates
```

On Fedora and RHEL:

```sh
sudo dnf install openssl ca-certificates
```

**"assemblome: command not found".** Log out and in again: many systems look in `~/.local/bin` only when it was there at the login. If that doesn't help, type this once, and then open a new terminal:

```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
```

That is for bash. [Other shells](trouble.md#command-not-found) have a line of their own. Until then this starts it:

```sh
~/.local/bin/assemblome
```

**The shell says "not found" or "No such file", although the file is there.** Then the system probably has no glibc, as on Alpine.

**It names a version of `GLIBC` that isn't found.** Then the system is too old. This shows your version, which has to be 2.28 or more:

```sh
ldd --version
```

**The download ends with error 404.** There is no file for your processor, for example for one with 32 bits. `uname -m` has to say `x86_64`, `aarch64` or `arm64`.

## On a server

**Don't run it as root.** The agent can do on that computer whatever you can do, and it runs commands without asking first. Make an account of its own for it, here called `robin`, without `sudo`:

```sh
sudo adduser robin
```

On Fedora and RHEL that sets no password. If `robin` should log in with one, and not with an ssh key, type this as well:

```sh
sudo passwd robin
```

If you log in with an ssh key, these two lines let the same key in for `robin`:

```sh
sudo install -d -m 700 -o robin -g robin /home/robin/.ssh &&
sudo install -m 600 -o robin -g robin ~/.ssh/authorized_keys /home/robin/.ssh/
```

Then log in as `robin`, with `ssh robin@SERVER` and not with `su`, and paste the lines from [above](#start-it).

Many servers go by UTC. If "tomorrow at eight" should mean your eight o'clock, set the clock, with your own place in the line:

```sh
sudo timedatectl set-timezone Europe/Vienna
```

## Awake when you log out

Without this, your agent ends when you close the terminal or the ssh connection breaks. Have one conversation first, `/quit`, then:

```sh
assemblome service install
```

At its end it says what happens when you log out:

- **"The agent stays awake when you log out, and it starts with the computer."** That is all.
- **It says that the computer refused.** Then somebody who may use `sudo` types this once, with the name of the account. Nothing has to be installed again after that:

  ```sh
  sudo loginctl enable-linger robin
  ```

- **"The systemd that looks after your own services isn't there."** That happens after `su` or `sudo`. Log in as that user directly, and type it there. In many containers there is no systemd at all.

From then on:

```sh
assemblome                   # talk to it; /quit only takes you out again
assemblome service status    # is it awake, and since when
assemblome service stop      # let it sleep, also after a restart
assemblome service start     # wake it up
assemblome service remove    # no service any more; conversations stay
```

A laptop that sleeps puts its agent to sleep, too.

## The page of a server, in your own browser

On your own computer:

```sh
ssh -L 7340:127.0.0.1:7340 robin@SERVER
```

In the window that this opens, while the agent is awake:

```sh
assemblome page
```

It shows an address that is good once. Open it in your browser, and leave the ssh window open. If the address has another number than 7340, begin again with that number in both places. Nothing has to be opened in the firewall. For your phone there is [a page of its own](phone.md).

## Update and remove

[A page of its own](update-and-leave.md) has the lines for both.

## If something is wrong

```sh
assemblome doctor
```

It says what is wrong and what helps. More: [when something is wrong](trouble.md).
