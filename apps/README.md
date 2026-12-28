# Apps rebuilt in Blood

MOR tested four apps on Macs with Apple silicon. Each has its own repository with a README that covers building, use and
known limits. These are first versions, and [Blood](https://github.com/anomalyco/blood) itself is pre-alpha.
We also list apps [by other people](#by-other-people).

[Back to MOR](../README.md) · [By other people](#by-other-people) · [Results](#results) · [Being built](#being-built) · [Ask for an app](../../../issues/new/choose)

## Developer tools

### [httpie-on-blood](../../../../httpie-on-blood)

A command line HTTP client with the request syntax and output of [HTTPie](https://github.com/httpie/cli) 3.2.4.

- **Status:** first version. On 154 command lines, 146 gave the same output, messages and exit code as HTTPie.
- **Missing:** sessions, `--download`, `--output`, `--stream`, `--compress`, `--chunked`, config file, plugins, digest
  authentication, `.netrc`, proxies, client certificates, HTTP/2 and other color styles.
- **Take care:** Blood's TLS has not been audited. Use HTTPie or curl for passwords and tokens.

### [git-crypt-on-blood](../../../../git-crypt-on-blood)

Encrypts chosen files in a git repository. It uses the same keys, encrypted files and git attributes as
[git-crypt](https://github.com/AGWA/git-crypt) 0.8.0, so a repository made with either tool opens with the other.

- **Status:** first version.
- **Missing:** files of 4 GiB or more, and Linux. Commands that git-crypt lists but has not built are missing here too.
- **Take care:** it has had no security audit. Use the original for real secrets, and keep a backup of your keys.

## Devices

### [usbfluxd-on-blood](../../../../usbfluxd-on-blood)

Shares iOS devices that are connected to other computers through one local socket, like
[usbfluxd](https://github.com/corellium/usbfluxd).

- **Status:** first version, tested with mock devices only.
- **Not tested:** a real iPhone or iPad, the system's own socket, running as root, IPv6 and long-term use.
- **Take care:** the protocol has no encryption or authentication. Use it only on networks you trust.

## Browsers

### [zen-browser-on-blood](../../../../zen-browser-on-blood)

A small browser with vertical tabs, workspaces and split view. It is inspired by
[Zen](https://github.com/zen-browser/desktop), but it is not a copy: it uses the Mac's WebKit, and Zen uses the engine of
Firefox.

- **Status:** first version. Don't use it as your main browser.
- **Missing:** downloads, file pickers, page dialogs, camera and microphone, find in page, address suggestions, history,
  bookmarks, site icons, moving tabs by dragging, and an app bundle. Firefox add-ons and Zen mods don't work.

## By other people

MOR did not build, test or measure these apps. The descriptions come from their READMEs on 26 December 2026.

### [Bloodshot](https://github.com/anomalyco/bloodshot)

A film studio from Anomaly. You write a film in Blood, from modeling 3D scenes and simulating motion to editing shots
and mixing sound. Each film compiles into a program that can render individual frames in any order.

- **Status:** early, version 0.1.0. The authors expect breaking changes before 1.0.
- **Needs:** Blood 0.0.23 to build from source. The authors provide builds for Apple silicon Macs and Linux x86_64.
- **License:** MIT.

To download Bloodshot on its own, run

```sh
git submodule update --init --checkout apps/bloodshot
```

### [Hemoglobin](https://github.com/G-man3207/Hemoglobin)

A web browser with its own engine written in Blood. You can give an AI agent access to your open tab or run the
browser without a window for scripts and tests. [Website](https://hemoglobin.io)

- The authors say some sites still fail and the browser has yet to undergo a security audit.
- Builds are available for Apple silicon Macs with macOS 15 or later and for Linux on arm64 or x86-64 with AVX2.
- Licensed under GPL-3.0.

To download Hemoglobin on its own, run

```sh
git submodule update --init --checkout apps/hemoglobin
```

### [venule](https://github.com/samar-58/venule)

A framework for phone apps by samar sayed. You write one app in Blood and it runs on iPhone and Android. It draws its own
interface with Metal and Vulkan, without JavaScript in the app. [Website](https://venule.dev)

- **Status:** early, version 0.0.4. Mostly tried on the iPhone simulator and the Android emulator.
- **Needs:** Blood 0.0.23 and Node 22.18 or newer, plus Xcode for iPhone or the Android tools for Android.
- **Not tried yet:** push, purchases and store uploads with real store accounts.
- **License:** MIT.

It is only downloaded when you ask for it:

```sh
git submodule update --init --checkout apps/venule
```

## Results

Lower is better. Times are approximate.

| App | Measured | Original | Blood |
| --- | --- | --- | --- |
| httpie-on-blood | Small request | 0.15 s, 50 MB | under 0.01 s, 3 MB |
| httpie-on-blood | 4.8 MB JSON, formatted and colored | 1.96 s, 175 MB | 0.07 s, 148 MB |
| git-crypt-on-blood | Encrypt a 100 MB file | 2.43 s, 19.5 MB | 0.18 s, 12.7 MB |
| git-crypt-on-blood | Decrypt a 100 MB file | 2.34 s, 3.9 MB | 0.22 s, 3.2 MB |
| usbfluxd-on-blood | Idle memory | 6.0 MB | 2.2 MB |
| usbfluxd-on-blood | Processor time for 4,000 device lists | 0.12 to 0.16 s | 0.08 to 0.09 s |
| usbfluxd-on-blood | Processor time for 150 MiB sent and returned | 0.35 to 0.47 s | 0.31 to 0.41 s |
| zen-browser-on-blood | Memory with the same five web pages | 1,354 to 1,390 MB | 393 MB |

- **httpie-on-blood, git-crypt-on-blood, usbfluxd-on-blood:** Apple M4. The transfer speed of usbfluxd-on-blood is about the same as
  the original's.
- **zen-browser-on-blood:** Zen 1.27b, Apple M2 with 8 GB, five public web pages, no window, all processes counted. Zen has
  many more features, and zen-browser-on-blood uses the Mac's WebKit instead of Zen's Firefox engine, which explains part of
  the gap.

## Being built

These are not published and have no confirmed results yet. An app moves up when it passes its tests and a second check.

**Developer tools**

- [yamllint](https://github.com/adrienverge/yamllint): checks YAML files
- [pre-commit](https://github.com/pre-commit/pre-commit): runs git hooks
- [commitlint](https://github.com/conventional-changelog/commitlint): checks commit messages
- [git-filter-repo](https://github.com/newren/git-filter-repo): rewrites git history
- [nodemon](https://github.com/remy/nodemon): restarts a command when files change
- [Cookiecutter](https://github.com/cookiecutter/cookiecutter): creates projects from templates
- [codespell](https://github.com/codespell-project/codespell): finds common spelling mistakes
- [markdownlint](https://github.com/DavidAnson/markdownlint): checks Markdown files
- [SVGO](https://github.com/svg/svgo): makes SVG files smaller
- vscode-on-blood: a code editor based on [Code - OSS](https://github.com/microsoft/vscode), just started

**Terminal tools**

- [tldr](https://github.com/tldr-pages/tldr-python-client): shows short help pages for commands
- [trash-cli](https://github.com/andreafrancia/trash-cli): moves files to a trash folder
- [jc](https://github.com/kellyjonbrazil/jc): turns the output of commands into JSON

**AI tools**

- [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve): improves code step by step with a language model
- autoharness: learns skills for coding agents
- the local part of [EverOS](https://github.com/EverMind-AI/EverOS): keeps memories for AI agents as Markdown files

**Mac utilities**

- [MiddleClick](https://github.com/artginzburg/MiddleClick): middle click with a three-finger tap
- [FanBar](https://github.com/helson-lin/FanBar): temperatures and fan speed in the menu bar
- dockflow-on-blood: saves and switches Dock layouts, an original program inspired by the idea of DockFlow

MOR is not affiliated with any of the original projects.
