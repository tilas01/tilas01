# tilas01

**Developer building practical, privacy-focused software.**

<a href="https://tilas01.github.io/tilas01/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://tilas01.github.io/tilas01/summary-dark.svg">
    <img src="https://tilas01.github.io/tilas01/summary-light.svg" width="100%" alt="My GitHub summary and most used languages">
  </picture>
</a>

<sub>Refreshed every 30 minutes from public data by a GitHub Action and served from <a href="https://tilas01.github.io/tilas01/">my own GitHub Pages site</a>, where the newest build always loads. No third party stats servers.</sub>

<sub><a href="#veilvoice">VeilVoice</a> &nbsp;·&nbsp; <a href="#contributions">Contributions</a></sub>

tilas01 is a pseudonym, and a deliberate one. I see privacy as a right, so I keep my real name out of my work, but that has never stopped me from sharing it. I write code in the open, publish my repositories and contribute back to the projects I rely on, all under this name.

I mostly write Rust, and I've also worked with Python, C and C++. Most of my time is spent on Unix-like systems.

## VeilVoice

<table>
  <tr>
    <td width="120" align="center">
      <a href="https://github.com/tilas01/veilvoice"><img src="assets/veilvoice-mark.png" width="92" alt="VeilVoice icon"></a>
    </td>
    <td>
      <a href="https://github.com/tilas01/veilvoice"><b>VeilVoice</b></a> is my main project: irreversible voice de-identification. It removes the voiceprint from a recording and keeps the words, so speech can still be transcribed but not traced back to a voice.
      <ul>
        <li>Runs fully offline, on your own machine</li>
        <li>Written in Rust with no <code>unsafe</code> code</li>
        <li>Optional tamper protection with <a href="https://github.com/tilas01/veilvoice-integrity-protection-service">VeilVoice IPS</a></li>
      </ul>
      <sub><a href="https://veilvoice.dev/">veilvoice.dev</a> &nbsp;·&nbsp; <a href="https://github.com/tilas01/veilvoice">Repository</a> &nbsp;·&nbsp; <a href="https://github.com/tilas01/veilvoice-website">Website source</a></sub>
    </td>
  </tr>
</table>

> [!NOTE]
> My older repositories written for outdated Python versions are no longer maintained. They were learning projects, and I keep them public for reference only.

## Contributions

- **[Ventoy-Reproducible](https://github.com/tilas01/Ventoy-Reproducible)** is my fork of Ventoy that takes on the binaries it ships precompiled. Instead of asking you to trust those blobs, it compiles them from source with GitHub Actions, builds each one twice to show the result is reproducible, and publishes a signed manifest that names every file, including the ones that can't be rebuilt yet. [Read more](https://tilas01.github.io/Ventoy-Reproducible/).
- **[arch-guides-all](https://github.com/tilas01/arch-guides-all)** is a set of step by step Arch Linux install guides. It covers a plain install, full disk encryption with LUKS, LVM on LUKS and dual booting with Windows under VeraCrypt, with an optional setup for the suckless dwm desktop.

<sub>My commits are signed with my GPG key <code>E0DB873637446902811247AD1F67D660E97AC96E</code>. This README is signed too: import <a href="tilas01.asc">my public key</a> and run <code>gpg --verify README.md.asc README.md</code>.</sub>
