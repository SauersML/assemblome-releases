# Your agent on your phone

You see the same conversation on your phone, and can write there. assemblome has to run on your computer, and the computer must not sleep.

**The phone needs a way to your computer.** assemblome doesn't open one by itself: its page can only be reached on the computer it runs on. The simplest way is [Tailscale](https://tailscale.com), which connects your own devices with each other.

1. Install Tailscale on the computer and on the phone, and sign in on both with the same account.
2. In your conversation with your agent, type:

   ```
   /page phone kitchen
   ```

   `kitchen` is a name for the phone, so take any you like. The first time, you read which command to type, with the right number in it.
3. Open a second terminal on the computer and type that command. It looks like this, but **take the number that you have read:**

   ```sh
   tailscale serve --bg localhost:7340
   ```

   It answers with an address that begins with `https://`. If Tailscale says that something has to be turned on first, follow its link.
4. Back in the conversation, give that address to the page, once, with your own in place of this one:

   ```
   /page address https://YOUR-COMPUTER.YOUR-NETWORK.ts.net
   ```

5. Now again:

   ```
   /page phone kitchen
   ```

   A QR code appears. Point the camera of the phone at it and open the address. It is good once, and for ten minutes.

**As an icon:** in Safari it is *Share*, then *Add to Home Screen*; in Chrome the menu with the three dots. Open the icon within a week, or take it away and add it again.

## Keep it safe

- **Whoever has the phone can do everything there that you can,** also run commands on your computer through your agent. Lock the phone.
- **The phone is lost?** On the computer, `/page phones` shows which phones may come in, and this shuts one out:

  ```
  /page forget kitchen
  ```

- **Never use `tailscale funnel` for this.** With that, everybody on the internet could knock at the page.
- **Don't send the address through a messenger.** Many open it first to show a preview, and then it is used up. The camera is the surest way.

## It doesn't open

- **The computer sleeps, or assemblome has ended.** It has to be awake. On Linux, a [service](linux.md#awake-when-you-log-out) keeps it awake without a window.
- **Tailscale is off** on one of the two.
- **The page has moved.** If another program had its place, it takes the next free number. `/page phone kitchen` then doesn't help by itself: `/page` says the number now, and `tailscale serve --bg localhost:NUMBER` leads there.
- **To end all of it:** `/page address off`, and `tailscale serve reset` in a terminal. The second one ends everything that you have opened with `tailscale serve`.
