# Apps rebuilt in Blood

These apps are tested and added, and most are not full copies yet. Each one has its own repository with a README that covers building, use and all known
limits. They are first versions, for Macs with Apple silicon, and [Blood](https://github.com/anomalyco/blood) itself is
pre-alpha.

[Back to Mac on Blood](../README.md) · [Results](#results) · [Built by other people](#built-by-other-people) · [Ask for an app](../../../issues/new/choose)

## Developer tools

### [httpie-blood](../../../../httpie-blood)

A command line HTTP client with the request syntax and output of [HTTPie](https://github.com/httpie/cli) 3.2.4.

- **Status:** first version. On 154 command lines, 146 gave the same output, messages and exit code as HTTPie.
- **Missing:** sessions, `--download`, `--output`, `--stream`, `--compress`, `--chunked`, config file, plugins, digest
  authentication, `.netrc`, proxies, client certificates, HTTP/2 and other color styles.
- **Take care:** Blood's TLS has not been audited. Use HTTPie or curl for passwords and tokens.

### [git-crypt-blood](../../../../git-crypt-blood)

Encrypts chosen files in a git repository. It uses the same keys, encrypted files and git attributes as
[git-crypt](https://github.com/AGWA/git-crypt) 0.8.0, so a repository made with either tool opens with the other.

- **Status:** first version.
- **Missing:** files of 4 GiB or more, and Linux. Commands that git-crypt lists but has not built are missing here too.
- **Take care:** it has had no security audit. Use the original for real secrets, and keep a backup of your keys.

### [yamllint-blood](../../../../yamllint-blood)

Checks YAML files with the rules, configuration and reports of [yamllint](https://github.com/adrienverge/yamllint) 1.38.0.

- **Status:** first version, with all 23 rules.
- **Missing:** use as a Python library, and a few rare patterns and encodings.

### [markdownlint-blood](../../../../markdownlint-blood)

Checks and fixes Markdown files like [markdownlint-cli](https://github.com/igorshubovych/markdownlint-cli) 0.50.1, without
Node.

- **Status:** first version, with all 53 rules. The output was the same on 566 real files with five configurations.
- **Missing:** rules and configurations written in JavaScript, and configurations from npm packages.

### [pre-commit-blood](../../../../pre-commit-blood)

Runs git hooks with the commands, configuration and output of [pre-commit](https://github.com/pre-commit/pre-commit) 4.7.0.

- **Status:** first version. Some languages, such as Go and Docker, were only tested with stand-ins.
- **Missing:** nothing known that pre-commit has, except Windows.

### [commitlint-blood](../../../../commitlint-blood)

Checks commit messages with the rules and messages of [commitlint](https://github.com/conventional-changelog/commitlint)
21.3.0.

- **Status:** partial first version.
- **Missing:** configurations and plugins written in JavaScript or TypeScript.

### [git-filter-repo-blood](../../../../git-filter-repo-blood)

Rewrites the history of a git repository and gives the same commit ids as
[git-filter-repo](https://github.com/newren/git-filter-repo).

- **Status:** partial first version. Work on a fresh clone and keep the original.
- **Missing:** Python callbacks, `--sensitive-data-removal` and some other options.

### [codespell-blood](../../../../codespell-blood)

Finds and corrects common misspellings with the dictionaries of
[codespell](https://github.com/codespell-project/codespell) 2.4.3.

- **Status:** partial first version.
- **Missing:** `--interactive`, `--regex` and three other options.

### [nodemon-blood](../../../../nodemon-blood)

Restarts a command when files change and reads the same `nodemon.json` as [nodemon](https://github.com/remy/nodemon).

- **Status:** partial first version.
- **Missing:** polling, `events`, `--dump`, `watchOptions` and use as a Node module.

### [cookiecutter-blood](../../../../cookiecutter-blood)

Creates projects from local [Cookiecutter](https://github.com/cookiecutter/cookiecutter) templates.

- **Status:** partial first version.
- **Missing:** templates from Git, URLs or zip files, replay, and parts of the template language.

### [svgo-blood](../../../../svgo-blood)

Makes SVG files smaller with the safest steps of [SVGO](https://github.com/svg/svgo).

- **Status:** partial first version. SVGO's default makes files about 5% smaller.
- **Missing:** several plugins of SVGO and configuration in JavaScript.

### [vscode-blood](../../../../vscode-blood)

A code editor for macOS that aims to become a copy of Visual Studio Code, based on
[Code - OSS](https://github.com/microsoft/vscode). It uses no Electron. It is not made or endorsed by Microsoft.

- **Status:** early. Editing, search, settings and a terminal work. It was only tested without a visible window, and never measured
  against VS Code.
- **Missing:** source control, extensions, debugging and language servers.

## Terminal tools

### [tldr-blood](../../../../tldr-blood)

Shows short help pages for commands, like the
[tldr Python client](https://github.com/tldr-pages/tldr-python-client). It uses the same cache folder.

- **Status:** first version. 8,715 pages looked the same in five modes.
- **Missing:** `TLDR_ALLOW_INSECURE`, servers without TLS 1.3 and `ftp://` sources.

### [jc-blood](../../../../jc-blood)

Turns the output of common commands into JSON with the keys and values of [jc](https://github.com/kellyjonbrazil/jc) 1.27.0.

- **Status:** partial first version.
- **Missing:** most parsers of jc, YAML output and streaming.

### [trash-cli-blood](../../../../trash-cli-blood)

Moves files to a trash folder instead of deleting them, in the format of
[trash-cli](https://github.com/andreafrancia/trash-cli).

- **Status:** partial first version. Keep backups.
- **Missing:** `trash-rm`, trash folders on other volumes and several options.

## AI tools

### [openevolve-blood](../../../../openevolve-blood)

Improves code step by step with a language model: the command of
[OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) 0.4.1.

- **Status:** first version, tested with stand-ins for the model services, not with real ones.
- **Missing:** the Python library, coevolution and the web pages.

### [autoharness-blood](../../../../autoharness-blood)

A Claude Code plugin that keeps a library of skills, like
[autoharness](https://github.com/tigerless-labs/autoharness) 0.6.0.

- **Status:** first version. 211 random sessions gave the same files, output and exit codes. Not tested in a real `claude`
  session.

### [everos-blood](../../../../everos-blood)

Keeps memories for AI agents as Markdown files. It covers only the local part of
[EverOS](https://github.com/EverMind-AI/EverOS) that needs no model.

- **Status:** first version, not a full copy.
- **Missing:** search by meaning, user profiles, the server and everything else that needs a model.

### [evo-blood](../../../../evo-blood)

Runs automated experiments in a repository: the local engine of [evo](https://github.com/evo-hq/evo).

- **Status:** partial first version.
- **Missing:** the dashboard, agents, remote runs and several commands.

### [minbpe-blood](../../../../minbpe-blood)

Trains and uses byte-pair tokenizers for language models, with the same merges and files as
[minbpe](https://github.com/karpathy/minbpe).

- **Status:** first version. Not checked with the real GPT-4 vocabulary.
- **Missing:** use as a Python library.

### [datasketch-blood](../../../../datasketch-blood)

Finds near-duplicates and estimates set similarity and distinct counts, with the methods of the Python library
[datasketch](https://github.com/ekzhu/datasketch).

- **Status:** first version. It is a command line tool, while the original is a library.
- **Missing:** storage in Redis, Cassandra and MongoDB, and GPU mode.

### [sacrebleu-blood](../../../../sacrebleu-blood)

Scores machine translations with BLEU, chrF and TER, like [sacreBLEU](https://github.com/mjpost/sacrebleu) 2.6.0.

- **Status:** first version.
- **Missing:** the MeCab and SentencePiece tokenizers, East Asian encodings and the Python API.

## Devices

### [usbfluxd-blood](../../../../usbfluxd-blood)

Shares iOS devices that are connected to other computers through one local socket, like
[usbfluxd](https://github.com/corellium/usbfluxd).

- **Status:** first version, tested with mock devices only.
- **Not tested:** a real iPhone or iPad, the system's own socket, running as root, IPv6 and long-term use.
- **Take care:** the protocol has no encryption or authentication. Use it only on networks you trust.

## Mac utilities

### [fanbar-blood](../../../../fanbar-blood)

Temperatures and fan speed in the menu bar: the core of [FanBar](https://github.com/helson-lin/FanBar).

- **Status:** partial first version. Fan control was only tested with a simulator, never on real fans.
- **Missing:** fan control from the menu, custom presets, charts, alerts and the settings window.

## Browsers

### [zen-browser-blood](../../../../zen-browser-blood)

A small browser with vertical tabs, workspaces and split view. It is inspired by
[Zen](https://github.com/zen-browser/desktop), but it is not a copy: it uses the Mac's WebKit, and Zen uses the engine of
Firefox.

- **Status:** first version. Don't use it as your main browser.
- **Missing:** downloads, file pickers, page dialogs, camera and microphone, find in page, address suggestions, history,
  bookmarks, site icons, moving tabs by dragging, and an app bundle. Firefox add-ons and Zen mods don't work.

## Results

Lower is better. Times are approximate.

| App | Measured | Original | Blood |
| --- | --- | --- | --- |
| httpie-blood | Small request | 0.15 s, 50 MB | under 0.01 s, 3 MB |
| httpie-blood | 4.8 MB JSON, formatted and colored | 1.96 s, 175 MB | 0.07 s, 148 MB |
| git-crypt-blood | Encrypt a 100 MB file | 2.43 s, 19.5 MB | 0.18 s, 12.7 MB |
| git-crypt-blood | Decrypt a 100 MB file | 2.34 s, 3.9 MB | 0.22 s, 3.2 MB |
| usbfluxd-blood | Idle memory | 6.0 MB | 2.2 MB |
| usbfluxd-blood | Processor time for 4,000 device lists | 0.12 to 0.16 s | 0.08 to 0.09 s |
| usbfluxd-blood | Processor time for 150 MiB sent and returned | 0.35 to 0.47 s | 0.31 to 0.41 s |
| yamllint-blood | 246 files | 0.84 to 0.93 s, 25 MB | 0.01 s, 3 MB |
| markdownlint-blood | 566 files | 5.3 s, 313 MB | 0.28 s, 16 MB |
| tldr-blood | Show a page | 0.14 s, 30 MB | 0.01 s, 2.5 MB |
| openevolve-blood | 200 iterations | 1.4 s, 172 MB | 0.50 s, 95 MB |
| autoharness-blood | One hook call | 0.10 s, 27 MB | 0.03 s, 4 MB |
| everos-blood | List 5,000 memories | 0.46 s, 49 MB | under 0.01 s, 3 MB |
| minbpe-blood | Train 512 tokens on 0.2 MB | 14.9 s, 39 MB | 0.01 s, 5 MB |
| datasketch-blood | Near-duplicates in 20,000 lines | 18 s, 176 MB | 0.4 s, 15 MB |
| sacrebleu-blood | BLEU for 3,000 lines | 0.82 s, 74 MB | 0.02 s, 5 MB |
| pre-commit-blood | `run -a`, 1,000 files | 1.01 s, 43 MB | 0.17 s, 8 MB |
| commitlint-blood | One message | 0.33 s, 76 MB | under 0.01 s, 3 MB |
| git-filter-repo-blood | Keep one folder, 8,000 commits | 1.42 s, 46 MB | 0.95 s, 7 MB |
| codespell-blood | Folder of 25 MB | 1.20 s, 35 MB | 0.09 s, 4 MB |
| nodemon-blood | Idle memory | 55 MB | 6 MB |
| cookiecutter-blood | Small template | 0.31 s, 48 MB | under 0.01 s, 3 MB |
| svgo-blood | 443 files, same steps | 1.19 s, 360 MB | 0.16 s, 55 MB |
| jc-blood | `ls -l`, 12,000 files | 0.11 s, 41 MB | 0.01 s, 6 MB |
| trash-cli-blood | Put 2,000 files | 4.2 s, 25 to 27 MB | 2.6 s, 2 to 3 MB |
| evo-blood | `status`, 500 experiments | 0.13 s, 44 MB | under 0.01 s, 5 MB |
| fanbar-blood | Memory after a minute | 12.7 MB | 10.9 MB |
| zen-browser-blood | Memory with the same five web pages | 1,354 to 1,390 MB | 393 MB |

- **httpie-blood, git-crypt-blood, usbfluxd-blood:** Apple M4. The transfer speed of usbfluxd-blood is about the same as
  the original's.
- **The other tools:** an Apple silicon Mac that was busy with other work, so the times are approximate. Each README has more
  rows. For everos-blood only parts of EverOS were measured, without its server.
- **zen-browser-blood:** Zen 1.27b, Apple M2 with 8 GB, five public web pages, no window, all processes counted. Zen has
  many more features, and zen-browser-blood uses the Mac's WebKit instead of Zen's Firefox engine, which explains part of
  the gap.

## Built by other people

118 apps and command line tools written in Blood by other people, found on GitHub and in posts on X on 26 December 2026.
They are not part of Mac on Blood. 115 are linked directly in `apps/` as git submodules so you can open their repositories
from here. Three are marked "link only" because their repositories use SHA-256 git commits, which cannot be added as
submodules in a SHA-1 repository.

> **Not tested by us.** We have not installed, tested or reviewed any of these, and the descriptions follow what each
> project says about itself. Most are only days old, and Blood is still pre-alpha. Read the code before you trust one with
> passwords, tokens or important files.

- **Submodules:** Third-party submodules use `update = none`, so `git clone --recurse-submodules` skips them. To fetch one
  directly, run `git submodule update --init --checkout apps/<folder>`.
- **Licence:** "none stated" means GitHub found no licence. You can read such code, but not copy or share it without the
  author's permission.
- **Mac download:** "yes" means that a recent release has a file with a Mac name. "See its releases" means that the file
  names don't tell us which system they are for.

Groups: [Mac apps](#mac-apps-launchers-6) · [Windows apps](#windows-apps) · [Browsers and web](#browsers-and-web) · [Command line](#command-line-git-4) · [Package managers and builds](#package-managers-and-builds) · [Language engines and compilers](#language-engines-and-compilers) · [Databases and servers](#databases-and-servers) · [AI and coding agents](#ai-and-coding-agents) · [Graphics and design](#graphics-and-design) · [Developer tools for Blood](#developer-tools-for-blood)

There are 858 more, less known, on the [ecosystem pages](../ecosystem/README.md).

### Mac apps: launchers (6)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [ChloeVPin/Bloodcast](https://github.com/ChloeVPin/Bloodcast) | `ChloeVPin-Bloodcast` | App launcher | MIT | see its releases |
| [davidpdrsn/blood-launcher](https://github.com/davidpdrsn/blood-launcher) | `blood-launcher` | App launcher for the keyboard | none stated | no, build it yourself |
| [sutekimeppou/bloodlight](https://github.com/sutekimeppou/bloodlight) | `bloodlight` | App launcher | MIT | see its releases |
| [saeedvaziry/bloodline](https://github.com/saeedvaziry/bloodline) | `bloodline` | App launcher built from plugins | MIT | yes |
| [ryanmiville/bloodtype](https://github.com/ryanmiville/bloodtype) | `bloodtype` | Keyboard launcher in the spirit of Raycast | MIT | see its releases |
| [louishuyng/muoi](https://github.com/louishuyng/muoi) | `muoi` | Keyboard launcher, a small alternative to Raycast | MIT | yes |

### Mac apps: disk, files and system (7)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [cyriltovena/leech](https://github.com/cyriltovena/leech) | `leech` | Shows what fills your disk, and clears worktrees and build caches | MIT | yes |
| [henrydennis/petal](https://github.com/henrydennis/petal) | `petal` | Shows what fills your disk, with a live chart | MIT | yes |
| [needle-tools/bloodwork](https://github.com/needle-tools/bloodwork) | `bloodwork` | Shows what your projects take up on disk, drawn as living cells | MIT | yes |
| [suwupnil/bld](https://github.com/suwupnil/bld) | `bld` | Packs and unpacks archives, with a picture of what fills your disk | MIT | yes |
| [Drdruide/manette](https://github.com/Drdruide/manette) | `manette` | Task manager | MIT | yes |
| [goamaan/Vein](https://github.com/goamaan/Vein) | `Vein` | File manager, an alternative to Finder | MIT | yes |
| [codeatspeed/diffglass](https://github.com/codeatspeed/diffglass) | `diffglass` | Compares files and hides changes that are only formatting | MIT | no, build it yourself |

### Mac apps: screen and media (5)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [isthisben/clot](https://github.com/isthisben/clot) | `clot` | Screen recorder with an MCP server; much of it is Objective-C | MIT | yes |
| [ismaelosuna7824/sanguina](https://github.com/ismaelosuna7824/sanguina) | `sanguina` | Live wallpapers | GPL-3.0 | yes |
| [maria-rcks/clottr](https://github.com/maria-rcks/clottr) | `clottr` | Screenshot tool | MIT | no, build it yourself |
| [alexeira/bloodcast](https://github.com/alexeira/bloodcast) | `alexeira-bloodcast` | Screen recorder that moves the camera for you | MIT | yes |
| [Illyism/bloodtorrent](https://github.com/Illyism/bloodtorrent) | `bloodtorrent` | BitTorrent client that streams video and audio and plays on a TV | MIT | no, build it yourself |

### Mac apps: work, chat and data (11)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/crypt](https://github.com/anomalyco/crypt) | `crypt` | Mail client that keeps your mail on your own machines | none stated | no, build it yourself |
| [rassul-red/napkin-canvas](https://github.com/rassul-red/napkin-canvas) | `napkin-canvas` | Live board with the designs your coding agent makes | MIT | yes |
| [UrosNikolic/bloodql](https://github.com/UrosNikolic/bloodql) | `bloodql` | Database app for PostgreSQL, MySQL, SQLite and ClickHouse | MIT | no, build it yourself |
| [afomera/fullbleed](https://github.com/afomera/fullbleed) | `fullbleed` | Markdown editor | MIT | yes |
| [nathbns/hemopty](https://github.com/nathbns/hemopty) | `hemopty` | Terminal for macOS and Linux | MIT | no, build it yourself |
| [peterpme/blood-messages](https://github.com/peterpme/blood-messages) | `blood-messages` | Remake of the iMessage app | none stated | see its releases |
| [sidpremkumar/clawban](https://github.com/sidpremkumar/clawban) | `clawban` | Kanban board with Linear sync and coding agents | see repository | see its releases |
| [juancgarza/khartoum](https://github.com/juancgarza/khartoum) | `khartoum` | Spreadsheet with formulas, macros and SQL | none stated | no, build it yourself |
| [binoverfl0w/bludcord](https://github.com/binoverfl0w/bludcord) | `bludcord` | Discord client | MIT | yes |
| [datagutt/coven](https://github.com/datagutt/coven) | `coven` | Twitch, Kick and YouTube chat in one window | MIT | yes |
| [areai51/b-gres](https://github.com/areai51/b-gres) | `b-gres` | PostgreSQL app, only for databases on your own computer | none stated | yes |

### Windows apps

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [bentsignal/vial](https://github.com/bentsignal/vial) | `vial` | Records and clips your games | MIT | no, Windows only |
| [mateussfernandess/drawblood](https://github.com/mateussfernandess/drawblood) | `drawblood` | Screenshot tool, after the Snipping Tool | MIT | no, Windows only |
| [shivamnarkar47/hemopod](https://github.com/shivamnarkar47/hemopod) | `hemopod` | Shows, starts and stops Docker containers | MIT | no, Windows only |
| [TryWorld2026/vein](https://github.com/TryWorld2026/vein) | `TryWorld2026-vein` | Shows what fills your disk and cleans it up, a port of Leech | MIT | no, Windows only |

### Browsers and web

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) | `blood-browser` | Browser without a window for scraping and automation; works with Playwright, Puppeteer, Selenium and MCP | MIT | yes |
| [kllymx/firecrawl-blood](https://github.com/kllymx/firecrawl-blood) | `firecrawl-blood` | Scrapes and crawls websites locally, after Firecrawl | AGPL-3.0 | yes |
| [G-man3207/Hemoglobin](https://github.com/G-man3207/Hemoglobin) | `Hemoglobin` | Browser with its own engine, for people and AI agents; Linux first | GPL-3.0 | no, build it yourself |
| [ferdiunal/vein](https://github.com/ferdiunal/vein) | `ferdiunal-vein` | Browser without a window that fetches pages and prints HTML, text, links, JSON or Markdown | Apache-2.0 | no, Linux only |
| [adonm/vixen](https://github.com/adonm/vixen) | `vixen` | Web browser that runs pages in separate processes | Apache-2.0 | yes |

### Command line: Git (4)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [rtzll/sap](https://github.com/rtzll/sap) | `sap` | Light Git worktrees on Apple silicon | MIT | no, build it yourself |
| [Den1zzDev/bliggity](https://github.com/Den1zzDev/bliggity) | `bliggity` | Git in the terminal, a rewrite of ziggity | GPL-2.0 | yes |
| [maria-rcks/bh](https://github.com/maria-rcks/bh) | `bh` | GitHub on the command line, after `gh` | MIT | no, build it yourself |
| [maria-rcks/bit](https://github.com/maria-rcks/bit) | `bit` | Git client | GPL-2.0 | no, build it yourself |

### Command line: files, data and pictures (7)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [robzilla1738/blood-transfusion](https://github.com/robzilla1738/blood-transfusion) | `blood-transfusion` | Sends files between two computers with a short code; its small window is in Rust | MIT | yes |
| [kaumnen/uq](https://github.com/kaumnen/uq) | link only (SHA-256) | Reads and changes YAML, JSON, XML and TOML | MIT | yes |
| [Kyza/blxl](https://github.com/Kyza/blxl) | `blxl` | JPEG XL pictures: reads, writes and converts | none stated | no, build it yourself |
| [raythurman2386/blood-landnav](https://github.com/raythurman2386/blood-landnav) | `blood-landnav` | Map coordinates, compass correction and terrain for land navigation | MIT | no, build it yourself |
| [jb381/bmmdc](https://github.com/jb381/bmmdc) | `bmmdc` | Draws Mermaid diagrams without a browser, after mermaid-cli | MIT | yes |
| [arazorda/mbl-csvkit](https://github.com/arazorda/mbl-csvkit) | `mbl-csvkit` | Works with CSV files, after csvkit; written in blood-ml and Blood | none stated | no, build it yourself |
| [nexxeln/torrential](https://github.com/nexxeln/torrential) | `torrential` | Finds films and shows and plays them while they download | MIT | yes |

### Command line: system, shell and devices (8)

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/blood](https://github.com/anomalyco/blood/tree/HEAD/apps) | `blood` | The Blood team's own small tools, such as `bgrep` after ripgrep, `bfd` after fd, `bjq` after jq and `bdu` after du | MIT | no, build it yourself |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | `bloodtop` | System monitor for Linux | MIT | see its releases |
| [minpeter/batuin](https://github.com/minpeter/batuin) | `batuin` | Shell history with search and sync, compatible with Atuin | MIT | yes |
| [ribelo/skybleed](https://github.com/ribelo/skybleed) | `skybleed` | Runs desktop automation on Wayland from the command line or over MCP | MIT | no, build it yourself |
| [AZGDO/flex](https://github.com/AZGDO/flex) | `flex` | Decompiler for x86-64 Linux and Windows programs, with a window and a command line | none stated | yes |
| [lusor-ai/blood-phone](https://github.com/lusor-ai/blood-phone) | `blood-phone` | Controls Android phones and iPhones from the terminal or over MCP | MIT | yes |
| [TibixDev/blooddisk](https://github.com/TibixDev/blooddisk) | `blooddisk` | Disk usage viewer with a treemap, for Linux | none stated | no, Linux only |
| [mortezaom/bloodfetch](https://github.com/mortezaom/bloodfetch) | `bloodfetch` | Shows system information on Windows, Linux and Mac | MIT | yes |

### Package managers and builds

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/thorn](https://github.com/anomalyco/thorn) | `thorn` | Package manager and build system | none stated | yes |
| [anomalyco/bpack](https://github.com/anomalyco/bpack) | `bpack` | Builds Linux container images from Dockerfiles without Docker | MIT | no, build it yourself |
| [tryalan-ai/bpip](https://github.com/tryalan-ai/bpip) | `bpip` | Python packages, after `pip` | MIT | no, build it yourself |
| [wired-layer-co-labs/uv-blood](https://github.com/wired-layer-co-labs/uv-blood) | `uv-blood` | Python packages, a rewrite of `uv` | none stated | see its releases |
| [Artemis-Development-Group/slice](https://github.com/Artemis-Development-Group/slice) | `slice` | Android's Soong build system | MIT | no, build it yourself |
| [Grandbusta/gush](https://github.com/Grandbusta/gush) | `gush` | Node packages, after `npm` | none stated | yes |

### Language engines and compilers

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [yvescomputer/v8-blood](https://github.com/yvescomputer/v8-blood) | `v8-blood` | JavaScript engine, a rewrite of V8 | BSD-3-Clause | no, build it yourself |
| [artisan-build/php-blood](https://github.com/artisan-build/php-blood) | `php-blood` | Experiment that reproduces PHP 8.5 | MIT | no, build it yourself |
| [cortesi/blu](https://github.com/cortesi/blu) | `blu` | Luau runtime with a type checker | MIT | no, build it yourself |
| [smolcars/bloody-tsc](https://github.com/smolcars/bloody-tsc) | `bloody-tsc` | TypeScript compiler, a port of TypeScript 7 | MIT | yes |
| [bona-sh/bloodjs](https://github.com/bona-sh/bloodjs) | `bloodjs` | JavaScript runtime in a sandbox | MIT | yes |
| [guychai/bode](https://github.com/guychai/bode) | `bode` | JavaScript engine and Node.js runtime | MIT | no, build it yourself |
| [saadel/blood-react-compiler](https://github.com/saadel/blood-react-compiler) | `blood-react-compiler` | React Compiler for JSX and TSX | MIT | yes |
| [lutvzn/oplusplus](https://github.com/lutvzn/oplusplus) | `oplusplus` | Lua 5.5 interpreter | MIT | see its releases |
| [pc-style/tsb](https://github.com/pc-style/tsb) | `tsb` | TypeScript compiler | Apache-2.0 | see its releases |
| [joshp123/stebe](https://github.com/joshp123/stebe) | `stebe` | Language for interfaces that compiles to native SwiftUI apps for iOS | MIT | yes |

### Databases and servers

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | `BloodDB` | Database in one file with branches and merges | MIT | no, build it yourself |
| [nicosuave/iceblood](https://github.com/nicosuave/iceblood) | `iceblood` | Analyses Iceberg data with DuckDB's SQL | MIT | yes |
| [SnaetWarre/pulse](https://github.com/SnaetWarre/pulse) | `pulse` | In-memory store compatible with Redis | none stated | no, build it yourself |
| [pnocera/nats-blood](https://github.com/pnocera/nats-blood) | `nats-blood` | NATS message server | Apache-2.0 | see its releases |
| [sdairs/bloodhouse](https://github.com/sdairs/bloodhouse) | `bloodhouse` | ClickHouse port made for fun | none stated | no, build it yourself |
| [oorestisime/slaughterhouse](https://github.com/oorestisime/slaughterhouse) | `slaughterhouse` | ClickHouse client for the terminal, and the library behind it | MIT | yes |
| [beichenmc/beichenmc](https://github.com/beichenmc/beichenmc) | `beichenmc` | Minecraft Java Edition server | MIT | no, build it yourself |
| [subplanehq/s0](https://github.com/subplanehq/s0) | `s0` | Object store compatible with S3, in one binary | Apache-2.0 | no, build it yourself |

### AI and coding agents

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [Heman10x-NGU/llama.blood](https://github.com/Heman10x-NGU/llama.blood) | `llama.blood` | Runs language models on Apple's Metal | MIT | see its releases |
| [galfrevn/typ0](https://github.com/galfrevn/typ0) | `typ0` | Coding agent for the terminal | Apache-2.0 | yes |
| [robzilla1738/blood-computer-use](https://github.com/robzilla1738/blood-computer-use) | `blood-computer-use` | Lets AI agents use Mac apps in the background | MIT | yes |
| [AndreaGriffiths11/blood-mcp](https://github.com/AndreaGriffiths11/blood-mcp) | `blood-mcp` | MCP server | MIT | yes |
| [mattmartinez/Murmur](https://github.com/mattmartinez/Murmur) | `Murmur` | Dictation in the background for Hyprland on Linux | MIT | see its releases |
| [maria-rcks/b3code](https://github.com/maria-rcks/b3code) | `b3code` | Rewrite of the coding agent app T3 Code | MIT | no, build it yourself |
| [G-man3207/oh-my-blood](https://github.com/G-man3207/oh-my-blood) | `oh-my-blood` | Coding agent for the terminal | MIT | yes |
| [shanmukh05/BloodLFM](https://github.com/shanmukh05/BloodLFM) | `BloodLFM` | Runs the language model LFM3-1.7B | MIT | no, build it yourself |
| [KirinDave/transfusion](https://github.com/KirinDave/transfusion) | link only (SHA-256) | Switches between local models, after llama-swap | MIT | no, build it yourself |
| [sanguine-blood/sanguine](https://github.com/sanguine-blood/sanguine) | `sanguine` | Coding agent for the terminal | MIT | yes |
| [wojteksacewicz/bloodflow](https://github.com/wojteksacewicz/bloodflow) | `bloodflow` | Makes pictures and videos with Google Flow, for people and AI agents | MIT | no, build it yourself |
| [decocereus/blood-code](https://github.com/decocereus/blood-code) | `blood-code` | Web interface for T3 Code, compiled to WebAssembly | MIT | no, build it yourself |
| [consolelabs/leech](https://github.com/consolelabs/leech) | `consolelabs-leech` | Small AI agent that lives in a browser tab and carries on after a refresh | MIT | yes |
| [ricfulop/Glimmer15-Blood](https://github.com/ricfulop/Glimmer15-Blood) | `Glimmer15-Blood` | Runs the Muse Glimmer 1.5 30B model on Apple silicon Macs | Apache-2.0 | no, build it yourself |
| [sxnzs/bloodborne](https://github.com/sxnzs/bloodborne) | `bloodborne` | Coding agent for the terminal, a fork of Pi | MIT | no, Linux only |
| [saadel/bctx](https://github.com/saadel/bctx) | `bctx` | Gives AI coding agents context from your code, on your own computer | MIT | no, build it yourself |

### Graphics and design

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) | `bloodshot` | Film studio controlled by code | MIT | yes |
| [BenGFly/retina](https://github.com/BenGFly/retina) | `retina` | Path tracer that runs on the graphics card | MIT | see its releases |
| [BackplaneWorks/kicad-blood](https://github.com/BackplaneWorks/kicad-blood) | `kicad-blood` | Experimental port of KiCad's board and schematic engine; its editor is in Rust | GPL-3.0 | yes |
| [corasan/platelet](https://github.com/corasan/platelet) | `platelet` | Pixel art from a small text file | MIT | yes |
| [bikinmotion/bloodmotion](https://github.com/bikinmotion/bloodmotion) | `bloodmotion` | Turns HTML and CSS animations into video without a browser, an alternative to Hyperframes | Apache-2.0 | yes |
| [tuancookiez-hub/bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) | `bloodyframes` | Makes videos from code, with an editor in the browser; Windows first | MIT | no, build it yourself |
| [Skeegan123/bloodspatial](https://github.com/Skeegan123/bloodspatial) | `bloodspatial` | Builds 3D scenes from photos or 360 video with Gaussian splats, with a Mac viewer | MIT | no, build it yourself |
| [lassejlv/blood-blender](https://github.com/lassejlv/blood-blender) | `blood-blender` | Port of the 3D program Blender | GPL-3.0 | yes |
| [codejunkie99/blender-blood](https://github.com/codejunkie99/blender-blood) | `blender-blood` | 3D program modelled on Blender, drawing with Metal | none stated | no, build it yourself |
| [regueiroangel/arteria](https://github.com/regueiroangel/arteria) | `arteria` | Turns one JSON file into an MP4 motion graphic | MIT | yes |
| [joshp123/reframe360](https://github.com/joshp123/reframe360) | `reframe360` | Edits Insta360 360 video through an AI agent or the command line | MIT | yes |

### Developer tools for Blood

| Tool | Submodule | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [vincentkoc/blood-anything](https://github.com/vincentkoc/blood-anything) | `blood-anything` | Ports one function at a time and catches changes in behaviour | MIT | see its releases |
| [MarrowMC/marrow](https://github.com/MarrowMC/marrow) | `marrow` | Minecraft mods in Blood | MIT | yes |
| [anveld-dev/bandage](https://github.com/anveld-dev/bandage) | `bandage` | Finds dead code, unused dependencies and repeated code | MIT | yes |
| [grisetio/blood-nix](https://github.com/grisetio/blood-nix) | `blood-nix` | Nix packages and builds for Blood | MIT | no, build it yourself |
| [haalp/paint2blood](https://github.com/haalp/paint2blood) | `paint2blood` | Ports Python, Go, TypeScript and Rust to Blood and checks the result against the original | MIT | no, build it yourself |
| [jonnyzzz/ij-blood](https://github.com/jonnyzzz/ij-blood) | link only (SHA-256) | Blood support for IntelliJ and related editors | Apache-2.0 | see its releases |
| [hashgraph-online/blood-scanner](https://github.com/hashgraph-online/blood-scanner) | `blood-scanner` | Security scanner for Blood projects | Apache-2.0 | yes |
| [drj613/pathogen](https://github.com/drj613/pathogen) | `pathogen` | Mutation testing | MIT | no, build it yourself |
| [anomalyco/blood-watch](https://github.com/anomalyco/blood-watch) | `blood-watch` | Tracks public Blood repositories on GitHub and publishes counts and charts | MIT | no, build it yourself |
| [sxnzs/necronomicon](https://github.com/sxnzs/necronomicon) | `necronomicon` | Tracks and ranks Blood projects and serves the list over MCP | MIT | yes |

### More lists

- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) and [rbobillot/awesome-blood](https://github.com/rbobillot/awesome-blood): lists kept by the community
- [consolelabs/bloodbank](https://github.com/consolelabs/bloodbank): a directory of Blood packages
- [anomalyco/blood-watch](https://github.com/anomalyco/blood-watch) and [sxnzs/necronomicon](https://github.com/sxnzs/necronomicon): programs that track new Blood projects

Do you know one that is missing? Open a pull request.

Mac on Blood is not affiliated with any of the original projects.
