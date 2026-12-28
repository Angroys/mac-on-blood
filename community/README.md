# Blood ports by other people

Known tools that somebody else has already rebuilt in [Blood](https://github.com/anomalyco/blood). They are linked here so
that you can find them, and so that nobody ports the same tool twice.

> **MOR did not build, test or measure these.** The descriptions and the notes on progress come from each project's own
> README, on 26 December 2026. Read the code before you run it, and keep the original installed.

[Back to MOR](../README.md) · [Download one](#download-one) · [From the Blood team](#from-the-blood-team) · [Ports by topic](#ports-by-topic) · [More ports, found by search](#more-ports-found-by-search) · [How this list was made](#how-this-list-was-made)

## Download one

Each project is a git submodule, fixed at one commit. They are not downloaded when you clone MOR, not even with
`--recurse-submodules`. Name the one you want:

```sh
git submodule update --init --checkout community/zoxide-blood
```

## From the Blood team

The Blood repository has its own command line tools in [`apps/`](https://github.com/anomalyco/blood/tree/HEAD/apps). The link
is [`community/blood`](https://github.com/anomalyco/blood). It is large, because the compiler is in it too. Tools in it
that do the job of a known one:

- [bgrep](https://github.com/anomalyco/blood/tree/HEAD/apps/bgrep): ripgrep
- [bfd](https://github.com/anomalyco/blood/tree/HEAD/apps/bfd): fd
- [bjq](https://github.com/anomalyco/blood/tree/HEAD/apps/bjq): jq
- [bawk2](https://github.com/anomalyco/blood/tree/HEAD/apps/bawk2): awk
- [bsed](https://github.com/anomalyco/blood/tree/HEAD/apps/bsed): sed
- [bsort](https://github.com/anomalyco/blood/tree/HEAD/apps/bsort): sort
- [bdu](https://github.com/anomalyco/blood/tree/HEAD/apps/bdu): du and ncdu
- [bbat](https://github.com/anomalyco/blood/tree/HEAD/apps/bbat): bat
- [bfzf](https://github.com/anomalyco/blood/tree/HEAD/apps/bfzf): fzf, only as a filter
- [blood-sd](https://github.com/anomalyco/blood/tree/HEAD/apps/blood-sd): sd
- [bdiff](https://github.com/anomalyco/blood/tree/HEAD/apps/bdiff): diff
- [bwc](https://github.com/anomalyco/blood/tree/HEAD/apps/bwc): wc

## Ports by topic

167 projects, sorted by the name of the original. All of them have an open source license.
Four are marked "link only". They use a newer git format (SHA-256) that cannot be a submodule here, so clone those
from their own page.

### Developer tools

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [actionlint](https://github.com/rhysd/actionlint) | [blood-actionlint](https://github.com/yuseferi/blood-actionlint) | Checks GitHub Actions workflow files, a port of actionlint to Blood. | See its page | MIT |
| [adb_client](https://github.com/cocool97/adb_client/tree/b7bd3a3) | [blood-adb-client](https://github.com/milesegan/blood-adb-client) | Android Debug Bridge client with a command-line tool and a Python compatibility API. | See its page | MIT |
| [apython](https://github.com/jgarzik/apython) | [bpython](https://github.com/jgarzik/bpython) | Free-threaded Python 3.12 interpreter and compiler that runs .py and .pyc files. | See its page | MIT |
| [Crucible](https://github.com/Operation-Leyline/crucible) | [crucible-blood](https://github.com/Operation-Leyline/crucible-blood) | Crucible command-line tool that generates API server and client code from .cru models. | Described as a full-parity Blood implementation of Crucible. | Apache-2.0 |
| [difftastic](https://github.com/Wilfred/difftastic) | [hemodiff](https://github.com/drobson03/hemodiff) | Syntax-aware diff tool with the same options, environment variables and output as difftastic. | See its page | MIT |
| docker build | [bpack](https://github.com/anomalyco/bpack) | Builds Linux OCI images from Dockerfiles without Docker, BuildKit or a daemon. | Experimental replacement for a subset of docker build. | MIT |
| [git](https://github.com/git/git) | [bit](https://github.com/maria-rcks/bit) | Everyday git commands rewritten in Blood, with git's output, files and exit codes. | Early work. Do not run its `gc` command: its README says old stashes can be lost. | LGPL |
| [GitLab CLI (glab)](https://gitlab.com/gitlab-org/cli) | [blab](https://github.com/JoeIaquinto/blab) | Drop-in replacement for the GitLab CLI that calls GitLab's REST and GraphQL APIs directly. | Says it replaces glab 1.141.0. How much is covered is not stated. | MIT |
| [Gource](https://github.com/acaudwell/Gource) | [bloodline](https://github.com/evalexpr/bloodline) | Replays Git history as a window, SVG or MP4, a Gource rewrite in Blood. | See its page | GPL-3.0 |
| [hadolint](https://github.com/hadolint/hadolint) | [blood-hadolint](https://github.com/yuseferi/blood-hadolint) | Dockerfile linter using hadolint's rule codes, with 51 rules, written in Blood. | See its page | MIT |
| [judgelint](https://github.com/jpcamara/judgelint) | [judgelint-blood](https://github.com/jpcamara/judgelint-blood) | Command-line judgelint, following the Rust 0.2.4 version with the same commands, config and exit codes. | See its page | MIT |
| [just](https://github.com/casey/just) | [blood-just](https://github.com/adonm/blood-just) | Drop-in replacement for the just command runner, version 1.60.0, written in Blood. | Covers recipes, modules, dotenv, completions and caching of just 1.60.0. | Apache-2.0 |
| [lefthook](https://github.com/evilmartians/lefthook) | [bloodhook](https://github.com/wezter96/bloodhook) | Fast Git hooks runner using lefthook's config and commands, rewritten in Blood. | Alpha 0.0.3, runs on Apple silicon macOS and x64 Linux; compatibility tests included. | MIT |
| [libtorrent](https://www.libtorrent.org) | [btorrent](https://github.com/nexxeln/btorrent) | BitTorrent library for Blood, C and Python programs, modeled on libtorrent 2.1.2. | Early release 0.1.2, not for production; needs exactly Blood 0.0.19. | MIT |
| [loq](https://github.com/jakekaplan/loq) | [blooq](https://github.com/jakekaplan/blooq) | Checks files against line limits and estimated token budgets, reading loq.toml. | Says it has the same five subcommands as loq. | MIT |
| [Luau](https://luau.org) | [bluau-lang](https://github.com/manarone/bluau-lang) | Luau scripting language interpreter and compiler, ported from C++ to Blood. | Experimental; interpreter, compiler, type solvers and linter are ported. | MIT |
| [lychee (offline mode)](https://github.com/lycheeverse/lychee) | [blood-lychee](https://github.com/yuseferi/blood-lychee) | Finds broken local links and heading anchors in Markdown, the offline part of lychee. | Offline only; external links are skipped, not checked. | MIT |
| [Nix](https://github.com/NixOS/nix) | [bloody-nix](https://github.com/shanmukha-sai-chinnam/bloody-nix) | Incremental port of Nix, the package manager, from C++ to Blood with parity tests. | Phases 1-5 complete; Phase 6 reports 384 of 384 tests passing. | LGPL |
| [Pawl](https://github.com/Zero-State-LLC/pawl) | [pawl-blood](https://github.com/Zero-State-LLC/pawl-blood) | Stops a change from weakening a test suite, by checking it against a saved baseline. | Version 0.3, a port of Pawl 0.6.1. | Apache-2.0 |
| [pip](https://github.com/pypa/pip) | [bpip](https://github.com/tryalan-ai/bpip) | A drop-in pip replacement that installs Python packages and resolves their dependencies. | Aims for full CLI and output compatibility with pip 26.x. | MIT |
| [React Compiler](https://github.com/facebook/react) | [blood-react-compiler](https://github.com/saadel/blood-react-compiler) | Auto-memoizing TSX/JSX compiler written in Blood, tested against Meta's React fixtures. | Passes 100/100 official Meta fixtures and 27/27 runtime execution parity checks. | MIT |
| [release-plz](https://github.com/release-plz/release-plz) | [BloodyRelease](https://github.com/six-tech/BloodyRelease) | Publishes Blood packages from CI by opening a release pull request. | See its page | MIT |
| [Repomix](https://github.com/yamadashy/repomix) | [bloodmix](https://github.com/samonide/bloodmix) | Packs a whole code repository into one AI-ready file, with Repomix's output, written in Blood. | See its page | MIT |
| [rloc](https://github.com/jimmystridh/rloc) | [rloc-blood](https://github.com/jimmystridh/rloc-blood) | Counts lines of code, comments and blanks, a Blood port of rloc. | See its page | MIT |
| [roblox-ts](https://github.com/roblox-ts/roblox-ts) | [bloodmoon](https://github.com/Trio-Forge-Studio/bloodmoon) | Compiles TypeScript to Luau for Roblox, aiming for the same output as roblox-ts. | Prototype, not ready for production; compare its output with roblox-ts first. | MIT |
| [Soong](https://android.googlesource.com/platform/build/soong) | [slice](https://github.com/Artemis-Development-Group/slice) | Reimplementation of Android's Soong build system that reads Android.bp and writes Ninja files. | See its page | MIT |
| [Svelte compiler](https://github.com/sveltejs/svelte) | [blood-runes](https://github.com/aewing/blood-runes) | Replaces the Svelte 5 compiler in a Vite or SvelteKit app. | Says it generates the same code as Svelte's compiler, byte for byte. | MIT |
| [TLA+ tools](https://github.com/tlaplus/tlaplus) | [stlaplus](https://github.com/vjeux/stlaplus) | Native port of the TLA+ tools (SANY, TLC, PlusCal, TLA2TeX) from Java, without a JVM. | See its page | MIT |
| [tokei](https://github.com/XAMPPRocky/tokei) | [hemocount](https://github.com/drobson03/hemocount) | Counts lines of code by language, with tokei's options and output. | Says it has the same options, config files, ignore files and output as tokei. | MIT |
| [ttla](https://github.com/voiys/tiger-tla) | [tla-blood](https://github.com/FilipLjubic/tla-blood) | TLA+ model checker, the checking core of ttla rewritten in Blood. | Ports only the checking core; matches ttla results on 171 test models. | MIT |
| [TypeScript (tsc)](https://github.com/microsoft/TypeScript) | [ts-blood](https://github.com/simon-marcus/ts-blood) | Experimental TypeScript 7 compiler written in Blood, aiming for the same output as tsc. | Experimental; passes nearly all of TypeScript's own compiler tests. | Apache-2.0 |
| [TypeScript compiler (tsc)](https://github.com/microsoft/TypeScript) | [tsb](https://github.com/pc-style/tsb) | TypeScript compiler written in Blood, following TypeScript 7.1.2 options, errors and output. | New and only run on x86-64 Linux; try it beside tsc first. | Apache-2.0 |
| [TypeScript compiler (tsc)](https://github.com/microsoft/TypeScript) | [bloody-tsc](https://github.com/smolcars/bloody-tsc) | TypeScript 7 compiler that checks types and writes JavaScript, with build and watch modes. | An experiment, not for real work; says all of TypeScript's 139,974 compiler tests pass. | MIT |
| [V8 (d8)](https://github.com/v8/v8) | [v8-blood](https://github.com/yvescomputer/v8-blood) | JavaScript engine with a d8 command, an interpreter and an optimizing compiler for x64. | Says it passes 50,429 of 50,675 test262 tests; slower than Node on real libraries. | BSD-3-Clause |
| [Vite](https://github.com/vitejs/vite) | [blood-vite](https://github.com/bona-sh/blood-vite) | Drop-in fork of the Vite dev server rewritten in Blood, running on Node and other runtimes. | Experimental and a work in progress, not for real projects yet. | MIT |
| [watchexec](https://github.com/watchexec/watchexec) | [blood-watchexec](https://github.com/yuseferi/blood-watchexec) | Runs a command again whenever files change, as a Blood port of watchexec. | Described as a partial port of watchexec. | MIT |
| [ziggity](https://github.com/simoarpe/ziggity) | [bliggity](https://github.com/Den1zzDev/bliggity) | Unofficial Blood rewrite of ziggity that reads Git data in-process, without subprocesses. | See its page | LGPL |

### Terminal and file tools

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [Atuin](https://github.com/atuinsh/atuin) | [batuin](https://github.com/minpeter/batuin) | Shell history search and sync that reads and writes Atuin's own files. | Lists the Atuin parts that are simplified or missing; no Windows builds. | MIT |
| [bird-tweet-cli](https://github.com/BunsDev/bird-tweet-cli) | [bloody-bird](https://github.com/bangedorrunt/bloody-bird) | Command-line tool with 24 commands for tweets, including browser cookie extraction. | Complete port per README: all 24 commands wired and parity-audited against the TypeScript reference. | LGPL |
| [btop](https://github.com/aristocratos/btop) | [btop](https://github.com/phall1/btop) | Terminal resource monitor showing CPU, memory, disks, network and processes on Linux and macOS. | See its page | Apache-2.0 |
| [btop++](https://github.com/aristocratos/btop) | [blood-btop](https://github.com/SerJaimeLannister/blood-btop) | Terminal resource monitor, a Blood port of btop++ with its upstream dashboard layout. | Visual parity with btop; the README lists the remaining differences. | Apache-2.0 |
| [btop++](https://github.com/aristocratos/btop) | [hemotop](https://github.com/welshofer/hemotop) | Read-only terminal monitor showing CPU, memory, disk, network and a process tree. | Linux collectors have fixture tests but are unverified on a live Linux system. | Apache-2.0 |
| [Draconis++](https://github.com/xorwyrm/draconisplusplus-monorepo) | [draconisplusplus-blood](https://github.com/xorwyrm/draconisplusplus-blood) | Command-line system info program rewritten in Blood, taking the same options and config file. | Experimental rewrite; prints the same output apart from listed differences. | MIT |
| [dupeGuru](https://github.com/arsenetar/dupeguru) | [bdupes](https://github.com/gonzalogjuka/bdupes) | A read-only Windows tool that finds files with identical content, a partial dupeGuru rewrite. | Covers only the Contents scan of dupeGuru; it has no delete option. | MIT |
| [EasyClean](https://github.com/Vassity/EasyClean) | [BloodWhite](https://github.com/Vassity/BloodWhite) | Lightweight PC cleaner and cross-OS app updater, rewritten in Blood from EasyClean. | See its page | MIT |
| [FileHarbor](https://github.com/Mr-sanabi/FileHarbor) | [fileharbor-blood](https://github.com/Mr-sanabi/fileharbor-blood) | Windows NTFS scanner showing which folders use the most space, with a console and a window. | See its page | MIT |
| [fkill-cli](https://github.com/sindresorhus/fkill-cli) | [fkill-blood](https://github.com/cvpcasada/fkill-blood) | Kills processes by name, PID or port, asking the OS directly instead of running ps or lsof. | See its page | MIT |
| GNU coreutils and find | [LikelyLucid-blood-utils](https://github.com/LikelyLucid/blood-utils) | Twelve command-line tools for Linux, such as cat, cut, find, head and ls. | Its README lists the limits of each tool. | MIT |
| GNU cut, head, tail, uniq and wc | [bloodbox](https://github.com/RahilBhavan/bloodbox) | Everyday command-line tools, checked and timed against the originals. | Says most of its speed and memory goals are still open. | MIT |
| GNU grep and find | [brep](https://github.com/maria-rcks/brep) | Rewrites GNU grep and find for Linux with the same options, output and exit codes. | Says find's exec-style actions need an independent check that is not finished. | GPL-3.0 |
| GNU head | [bhead](https://github.com/iarmankhan/bhead) | Previews files or pipeline output by line or byte count, like GNU head. | See its page | MIT |
| GNU sed | [smrdotgg-bsed](https://github.com/smrdotgg/bsed) | Rewrite of GNU sed in Blood, aiming for the same options, scripts and output. | Says it takes the same options and scripts as GNU sed. | MIT |
| GNU sort | [bsort](https://github.com/smrdotgg/bsort) | Command-line sort program rewritten in Blood, with the same options and output. | See its page | MIT |
| GNU tar | [btar](https://github.com/smrdotgg/btar) | Archiving tool that spreads tar's work across all CPU cores. | Says it takes the same options and writes the same archives as GNU tar. | MIT |
| [gron](https://github.com/tomnomnom/gron) | [bgron](https://github.com/vzkn/bgron) | Turns JSON into greppable lines and back, a Blood rewrite of gron. | Says it has gron's flags, output and exit codes. | MIT |
| [Leech](https://github.com/cyriltovena/leech) | [vein](https://github.com/TryWorld2026/vein) | A Windows disk space visualizer with a treemap, 3D view and safe recycle-bin cleanup. | See its page | MIT |
| [mdoctor](https://github.com/luongnv89/mdoctor) | [mdoctor-blood](https://github.com/luongnv89/mdoctor-blood) | Checks the health of a Mac or Linux machine and cleans caches safely, written in Blood. | Early version on pre-alpha Blood; the README says to prefer the original for everyday use. | MIT |
| [OneShell (osh)](https://github.com/oneshell-sh/osh) | [osh-blood](https://github.com/oneshell-sh/osh-blood) | Clean-room POSIX sh, Bash and Zsh implementation with a JIT and a line editor. | See its page | MIT |
| [pdu (parallel-disk-usage)](https://github.com/KSXGitHub/parallel-disk-usage) | [pdu-blood](https://github.com/founderplus-labs/pdu-blood) | Disk usage tool rewritten in Blood with the same chart, JSON output and exit codes. | See its page | Apache-2.0 |
| [ranger](https://github.com/ranger/ranger) | [banger](https://github.com/Kevin-Mok/banger) | Terminal and window file manager using ranger's keys and rc.conf, rewritten in Blood. | Work in progress, according to its description. | MIT |
| sed | [FelineStateMachine-bsed](https://github.com/FelineStateMachine/bsed) | A streaming sed editor that runs scripts itself, without calling another sed. | README says it is not a byte-for-byte clone; some regex edge cases differ. | MIT |
| tar, zip, direnv, eza, fastfetch | [brattonross-blood-utils](https://github.com/brattonross/blood-utils) | Small replacements for these everyday tools, in one workspace. | A personal collection; most are smaller than the originals. | MIT |
| [toon-rs](https://github.com/jimmystridh/toon-rs) | [toon-blood](https://github.com/jimmystridh/toon-blood) | TOON v3.0 encoder, decoder and command-line converter between JSON and TOON. | Fixtures hold the 358 TOON specification test cases. | MIT |
| tree | [btree](https://github.com/ishaan-jindal/btree) | Rewrite of GNU tree(1) in pure Blood that prints a directory tree. | Early software on Blood 0.0.23; both language and tool may change. | MIT |
| tree | [bloodtree](https://github.com/suwupnil/bloodtree) | Lists directories as trees; a fast drop-in rewrite of the tree command. | Says it is a drop-in rewrite of Homebrew tree v2.3.2. | MIT |
| [VHS](https://github.com/charmbracelet/vhs) | [bloodshot](https://github.com/evalexpr/bloodshot) | Records terminal sessions from VHS tape files into GIFs, videos or screenshots. | Tested on macOS only. | MIT |
| web.py | [blood-web](https://github.com/Winterus20/blood-web) | Browserless search and fetch command-line tool, a Blood port of web.py v11, with reusable libraries. | See its page | MIT |
| [xsv](https://github.com/BurntSushi/xsv) | [bsv](https://github.com/smrdotgg/bsv) | Command-line CSV toolkit that uses all CPU cores. | Says it has the same commands, options and output as xsv. | MIT |
| [yay](https://github.com/Jguer/yay) | [argghh](https://github.com/jagrat7/argghh) | AUR helper for Arch Linux that searches, installs and upgrades packages, written in Blood. | See its page | GPL-3.0 |
| [zigdex](https://github.com/Decryptu/zigdex) | [blooddex](https://github.com/Decryptu/blooddex) | Terminal Pokémon sprite viewer ported to Blood, with byte-for-byte the same output. | See its page | MIT |
| [zoxide](https://github.com/ajeetdsouza/zoxide) | [zoxide-blood](https://github.com/Siemko/zoxide-blood) | Smarter cd command that jumps to frequently used directories, reading the same database. | Port of zoxide v0.11.0 with the same arguments, output and shell scripts. | MIT |

### Security

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [Betterleaks](https://github.com/betterleaks/betterleaks) | [bloodleaks](https://github.com/betterleaks/bloodleaks) | Experimental Blood port of Betterleaks for scanning code for leaked secrets. | Experimental; may contain bugs or incomplete feature parity. | MIT |
| [Binwalk](https://github.com/ReFirmLabs/binwalk) | [bloodwalk](https://github.com/joe-magg/bloodwalk) (link only) | Firmware analysis tool that scans for and extracts embedded file formats. | Says it follows Binwalk's upstream, which supports more formats than 3.1.0. | MIT |
| [cookie-scoop](https://github.com/jimmystridh/cookie-scoop) | [cookie-scoop-blood](https://github.com/jimmystridh/cookie-scoop-blood) | Reads your own browser cookies for local tools from Chrome, Edge, Firefox, Safari and 24 more browsers. | See its page | MIT |
| [detect-secrets](https://github.com/Yelp/detect-secrets) | [bloody-secrets](https://github.com/FuturixAI-and-Quantum-Works/bloody-secrets) | Command-line secret scanner rewritten in Blood, with the same output and baseline files. | See its page | MIT |
| [gitleaks](https://github.com/gitleaks/gitleaks) | [gitleaks-blood](https://github.com/Siemko/gitleaks-blood) | Blood port of gitleaks that finds the same secrets with the same arguments and output. | Port of v8.30.1; tested with Blood 0.0.19 on macOS arm64 and Linux; Blood is pre-alpha. | MIT |
| [gocryptfs](https://github.com/rfjakob/gocryptfs) | [bloodcryptfs](https://github.com/adelmonte/bloodcryptfs) | Encrypted filesystem in Blood, compatible with gocryptfs's on-disk format and options. | Brand new and unaudited; README advises gocryptfs for data you cannot afford to lose. | MIT |
| [Keycloak](https://github.com/keycloak/keycloak) | [hemlock](https://github.com/bunkerlab-net/hemlock) (link only) | Keycloak 26.8.4 reimplemented in Blood as one server binary, aiming for unchanged clients. | Parity list shows each endpoint's status; some default Keycloak features are missing. | Apache-2.0 |
| safe_links | [bloodlinks](https://github.com/HaitchNull/bloodlinks) | Decodes Microsoft Safe Links URLs from the clipboard and copies the original URL back. | See its page | MIT |
| [Sherlock](https://github.com/sherlock-project/sherlock) | [sherlock-blood](https://github.com/irazasyed/sherlock-blood) | Searches for a username across hundreds of social networks, at native speed. | An experimental native port of Sherlock. | MIT |

### AI tools

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [agent-hook](https://github.com/Mouhand-Kaddo/agent-hook) | [blood-hooks](https://github.com/Mouhand-Kaddo/blood-hooks) | Checks commands before coding agents such as Claude Code and Codex run them. | Says to run its tests on every build before you rely on it. | MIT |
| fazai | [bfazai](https://github.com/nathabonfim59/bfazai) | Experimental Linux tool that carries out spoken or typed requests on your Wayland desktop. | Very experimental and Linux only for now, per its warning. | MIT |
| [Firecrawl Local](https://github.com/firecrawl/firecrawl) | [firecrawl-blood](https://github.com/kllymx/firecrawl-blood) | Scrapes, crawls and maps websites to Markdown from the command line, or as a local server. | A personal experiment; four commands of Firecrawl Local are rewritten. | AGPL-3.0 |
| [FreeHand](https://github.com/microsoft/FreeHand) | [freeblood](https://github.com/darshanlarekal/freeblood) | Agent harness with TUI, plugins, MCP and skills, rewritten in Blood from FreeHand. | See its page | MIT |
| [fx](https://github.com/vercel-labs/fx) | [spurt](https://github.com/tosage05/spurt) | Coding agent from Vercel Labs, ported from Zig to Blood. | BLOOD_PORT.md tracks which parts match. | Apache-2.0 |
| [gflow-rs](https://github.com/wojciechsacewicz/gflow-rs) | [bloodflow](https://github.com/wojteksacewicz/bloodflow) | A Google Flow command line tool and MCP server for AI agents. | Full port of gflow-rs 0.6.51, with the same commands and 20 MCP tools. | MIT |
| [llama-swap](https://github.com/mostlygeek/llama-swap) | [transfusion](https://github.com/KirinDave/transfusion) (link only) | Loads and unloads local language models behind one HTTP address. | Experimental. | MIT |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | [llama.blood](https://github.com/Heman10x-NGU/llama.blood) | Runs GGUF language models on Apple Metal or NVIDIA CUDA, with a CLI and an API server. | See its page | MIT |
| [MCP reference servers](https://github.com/modelcontextprotocol/servers) | [bloodmcp](https://github.com/ahmed-dev25/bloodmcp) | The six official MCP servers in one binary: filesystem, memory, sequential-thinking, time, git and fetch. | fetch is in beta. | MIT |
| [oh-my-pi (omp)](https://github.com/can1357/oh-my-pi) | [omb](https://github.com/ericjuta/omb) | Terminal coding agent rewritten in Blood as one native binary, reading the same sessions and settings. | Early, work in progress; lacks much of what omp has. | MIT |
| [pi](https://github.com/earendil-works/pi) | [pi-blood](https://github.com/arhen/pi-blood) | Terminal coding agent pi ported to Blood, tracking pi 1.11.0. | Alpha 0.1.0; expect changes and no backward compatibility before 1.0. | MIT |
| [pi](https://github.com/earendil-works/pi) | [Ferrum](https://github.com/BlusceLabs/Ferrum) | Personal agent with an Obsidian-style memory vault, rewritten in Blood from pi. | See its page | MIT |
| [pi](https://github.com/earendil-works/pi) | [bloodborne](https://github.com/sxnzs/bloodborne) | Terminal coding agent forked from pi 1.9.1, using pi's profile and sessions without Node. | See its page | MIT |
| [Psycursis](https://github.com/Zero-State-LLC/Psycursis) | [Psycursis-blood](https://github.com/Zero-State-LLC/Psycursis-blood) | Runs 1 to 64 parallel AI cursors with 75 MCP tools in one native binary, written in Blood. | Claims exact parity with the original's 75 MCP tools. | Apache-2.0 |
| [qmd](https://github.com/bangedorrunt/qmd) | [bloody-qmd](https://github.com/bangedorrunt/bloody-qmd) | Local-first knowledge-base search engine with a CLI, SQLite store and LLM drivers. | Says it is in Phase 6: Metal GPU backend, parity fixes and final docs. | MIT |
| [RadSim](https://github.com/MBemera/Radsim) | [radsimblood](https://github.com/MBemera/radsimblood) | Terminal coding agent that edits files, runs commands and remembers between sessions. | Says to treat it as experimental. | MIT |
| RepoPrompt CE | [rpce-blood](https://github.com/dsebban/rpce-blood) | Pure-Blood backend, MCP server and CLI for RepoPrompt CE, on Linux and macOS. | Says it supports all 32 canonical MCP tools and the rpce-cli 1.10.0 CLI. | Apache-2.0 |
| [SAHI](https://github.com/obss/sahi) | [slash](https://github.com/onuralpszr/slash) | Finds small objects in large images by running a detector on tiles. | Experimental; its README says to use SAHI for real work. | MIT |
| SessionTree | [sessiontree-blood](https://github.com/taokeqin/sessiontree-blood) | Desktop app showing a tree of agents, projects and sessions from local agent logs. | See its page | MIT |
| [skills (vercel-labs CLI)](https://github.com/vercel-labs/skills) | [bskills](https://github.com/luxass/bskills) (link only) | Installs agent skills for Claude Code, Codex, Cursor and other agents. | Implements all upstream CLI commands; PARITY.md lists intentional differences. | MIT |
| [spent](https://github.com/tomismeta/spent) | [bspent](https://github.com/tomismeta/bspent) | Makes sure an agent sends each API write at most once. | Experimental; its README says to use spent in production. | MIT |
| [T3 Code](https://github.com/pingdotgg/t3code) | [b3code](https://github.com/maria-rcks/b3code) | Server for T3 Code, rewritten in Blood for Linux, so its web app runs unchanged. | Early work, not used with a real AI account yet; one fault can stop the server. | MIT |
| [whatsapp-mcp](https://github.com/verygoodplugins/whatsapp-mcp) | [whatsapp-mcp-blood](https://github.com/chrisjohnleah/whatsapp-mcp-blood) | MCP server and bridge for WhatsApp in one binary, keeping the existing message files. | The WhatsApp connection itself is still a Go library. | MIT |

### Desktop apps

See also [Hemoglobin](../apps/README.md#hemoglobin), an original web browser built in Blood.

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [Epic Asset Manager](https://github.com/AchetaGames/Epic-Asset-Manager) | [epic-asset-manager-blood](https://github.com/Daniel-Nikoulchine/epic-asset-manager-blood) | Lists, downloads and manages Unreal Engine assets, projects and engines on Linux. | See its page | MIT |
| Finder | [goamaan-Vein](https://github.com/goamaan/Vein) | Finder alternative for Apple silicon Macs, with undo for almost every change. | Version 0.1.0. | MIT |
| [frame-rust](https://github.com/aliumutidiz/frame-rust) | [sanguina](https://github.com/ismaelosuna7824/sanguina) | Live wallpaper app for macOS and Windows, a lighter rewrite of frame-rust. | See its page | GPL-3.0 |
| [frame-rust](https://github.com/aliumutidiz/frame-rust) | [frame-blood](https://github.com/trun9ko33/frame-blood) | Native Windows live wallpaper engine, a clean-room Blood port of frame-rust. | See its page | GPL-3.0 |
| [GNOME Calculator](https://gitlab.gnome.org/GNOME/gnome-calculator) | [blood-calculator](https://github.com/pedrohvsouza/blood-calculator) | GNOME Calculator rewritten in Blood for Wayland, with the same results and no toolkit. | See its page | GPL-3.0 |
| InstantJPDict | [bjpdict](https://github.com/holopengin/bjpdict) | Japanese OCR dictionary overlay for Android and Linux desktop, rewritten in Blood from the Rust version. | Rust and Rune baselines remain until the Blood version reaches parity. | AGPL-3.0 |
| [Margin](https://github.com/facundoPri/margin) | [margin-blood](https://github.com/facundoPri/margin-blood) | Floating macOS notes scratchpad that calculates answers in the margin of each line. | See its page | MIT |
| [PawCursor](https://github.com/miniongk/PawCursor) | [bloodpaw](https://github.com/tuancookiez-hub/bloodpaw) | Tiny desktop cat for Windows that chases the mouse and reacts to clicks and typing. | See its page | MIT |
| [QUANT](https://github.com/noqter/QUANT) | [Traylit](https://github.com/PranshuBasak/Traylit) | Many small tools behind one icon in the Windows tray. | Preview 0.1.0; 60 of 103 tools so far. | MIT |
| Raycast | [muoi](https://github.com/louishuyng/muoi) | Keyboard launcher for macOS that finds apps, files, notes and clipboard entries. | Calls itself a small alternative to Raycast. | MIT |
| [reliquary-archiver](https://github.com/IceDynamix/reliquary-archiver) | [blood-rqa](https://github.com/emmachase/blood-rqa) | Reads Star Rail network traffic and exports relics, light cones and characters to JSON. | A trial rewrite that does what the Rust version does. | MIT |
| [rust-slack (Rust Slack client built on GPUI)](https://github.com/Nash0x7E2/rust-slack) | [blood-slack](https://github.com/root-daemon/blood-slack) | Light native Slack client for macOS, rewritten in Blood from a Rust client. | See its page | MIT |
| [Rusty Teams](https://github.com/danieldaeschle/rusty-teams) | [bloody-teams](https://github.com/4dwaffle/bloody-teams) | Native Windows Microsoft Teams client, a rewrite of Rusty Teams in Blood. | Unofficial; relies on Teams web APIs, which can change. | MIT |
| [rustyfiles](https://github.com/gelenmedya/rustyfiles) | [opah](https://github.com/regueiroangel/opah) | A fast file manager with previews, tags and a dock, ported from rustyfiles. | See its page | MIT |
| [sbar](https://github.com/starkwm/sbar) | [sbar-blood](https://github.com/starkwm/sbar-blood) | Experimental Blood port of sbar, a macOS status bar that reads sbar's config format. | Experimental; has every item type sbar has; use sbar for everyday work. | BSD |
| [sborders](https://github.com/starkwm/sborders) | [sborders-blood](https://github.com/starkwm/sborders-blood) | Window borders daemon for macOS, a Blood port of the Swift sborders with the same config format. | Experimental Blood port. | BSD |
| [ShareX](https://github.com/ShareX/ShareX) | [ShareX-Blood](https://github.com/ShareX/ShareX-Blood) | ShareX tools as separate programs, such as a folder indexer, a hash checker and QR codes. | From the ShareX team; not the whole app, and more experimental than Canary. | GPL-3.0 |
| [skbd](https://github.com/starkwm/skbd) | [skbd-blood](https://github.com/starkwm/skbd-blood) | Keyboard shortcut daemon for macOS, an experimental Blood port of skbd. | Experimental, with no releases yet. | BSD |
| Sleepless | [cocaine](https://github.com/Jawkx/cocaine) | Keeps a MacBook awake with the lid closed, controlled from the menu bar. | See its page | MIT |
| [smooth](https://github.com/fursonek/smooth) | [BloodBar](https://github.com/TryWorld2026/BloodBar) | Chinese-first Windows 11 taskbar and shell replacement rewritten in Blood. | M3 taskbar done; multi-monitor implemented but not hardware-tested on this machine. | GPL-3.0 |
| [Smooth](https://github.com/fursonek/smooth) | [smooth-blood](https://github.com/YoouC1/smooth-blood) | Glass taskbar replacement for Windows, re-implemented in Blood with a headless renderer and CLI. | Core claims full behavioural parity with the original's OS-free core. | GPL-3.0 |
| stags | [stags-blood](https://github.com/starkwm/stags-blood) | A macOS window tagging daemon that shows chosen tags and parks other windows. | Described as an experimental Blood port of stags. | BSD |
| [WowRust](https://github.com/PauloFranco/wowrust) | [wowblood](https://github.com/PauloFranco/wowblood) | World of Warcraft addon manager for Windows. | Says it matches WowRust; release builds are unsigned. | MIT |

### Media and documents

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [Boris](https://github.com/drawmeanelephant/boris) | [boris-blood](https://github.com/drawmeanelephant/boris-blood) | Compiles Markdown into a checked content graph and HTML layouts. | Experimental; says it does not replace the original yet. | MIT |
| [Chromaprint (fpcalc)](https://github.com/acoustid/chromaprint) | [bloodprint](https://github.com/Sheraff/bloodprint) | Audio fingerprinting tool for AcoustID, a drop-in replacement for fpcalc, written in Blood. | See its page | LGPL |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | [blood-av](https://github.com/ibraschwan/blood-av) | Converts and edits WAV, FLAC and Y4M files with ffmpeg's command line. | Covers only these formats; no MP3, AAC or H.264. | MIT |
| [gifsicle](https://www.lcdf.org/gifsicle/) | [bgifsicle](https://github.com/NandkishorJadoun/bgifsicle) | Command-line GIF tool that inspects and losslessly edits GIFs, with gifsicle-compatible options. | v1 implemented; tested differentially against gifsicle 1.96. | MIT |
| [HyperFrames](https://github.com/heygen-com/hyperframes) | [bloodmotion](https://github.com/bikinmotion/bloodmotion) | Renders HTML, CSS and GSAP animations to video from the command line, without a browser. | See its page | Apache-2.0 |
| [Invoicely](https://github.com/legions-developer/invoicely) | [better-invoice](https://github.com/hazlijohar95/better-invoice) | Free invoice maker with PDF and PNG export, a Blood rewrite of Invoicely. | See its page | MIT |
| [MarkItDown](https://github.com/microsoft/markitdown) | [bloody-markitdown](https://github.com/pcstyleorg/bloody-markitdown) | Converts PDF, Office, HTML and other files to Markdown, a Blood port of MarkItDown. | Same Markdown as the original for nearly every file; exceptions are listed. | MIT |
| [Mermaid CLI (mmdc)](https://github.com/mermaid-js/mermaid-cli) | [siren](https://github.com/bilalbayram/siren) | Mermaid CLI without Chromium, rendering 23 diagram families to SVG, PNG and PDF. | Claims drop-in mmdc flags and byte-identical reproducible release builds. | MIT |
| [Mermaid CLI (mmdc)](https://github.com/mermaid-js/mermaid-cli) | [bmmdc](https://github.com/jb381/bmmdc) | Browser-free Mermaid diagram CLI rendering 13 diagram families in one native binary. | Claims full mmdc 12.2.0 CLI flag parity. | MIT |
| [music-metadata](https://github.com/Borewit/music-metadata) | [bloodtag](https://github.com/Sheraff/bloodtag) | Command-line tool that prints tags, artwork and properties of audio files as JSON. | See its page | MIT |
| [Olaf](https://github.com/JorenSix/Olaf) | [olaf-blood](https://github.com/cashil-dev/olaf-blood) | Audio fingerprinting that matches recordings against a reference. | Only the core is ported, from olaf-rs; the index on disk is not. | AGPL-3.0 |
| [OpenScreen](https://github.com/siddharthvaddem/openscreen) | [bloodscreen](https://github.com/tuancookiez-hub/bloodscreen) | Windows 11 screen recorder and demo editor, a Blood rewrite of OpenScreen. | Version 0.1, early; has run on one PC so far. | MIT |
| [pdf-inspector](https://github.com/firecrawl/pdf-inspector) | [bloody-pdf-inspector](https://github.com/bangedorrunt/bloody-pdf-inspector) | Inspects PDF files, including encrypted and damaged ones, with a CLI. | Says Phase 2 is complete, with full parity on a 46-fixture corpus. | MIT |
| [pocket-voice-recorder](https://github.com/jimmystridh/pocket-rs) | [pocket-blood](https://github.com/jimmystridh/pocket-blood) | Voice recorder with a command-line tool and a macOS menu bar app, compatible with the Rust version. | See its page | MIT |
| [Remotion](https://github.com/remotion-dev/remotion) | [blotion](https://github.com/OxFrancesco/blotion) | Makes videos from code without a browser, and can run projects written for Remotion. | PORTING.md lists which parts of Remotion's API are ported. | MIT |
| [Rotkeeper](https://github.com/drawmeanelephant/rotkeeper) | [rotkeeper-blood](https://github.com/drawmeanelephant/rotkeeper-blood) | Offline static site generator for Markdown and Textile, reimplementing Rotkeeper in Blood. | In development, version 0.1.0-dev; all 135 HTML body comparisons pass. | MIT |
| [srtla_send](https://github.com/irlserver/srtla_send) | [bloodbond](https://github.com/irlserver/bloodbond) | SRTLA bonding sender that spreads an SRT stream over several links, a drop-in rewrite. | See its page | MIT |
| [stream-buffer-engine](https://github.com/elmir39/stream-buffer-engine) | [stream-buffer-engine-blood](https://github.com/elmir39/stream-buffer-engine-blood) | Plays Kick, Twitch and YouTube live streams, saving them so playback resumes where you paused. | See its page | MIT |
| [Streamlink](https://github.com/streamlink/streamlink) | [bloodstream](https://github.com/Wibias/bloodstream) | Plays Twitch, Kick and YouTube streams on Windows, with Streamlink-compatible options. | See its page | MIT |
| [SVGO](https://github.com/svg/svgo) | [fleam](https://github.com/regueiroangel/fleam) | SVG optimizer, a port of SVGO's default preset, as a command and an npm package. | See its page | MIT |
| [Typst](https://github.com/typst/typst) | [typst-blood](https://github.com/jmorrell/typst-blood) | Typst typesetting engine rewritten in Blood, with no garbage collector. | Says output is byte-identical to Typst across 15 validated stages. | Apache-2.0 |

### Servers and data

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [burrmill](https://github.com/nuthatch-org/burrmill) | [burrmill-blood](https://github.com/nuthatch-org/burrmill-blood) | Analytical SQL engine for local Parquet files. | Pre-alpha; compares its answers with DuckDB. | Apache-2.0 or MIT |
| [DuckDB](https://github.com/duckdb/duckdb) | [buckdb](https://github.com/GJMcClintock/buckdb) | Desktop app to explore local data files with a DuckDB-compatible SQL engine. | See its page | MIT |
| [Inngest](https://github.com/inngest/inngest) | [TheLiberal-vein](https://github.com/TheLiberal/vein) | Runs background workflows that survive a crash, with the Inngest API and a web inspector. | See its page | MIT |
| [Monita v1.3.0](https://github.com/PT-Perkasa-Pilar-Utama/monita) | [arbo-monitor](https://github.com/ARBO-TEAM/arbo-monitor) | Self-hosted uptime monitor with heartbeats, incidents, status pages, tickets and PDF reports. | See its page | MIT |
| [Redis](https://github.com/redis/redis) | [redblood](https://github.com/JeshuaCastro/redblood) | Redis-compatible in-memory server that can save to a log or a snapshot. | Pre-alpha; only for experiments on a network you trust. No TLS. | MIT |
| [WordPress](https://github.com/WordPress/WordPress) | [jpcaparas-bloodpress](https://github.com/jpcaparas/bloodpress) | Publishing system written in Blood, working toward WordPress 7.2 compatibility. | For testing only; STATUS.md lists which features work. | LGPL |
| [WordPress](https://github.com/WordPress/WordPress) | [thpolitis-bloodpress](https://github.com/thpolitis/bloodpress) | WordPress-compatible CMS that serves imported WordPress sites at the same URLs. | See its page | MIT |
| [WordPress](https://github.com/WordPress/WordPress) | [ypanagidis-bloodpress](https://github.com/ypanagidis/bloodpress) | Serves WordPress sites from a native server on PostgreSQL, with no PHP. | See its page | MIT |

### Design, engineering and science

| Original | Blood port | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| [Blender](https://www.blender.org) | [blood-blender](https://github.com/lassejlv/blood-blender) | Blood port of Blender 5.3.1 with an MCP server so an agent can operate it. | 2,602 of 4,156 features done (62.6%), counted on 25 December 2026. | GPL-3.0 |
| [Bob](https://github.com/bndrwe/bob) | [bob-blood](https://github.com/taokeqin/bob-blood) | 3D modeling, lighting and rendering engine that AI agents drive with scripts. | Based on Bob 1.3.1; its README is still the one from the original. | MIT |
| Hainbuch CAD | [hainbuch-cad-blood](https://github.com/server-elo/hainbuch-cad-blood) | Parametric 3D mechanical CAD and engineering platform with CLI, web and desktop. | Says it is a complete, verified rewrite of Hainbuch CAD v19.0.1. | MIT |
| HOMER | [bloodhomer](https://github.com/edmundmiller/bloodhomer) | Blood port of HOMER 4.11.1 GRO-seq commands with byte-identical outputs. | Only the listed commands and options are ported; other HOMER features are not. | GPL-3.0 |
| icoFoam (OpenFOAM) | [hemofoam](https://github.com/mariuswin/hemofoam) | Re-implements OpenFOAM's icoFoam laminar incompressible flow solver in Blood. | Only icoFoam is ported so far; compared against OpenFOAM v2606. | MIT |
| [KiCad](https://gitlab.com/kicad/code/kicad) | [BackplaneWorks-kicad-blood](https://github.com/BackplaneWorks/kicad-blood) | Experimental port of KiCad's board and schematic engine, with a Rust desktop editor. | Experimental; not a replacement for KiCad yet. | GPL-3.0 |
| [KiCad](https://gitlab.com/kicad/code/kicad) | [nyaaarc-kicad-blood](https://github.com/nyaaarc/kicad-blood) | A headless KiCad rewrite with CLI, design rule checks, exports and an MCP server. | Pre-alpha clean-room rewrite; README warns to check fabrication exports before ordering boards. | MIT |
| [pints_caller (PINTS)](https://github.com/hyulab/PINTS) | [bloodpints](https://github.com/edmundmiller/bloodpints) | Native drop-in for pints_caller that calls peaks from nascent transcript BAM files. | Claims byte-identical peak calls and no Python, bedtools or htslib at run time. | GPL-3.0 |
| [Sculta](https://github.com/wrong-nebula/sculta) | [scalpta](https://github.com/jhsu/scalpta) | Headless 3D polyhedral modeling engine with a CLI, software renderer and MCP server. | See its page | GPL-3.0 |
| [Sculta](https://github.com/wrong-nebula/sculta) | [sculta-blood](https://github.com/yosalama/sculta-blood) | Turns a text script into a 3D model, a preview, or a dimensioned drawing. | See its page | GPL-3.0 |
| [SolidCraft](https://github.com/tangency-labs/solidcraft) | [BloodCraft](https://github.com/UPSLN/BloodCraft) | Parametric 3D CAD engine with desktop IDE, CLI and MCP server, in pure Blood. | Says it targets complete functional parity with SolidCraft. | MIT |

### Library collections

Not a port of one program. Listed by hand, because it is many small libraries in one repository.

| Original | Blood project | What it does | Progress, says its README | License |
| --- | --- | --- | --- | --- |
| none, 46 own modules | [BloodKit](https://github.com/luizsdev/BloodKit) | 46 native Blood modules for images, audio, text, time series, tables and geometry, usable from Python, Node.js, Swift and C. Also three Swift libraries and a gesture simulator. | Release 0.2.0, calls the packages experimental; prebuilt only for macOS 15+ on Apple Silicon | MIT |

## More ports, found by search

204 more projects, added on 27 December 2026. They are sorted by kind, then by the name of the original.

> **Nobody at MOR has opened these yet.** A language model sorted them by name, description and topics only. The text in
> each row is the project's own description on GitHub, unchanged. Some rows will be wrong, and some projects will be
> early or unfinished.

89 of them have no license file, or one that GitHub does not recognise. They are marked "None" or "Unclear" in the last
column. Without a license you may read the code, but you have no right to copy or change it. Ask the author first.

### Command line tools (119)

| Original | Blood port | What its page says | License |
| --- | --- | --- | --- |
| anda | [anda-blood](https://github.com/argenkiwi/anda-blood) | Programs as graphs: atomic nodes connected by their outcomes. A Blood port of anda. | None |
| anydoc | [bloody-anydoc](https://github.com/bangedorrunt/bloody-anydoc) | Pure-Blood port of firecrawl/anydoc: documents to GitHub-Flavored Markdown. | Unclear |
| aoc-cli | [baoc](https://github.com/WillCraig/baoc) | baoc — a clean-room reimplementation of the Advent of Code CLI (aoc-cli) in Blood. | None |
| apkanalyzer | [biopsy](https://github.com/AhmetSIRIM/biopsy) | Looks inside an APK, fast. The commands and output of apkanalyzer in one small program, written in Blood. | MIT |
| ast-grep | [bdtg](https://github.com/arobida/bdtg) | ast grep written in blood. | None |
| AutoCAD | [vellum](https://github.com/Archee-Studio/vellum) | The headless AutoCAD agents love, written in Blood. | MPL-2.0 |
| bash | [bsh](https://github.com/maria-rcks/bsh) | A shell that runs bash scripts. | MIT |
| bat | [bat-blood](https://github.com/lnwthai1688-cyber/bat-blood) | Tiny cat with line numbers in Blood, inspired by bat. | None |
| CaDiCaL | [cadical-blood](https://github.com/paperbenni-bot/cadical-blood) | CDCL SAT solver written in Blood, a memory-safe port of CaDiCaL. | None |
| cai | [cai-blood](https://github.com/lnwthai1688-cyber/cai-blood) | Tiny multi-provider AI CLI router in Blood, inspired by cai (Rust). | None |
| Calibre | [caliblood](https://github.com/SV-stark/caliblood) | Pure-Blood Calibre-compatible CLI toolkit for EPUB metadata, polishing, conversion, and calibredb library management. | MIT |
| cast | [evm-blood](https://github.com/nuthatch-org/evm-blood) | Pure-Blood EVM bytecode executor and cast-style CLI with compiler-enforced zero-needs interpreter core, verified against Ethereum execution-spec tests. | None |
| ccusage | [bccusage](https://github.com/try-to-fly/bccusage) | Blazing-fast local AI coding agent token & cost tracker written in pure Blood (158x–960x faster than ccusage on 11GB SQLite logs). | MIT |
| Chatterbox | [witness](https://github.com/chris9154/witness) | Chatterbox text to speech as one standalone program, written in Blood. No Python, no PyTorch. | MIT |
| chezmoi | [bmoi](https://github.com/Blood-Labs/bmoi) | A single-binary CLI that keeps a dotfiles folder and your live home files in step, both ways, with backups and no first-run guessing. | MIT |
| ClickHouse | [filipnyquist-bloodhouse](https://github.com/filipnyquist/bloodhouse) | Bloodhouse is a performant Clickhouse client written in Blood. | MIT |
| cloc | [blood-cloc](https://github.com/caspiano/blood-cloc) | Count Lines of Code in Blood. | MIT |
| ClojureScript | [cljs-ts](https://github.com/stasgavrylov/cljs-ts) | ClojureScript-to-JavaScript and TypeScript declaration compiler written in Blood (no JVM). | None |
| cmatrix | [bmatrix](https://github.com/phall1/bmatrix) | cmatrix, remade in Blood. | MIT |
| Codex | [codex-blood](https://github.com/lnwthai1688-cyber/codex-blood) | Tiny coding agent CLI inspired by Codex in Blood. | None |
| coreutils | [bcore](https://github.com/maria-rcks/bcore) | cat, sort, cp and the rest, but faster. | MIT |
| cowsay | [foxsay](https://github.com/henningsieh/foxsay) | A Cowsay-style speech-bubble CLI written in Blood — learning and testing project. | MIT |
| curl | [burl](https://github.com/maria-rcks/burl) | curl, but faster for everyday downloads. | MIT |
| CyberChef | [bloodChef](https://github.com/slfg/bloodChef) | A CyberChef CLI written in Blood. | GPL-2.0 |
| diff | [blood-diff](https://github.com/ibraschwan/blood-diff) | Line diff with unified output that patch and git apply accept, plus statistics, JSON hunks and a standalone HTML page. | MIT |
| diff | [maria-rcks-bdiff](https://github.com/maria-rcks/bdiff) | diff, but faster. | MIT |
| diff | [smrdotgg-bdiff](https://github.com/smrdotgg/bdiff) | A fast diff in pure Blood that can take the place of GNU diff: all its options and formats, checked byte for byte. | MIT |
| digiKam | [facetidy](https://github.com/adb-lab/facetidy) | FaceTidy sorts your photos and videos by the people in them. Free, private, runs on your own PC. Built with Blood + Rust. | MIT |
| Docker | [KAIA-SYSTEMS-clot](https://github.com/KAIA-SYSTEMS/clot) | Docker's commands without a daemon and without root, written in Blood. | MIT |
| Docker Compose | [bontempa-hemodock](https://github.com/bontempa/hemodock) | A small Docker container and Compose stack manager for one Linux machine, written in Blood. | MIT |
| du | [blood-scan](https://github.com/ibraschwan/blood-scan) | Parallel disk-usage scanner that totals folders like du and lists build and dependency folders that are usually safe to delete. | MIT |
| eza | [eza-blood](https://github.com/lnwthai1688-cyber/eza-blood) | Tiny ls with icons in Blood, inspired by eza. | None |
| fd | [fd-blood](https://github.com/lnwthai1688-cyber/fd-blood) | Tiny file finder in Blood, inspired by fd. | None |
| ffmpeg | [bloodmpeg](https://github.com/HarjjotSinghh/bloodmpeg) | A media converter written in Blood. Transcode H.264 and AAC, filter clips and write HLS with bmpeg. No FFmpeg runtime required. | MIT |
| find | [bloody-find](https://github.com/KostasKgr/bloody-find) | A safer find for coding agents: runs GNU find only for searches that read and print. | MIT |
| fish | [brash](https://github.com/Blood-Labs/brash) | Fish-compatible shell in Blood, built so a command pasted out of an AI terminal becomes one line you can run. | None |
| FluxDL | [fluxdl-blood](https://github.com/Deivid-p-Apps/fluxdl-blood) | FluxDL reescrito do zero em Blood (Fase 0: prova de viabilidade Android via Blood Native/Expo). GPL-3.0-only. FluxDL original (Kotlin/Rust): ver Deivid-p-Apps/fluxdl. | GPL-3.0 |
| fx | [blood-code](https://github.com/tt67wq/blood-code) | fx agent rewritten in Blood: codemode-first personal coding agent. | None |
| fzf | [bite](https://github.com/weskor/bite) | A fast fuzzy picker for the terminal, written in Blood. | MIT |
| fzf | [fzf-blood](https://github.com/lnwthai1688-cyber/fzf-blood) | Tiny fuzzy finder in Blood, inspired by fzf. | None |
| gd-tools | [gd-tools-in-blood](https://github.com/mansyar/gd-tools-in-blood) | Blood-native gd-tools implementation with a pinned Python compatibility oracle. | None |
| gemini-cli | [gemini-cli-blood](https://github.com/lnwthai1688-cyber/gemini-cli-blood) | Tiny AI assistant CLI inspired by gemini-cli in Blood. | None |
| gexi | [Gexix](https://github.com/justdoswift/Gexix) | Gexix: Gexi rewritten in Blood — native terminal workspace UI with split panes, session sidebar and Sweet RPC transcript. | None |
| gh | [bh](https://github.com/maria-rcks/bh) | gh, but it starts instantly. | MIT |
| Ghidra | [bludra](https://github.com/flarialmc/bludra) | A decompiler in Blood, begun as a translation of Ghidra's. | Apache-2.0 |
| git | [bgit](https://github.com/wlkr-si/bgit) | Many of Git's commands, with big reads split between your cores. Written in Blood. | MIT |
| Gradle | [bloodle](https://github.com/BaptisteGarcin/bloodle) | A Gradle replacement for Java and Kotlin JVM builds, with an engine written in Blood. Hands anything it does not understand to Gradle. Experimental. | None |
| hadolint | [hemolint](https://github.com/mschieller/hemolint) | Finds mistakes and bad practices in Dockerfiles. A fast port of hadolint to Blood, with the shell checks built in. | GPL-3.0 |
| hexyl | [bhex](https://github.com/iarmankhan/bhex) | Streaming terminal hex viewer in Blood, tested against hexyl. | MIT |
| hexyl | [bhexyl](https://github.com/sharifhsn/bhexyl) | Rewriting hexyl in Blood vs. idiomatic Rust (lexopt+fearless_simd+rayon) vs. #![no_std] Rust — controlled perf, startup, size, and real-terminal study. | None |
| htop | [blood-htop](https://github.com/tedin7/blood-htop) | An interactive process viewer for Linux, in the spirit of htop, written in Blood. | MIT |
| htop | [bloodtop](https://github.com/sauryagur/bloodtop) | Minimal Linux terminal system monitor written in Blood. | MIT |
| htop | [hemovane](https://github.com/bontempa/hemovane) | A small system monitor for Linux and macOS, written in Blood. | MIT |
| htop | [moniblood](https://github.com/metalpoch/moniblood) | Monitor de recursos para terminal escrito en Blood (CPU, RAM, GPU AMD/NVIDIA, red, discos, procesos). | MIT |
| htop | [qtop](https://github.com/burakbuilds/qtop) | A simple system monitor for the terminal on macOS, written in Blood. | MIT |
| hyperfine | [hyperfine-blood](https://github.com/lnwthai1688-cyber/hyperfine-blood) | Tiny benchmark stats in Blood, inspired by hyperfine. | None |
| JMeter | [oximeter](https://github.com/QAInsights/oximeter) | Proof-of-concept JMeter .jmx load-test runner written in Blood with HTTP/HTTPS benchmarks vs Apache JMeter 5.6.3. | MIT |
| jq | [bq](https://github.com/maria-rcks/bq) | jq, but faster. | MIT |
| jq | [jq-blood](https://github.com/lnwthai1688-cyber/jq-blood) | Tiny JSON formatter in Blood, inspired by jq. | None |
| just | [just-blood](https://github.com/lnwthai1688-cyber/just-blood) | Tiny recipe lister in Blood, inspired by just. | None |
| Keka | [bld](https://github.com/suwupnil/bld) | Fast, minimal macOS archiver & Metal blood-tank treemap written in Blood (317 KB CLI, 494 KB GUI, 3.3x faster than Keka). | MIT |
| lazygit | [lazygit-blood](https://github.com/lnwthai1688-cyber/lazygit-blood) | Tiny Git terminal UI inspired by lazygit in Blood. | None |
| Lean 4 | [blean](https://github.com/querygraph/blean) | An experimental implementation of Lean 4 in Blood. | Apache-2.0 |
| less | [bless](https://github.com/hyein-cbio/bless) | A terminal pager written in Blood for fast navigation of large text files. | MIT |
| llama.cpp | [Traves-Theberge-llama.blood](https://github.com/Traves-Theberge/llama.blood) | LLM inference written in Blood. | MIT |
| llama.cpp | [llm.blood](https://github.com/bruce3401/llm.blood) | A small Llama inference engine in Blood, as floats or INT8 on many threads, tested against llama2.c. | Apache-2.0 |
| ls | [lsb](https://github.com/74k1/lsb) | ls(1), written in Blood. | MIT |
| lsof | [portwho](https://github.com/iarmankhan/portwho) | Find which local process and project owns a listening TCP port. Written in Blood. | MIT |
| Lua | [lua.blood](https://github.com/daniprol/lua.blood) | Lua interpreter in blood. | MIT |
| Lua | [oplusplus](https://github.com/lutvzn/oplusplus) | O++: a Lua 5.5 interpreter written in Blood, embeddable from Blood, C and any language with a C FFI. | MIT |
| MarkItDown | [markitdown-blood](https://github.com/lnwthai1688-cyber/markitdown-blood) | Tiny document-to-Markdown converter inspired by MarkItDown in Blood. | None |
| neofetch | [bloodfetch](https://github.com/mortezaom/bloodfetch) | Minimal system info tool for Windows, Linux and macOS, written in Blood. | MIT |
| Nix | [Vsection](https://github.com/cinderflaer/Vsection) | Reproducible, zero-Nix, rootless, disposable Linux FHS workspaces for coding agents — written in 100% Pure Blood. | MIT |
| nmap | [bmap](https://github.com/jesusprubio/bmap) | The first network mapper built for (and by) AI agents. Written in blood. | MIT |
| noodle | [boodle](https://github.com/crqch/boodle) | A Blood-language terminal client for Moodle - port of Noodle. | None |
| npm | [gush](https://github.com/Grandbusta/gush) | Gush Fast npm installs from a shared store. Drop-in npm replacement written in Blood: same package-lock.json, up to 13× faster installs. | None |
| Pants | [nabrok](https://github.com/jackfriedson/nabrok) | Agentic, verifiable build system in Blood (Pants-inspired). | None |
| Pensyve | [pensyve-blood](https://github.com/lnwthai1688-cyber/pensyve-blood) | Tiny persistent memory for AI agents in Blood, inspired by Pensyve (Rust). | None |
| Playwright | [bloodwright](https://github.com/raihankhan-rk/bloodwright) | Ultra-low-resource drop-in Playwright alternative built on Blood. | Apache-2.0 |
| Postman | [bloodreq](https://github.com/sn41lz/bloodreq) | Postman without Electron, written in Blood: native HTTP/REST/GraphQL client, .http & Postman v2.1 runner, 115k req/s load tester, and 4.2 MiB local Web UI. | MIT |
| pre-commit | [medmo13-clot](https://github.com/medmo13/clot) | clot — Stop leaks at the commit. A 1.60 MiB drop-in pre-commit + gitleaks replacement written in Blood (libc.so.6 only, SimFs CAS, Landlock sandbox). | MIT |
| procps | [bproc](https://github.com/maria-rcks/bproc) | ps, ss, lsof, kill, mount and more, but faster. | MIT |
| Psychoscript | [bloodyscript](https://github.com/peculiarnewbie/bloodyscript) | A JavaScript engine for sandboxed programs, written in Blood. A modified fork of Anomaly's Psychoscript port. | MIT |
| pysheds | [bloodsheds](https://github.com/raythurman2386/bloodsheds) | Pure-Blood port of pysheds: dependency-free raster hydrology, CLI, and zero-import WASM. | GPL-3.0 |
| qbsp | [blood-qbsp](https://github.com/gsimone/blood-qbsp) | An incremental Quake map compiler written in Blood. Build BSP29 and BSP2 maps with collision, parallel visibility and bounced RGB lighting. | None |
| ripgrep | [rg-blood](https://github.com/lnwthai1688-cyber/rg-blood) | Tiny grep in Blood, inspired by ripgrep. | None |
| rofi-monitor-selector | [rofi-monitor-selector-blood](https://github.com/gmatheu/rofi-monitor-selector-blood) | Shameless vibe-coded blood port of rofi-monitor-selector (Simple script using Rofi as GUI to setup multi-monitor environment.). | None |
| rtk | [rtk-blood](https://github.com/lnwthai1688-cyber/rtk-blood) | Tiny token-saving CLI proxy inspired by rtk in Blood. | None |
| Ruby | [blood-ruby](https://github.com/Spaceghost/blood-ruby) | An experimental Ruby interpreter in Blood with native and WebAssembly builds, a live playground, and four-runtime benchmarks. | None |
| rustc | [Quarz](https://github.com/cinderflaer/Quarz) | Ultra-fast Rust compiler, formatter, linter, LSP, and toolchain written 100% in Pure Blood. Single native binary, zero LLVM. | MIT |
| rustcalc3 | [bloodcalc](https://github.com/George-lewis/bloodcalc) | Unmaintained AI rewrite of rustcalc3 in Blood, made to try out the language. | None |
| say | [curdle](https://github.com/hex248/curdle) | macOS's say, rebuilt in Blood for every platform. | MIT |
| scrcpy | [hydraulics](https://github.com/fairly-certain/hydraulics) | Low-latency Android screen mirroring, resident HYD1 daemon, and agent RPC runtime written in Blood. | Apache-2.0 |
| sed | [bed](https://github.com/maria-rcks/bed) | sed, but faster. | GPL-3.0 |
| shellcheck | [limulus](https://github.com/mschieller/limulus) | Finds mistakes in shell scripts. A fast port of ShellCheck to Blood, as a program and a library. | GPL-3.0 |
| Starship | [rook](https://github.com/raythurman2386/rook) | A Starship-compatible cross-shell prompt written in pure Blood. | MIT |
| stirling-pdf | [stirling-pdf-blood](https://github.com/lnwthai1688-cyber/stirling-pdf-blood) | Tiny PDF tools inspired by stirling-pdf in Blood. | None |
| tail | [cheminee](https://github.com/atostivint/cheminee) | cheminee : un tail -f de logs d'erreur qui brulent comme un feu de bois. Terminal et page web executes en Blood (WebAssembly). | None |
| talkmaster | [talkmaster-blood](https://github.com/rmoriz/talkmaster-blood) | Blood reimplementation of talkmaster, a PODML episode renderer. | GPL-3.0 |
| TeX Live | [texlive-blood](https://github.com/plei99/texlive-blood) | Pure-Blood rewrite of the compiled TeX Live 2026 suite and benchmark harness. | None |
| tmux | [bmux](https://github.com/qapquiz/bmux) | Agent-aware terminal multiplexer in Blood with native OSC 7501 status. | None |
| tokei | [blood-tokei](https://github.com/huanglizhuo/blood-tokei) | tokei rewritten in the Blood programming language. | Unclear |
| traceroute | [btraceroute](https://github.com/wmclendon/btraceroute) | Traceroute in Blood. | MIT |
| tsc | [celados-vein](https://github.com/celados/vein) (archived) | Ahead-of-time TypeScript compiler and 68 KB native microkernel runtime, written 100% in Blood. | MIT |
| tsrs | [aintoniodev-ts-blood](https://github.com/aintoniodev/ts-blood) | High-performance TypeScript compiler and type checker ported from tsrs to Blood. | None |
| uv | [ir](https://github.com/medmo13/ir) | Infrarouge (ir) — A fast, 2.89 MiB Python package & environment manager written in Blood. uv is ultraviolet; ir is infrarouge. | MIT |
| uv | [uv-blood](https://github.com/wired-layer-co-labs/uv-blood) | Rewrite of uv in Blood. | None |
| vim | [bloody](https://github.com/harciufff/bloody) | my own vim-style editor but in blood. | None |
| vtracer | [blood-vtracer](https://github.com/tedin7/blood-vtracer) | Pure-Blood raster-to-SVG and ASCII DXF contour vectorizer with median-cut quantization, RDP simplification, cubic Bezier smoothing, and WebAssembly target. | MIT |
| WinRAR | [BloodyRAR](https://github.com/t12lve/BloodyRAR) | Winrar alternative, but written in blood. | MIT |
| wizard-rs | [wizard-blood](https://github.com/hegjon/wizard-blood) | The Omarchy ISO installer wizard in Blood, a port of wizard-rs. | MIT |
| workers-rs | [workers-blood](https://github.com/slovakian/workers-blood) | Cloudflare Workers SDK, WIT RPC codegen, and Wasm build CLI rewritten from workers-rs in Blood. | Apache-2.0 |
| wrk | [bloodwrk](https://github.com/mcroydon/bloodwrk) | A fast, pure-Blood HTTP/1.1 load generator and benchmarking CLI in the spirit of oha and wrk. | MIT |
| Yoast | [vrakhir](https://github.com/sergiotapia/vrakhir) | The AI-agent-first Yoast alternative. A fast native CLI in Blood for SEO, readability, schema, and AEO audits with built-in SQLite history. | MIT |
| youtube-dl | [youtube-dl-blood](https://github.com/lnwthai1688-cyber/youtube-dl-blood) | Tiny video downloader helper inspired by youtube-dl in Blood. | None |
| yq | [yq-blood](https://github.com/lnwthai1688-cyber/yq-blood) | Tiny YAML query in Blood, inspired by yq. | None |
| yt-dlp | [yt-blood](https://github.com/Utkarshchaudhary009/yt-blood) | Blood-native rewrite of yt-dlp and YouTube transcripts for humans and agents. | None |
| yt-dlp | [yt-dlp-blood](https://github.com/lnwthai1688-cyber/yt-dlp-blood) | Tiny video downloader in Blood, inspired by yt-dlp. | None |
| zoxide | [lnwthai1688-cyber-zoxide-blood](https://github.com/lnwthai1688-cyber/zoxide-blood) | Tiny smart cd in Blood, inspired by zoxide. | None |

### Apps (56)

| Original | Blood port | What its page says | License |
| --- | --- | --- | --- |
| Activity Monitor | [manette](https://github.com/Drdruide/manette) | The Task Manager your Mac was missing, written in Blood. | MIT |
| agterm | [agterm-blood](https://github.com/dimonb/agterm-blood) | A clone of agterm, the macOS terminal for agents, written in Blood. | MIT |
| BetterDisplay | [ashlardisplay](https://github.com/sinhong2011/ashlardisplay) | Your screens and sound, in one place. For Windows, with LG TV and RAM light plugins. | MIT |
| Blender | [blender-blood](https://github.com/codejunkie99/blender-blood) | Zero-unsafe Blender-inspired 3D suite in Blood: BMesh, Sculpt, Grease Pencil, Volumetric Smoke/Fluid, Shader/Geo/Compositor Nodes, bpy Scripting, VSE, real .blend 2.83-5.0.3 I/O, Apple Metal GPU Cycles, and native Metal UI. | None |
| Bob | [DECRUX9812-bob-blood](https://github.com/DECRUX9812/bob-blood) | Bob (3D modeling + path tracing for AI agents) rebuilt end to end in Blood: 30,708 lines, 32/32 benchmark parity, same pictures. | Unclear |
| Chatterino | [coven](https://github.com/datagutt/coven) | Twitch, Kick and YouTube chat in one native Mac app, with a small self-hosted server that never stops reading. Written in Blood. | MIT |
| Discord | [bludcord](https://github.com/binoverfl0w/bludcord) | A Discord client written in Blood. | MIT |
| Docker | [AnonJon-hemodock](https://github.com/AnonJon/hemodock) | Docker for your Mac, 8 times smaller than Docker Desktop. A small, fast window with its own engine, written in Blood. | MIT |
| Docker Desktop | [hemopod](https://github.com/shivamnarkar47/hemopod) | See your Docker containers and start or stop the engine without Docker Desktop's window. A native Windows app written in Blood. | MIT |
| Excel | [bloodsheet](https://github.com/santhoshkammari/bloodsheet) | A Linux spreadsheet that looks like Excel online, starts in milliseconds and opens 10-million-row CSVs. Written in Blood. | MIT |
| GNOME Sushi | [Glimpse](https://github.com/ExtraBinoss/Glimpse) | A native file previewer for GNOME Files, written in Blood. Press Space to browse images, PDFs, video and 3D models, or edit text in place. | None |
| Google Drive | [BDrive](https://github.com/tomasacebal/BDrive) | Google Drive, but in Blood. | None |
| HMRC Basic PAYE Tools | [basic-paye-mac-app](https://github.com/chrisjohnleah/basic-paye-mac-app) | Free open-source native macOS launcher (Blood + WebKit) for HMRC Basic PAYE Tools, plus a teardown of the 4 macOS bugs in v26.1. | None |
| IDM | [artery](https://github.com/tethor/artery) | Blazing-fast native download manager (IDM alternative) written in Blood — parallel ranged downloads, resume, polished shadcn-style desktop UI. | Unclear |
| iMessage | [blood-messages](https://github.com/peterpme/blood-messages) | The iMessage app rebuilt in Blood Lang. | None |
| instantWM | [instantWM-blood](https://github.com/paperbenni-bot/instantWM-blood) | instantWM rewritten in Blood: hybrid tiling window manager for X11 and Wayland. | None |
| KDE Connect | [btether](https://github.com/vedantdadhich21/btether) | Low-memory KDE Connect client for macOS: Blood daemon + native AppKit menu bar + SwiftUI window helper. | GPL-2.0 |
| kitty | [bitty](https://github.com/Blood-Labs/bitty) | A transparent, Fibonacci-tiled terminal in Blood for Linux X11, built to put a Fish prompt on screen faster than Kitty. | None |
| Ladybird | [bloodbird](https://github.com/codebam/bloodbird) | 1:1 Ladybird browser port in Blood (0.0.21). | None |
| lima | [mattmartinez-Vial](https://github.com/mattmartinez/Vial) | Local Linux virtual machines for Docker on macOS and Linux. Written in Blood. | MIT |
| Mattermost | [ebachat-blood](https://github.com/ebac-online/ebachat-blood) | Native Mattermost client written in Blood: Windows, Linux, macOS, Android. | None |
| mdeditor-rs | [mdeditor-blood](https://github.com/JorgeAgar/mdeditor-blood) | Native Linux Markdown viewer & live editor ported from mdeditor-rs to Blood. | None |
| Neovim | [bvim](https://github.com/qapquiz/bvim) | A fast, batteries-included, Neovim-inspired modal text editor written in Blood. | MIT |
| Notepad | [NotepadBlood](https://github.com/culuagrok/NotepadBlood) | A lightweight, portable text and code editor for Windows x64, built with Blood and Win32. Includes syntax highlighting, multi-cursor editing, tabs and automatic draft recovery. | MIT |
| Notion | [buarlski](https://github.com/buarli/buarlski) | A small, local-first, Notion-like notes app written in Blood. | MIT |
| Notion | [potion](https://github.com/pranavkarthik10/potion) | A native Notion client for the Mac, written in Blood. | MIT |
| OBS Studio | [OpenBloodcasterSoftware](https://github.com/t12lve/OpenBloodcasterSoftware) | OBS, written in blood (experimental) — Fork of obsproject/obs-studio. | None |
| Obsidian | [bloodmark](https://github.com/Ness-alt/bloodmark) | Local-only Obsidian-style Markdown editor built in Blood: wikilinks, backlinks, search, two themes. | MIT |
| Obsidian | [bloodsidian](https://github.com/sakib3201/bloodsidian) (link only) | A note taking app written in blood with direct vault compatibility with obsidian. | MIT |
| Omamix | [hemomix](https://github.com/timsonner/hemomix) | Blood 0.0.19 audio mixer inspired by Omamix. | None |
| palscape | [palscape-blood](https://github.com/sithtoast/palscape-blood) | Palscape clients written in Blood: a terminal client, and native windows on Linux and Windows. A proof of concept. | MIT |
| PCSX2 | [bcsx2](https://github.com/maria-rcks/bcsx2) | A PlayStation 2 emulator for Mac and Linux. | MIT |
| QDirStat | [BDirStat](https://github.com/Nay78/BDirStat) | A read-only Linux disk usage explorer written in Blood, inspired by QDirStat. Animated treemaps, incremental scanning and a 3× loupe. | MIT |
| QEMU | [blood-arm64](https://github.com/nozamdavid/blood-arm64) | AArch64 interpreter in Blood. Boot ARM64 Linux with a framebuffer desktop, VirtIO, SMP, snapshots and an optional Wasm JIT. | None |
| Raycast | [thetylerreiff-Bloodcast](https://github.com/thetylerreiff/Bloodcast) | A stupidly fast Raycast rewrite for macOS, built in Blood. | None |
| Rex | [rex-blood](https://github.com/maximilianpw/rex-blood) | Unofficial desktop client for Rex, written in Blood (mirror of tangled.org/maximilian.pw/rex-blood). | MIT |
| Rocket.Chat | [ergol](https://github.com/AzaWoodyy/ergol) | An unofficial macOS client for Rocket.Chat, written in Blood. | MIT |
| ScanNCut | [cutline](https://github.com/thesammykins/cutline) | Open ScanNCut design studio written in Blood. | MIT |
| Skydive | [blood-rain](https://github.com/leviathofnoesia/blood-rain) | Our own take on OpenAI's Skydive: a Windows app that sees your screen and uses your computer for you. Works with any model. | MIT |
| spaceman | [vena](https://github.com/odonckers/vena) | A Blood rewrite of anomalyco/spaceman, a tiling window manager for macOS. | None |
| Spotify | [praffiii-vein](https://github.com/praffiii/vein) | A Spotify player for the macOS menu bar, written in Blood. | MIT |
| Spotify | [systol](https://github.com/AzaWoodyy/systol) | An unofficial macOS client for Spotify, written in Blood. | MIT |
| Spotify | [timbre-blood](https://github.com/webville-dev/timbre-blood) | A native Spotify player for Linux, written in Blood. | None |
| Spotlight | [lassejlv-bloodcast](https://github.com/lassejlv/bloodcast) | A better spotlight for your mac, written in Blood. Cross-platform too. | None |
| Tailscale | [grayscale](https://github.com/OneNoted/grayscale) | A native Tailscale app for Linux, written in Blood! | MIT |
| Task Manager | [taskman](https://github.com/XeinTDM/taskman) | Compact native Windows Task Manager in Blood. Proof that a single developer can ship a small, fast process monitor. | MIT |
| Task Manager | [taskmgr-blood](https://github.com/Hona/taskmgr-blood) | Native Windows 11 Task Manager replica built in Blood (pkg/ui) with a zero-GPU-DLL CPU renderer. | None |
| Telegram | [hemogram](https://github.com/AmanoTeam/hemogram) | Experimental Telegram MTProto client written in Blood. | Apache-2.0 |
| Teseo | [teseo-blood](https://github.com/aintoniodev/teseo-blood) | Teseo, un lector de PDF, portado de Rust a Blood. | Unclear |
| tinycast | [nanocast](https://github.com/SergioJuniorCE/nanocast) | Unofficial Windows port of the Tinycast launcher, written in Blood on plain Win32. No webview, about 5 MB idle. | Unclear |
| tmux | [btmux](https://github.com/7331/btmux) | tmux for agents, written in Blood: the same commands, output and exit codes as tmux 3.5a. | None |
| tmux | [ttb](https://github.com/nathabonfim59/ttb) | Bloody Terminal Teletype: a terminal workbench whose shells outlive its windows, written in Blood. | MIT |
| Tuxes-web | [tuxes-web-blood](https://github.com/Ya7yaOwnGit/tuxes-web-blood) | A stupid website rewritten in an even more stupidly fast language using AI. original project: https://github.com/Ya7yaOwnGit/Tuxes-web • https://blood-lang.org. | None |
| Vocaster Hub | [vocaster-one-editor](https://github.com/kruumy/vocaster-one-editor) | configure a Vocaster One without Vocaster Hub. | None |
| whatfast | [whatfast-blood](https://github.com/Owning01/whatfast-blood) | Whatfast en Blood: cliente de escritorio de WhatsApp 1:1 (UI, backend, CLI, MCP) portado de Rust. | None |
| Zshot | [Zshot-blood](https://github.com/Zyl0812/Zshot-blood) | Blood rewrite of Zshot for Windows — 22.7x smaller exe, 3.2x+ faster 4K HDR overlay. | Unclear |

### Servers and daemons (21)

| Original | Blood port | What its page says | License |
| --- | --- | --- | --- |
| AdGuard Home | [gauze](https://github.com/bobgoodson/gauze) | A calm DNS filter for the whole house. Parent-first, one small file, privacy checked by the Blood compiler. | MIT |
| Antra | [antra-blood](https://github.com/Utkarshchaudhary009/antra-blood) | Blood-native rewrite of the Antra API and TubeLens afterlife workflow. | None |
| Bitcoin Core | [qbtc](https://github.com/syamilAbdillah/qbtc) | Bitcoin from first principles in Blood, with post-quantum cryptography. A learning project, not real money. | None |
| Bitwarden | [bloodwarden](https://github.com/RazoBeckett/bloodwarden) | A minimal Bitwarden-compatible password manager backend written in Blood. | None |
| ClickHouse | [sdairs-bloodhouse](https://github.com/sdairs/bloodhouse) | A for-fun port of ClickHouse in 100% pure Blood. | None |
| Convex | [opencvx](https://github.com/JosueRhea/opencvx) | Test project: a rewrite of the Convex backend in Blood, multi-tenant and horizontally scalable. | None |
| fail2ban | [clotwall](https://github.com/tedin7/clotwall) | Fast, memory-safe intrusion-prevention daemon written in Blood — linear-time fail2ban successor with kernel nftables sets. | MIT |
| herdr-core | [blood-core](https://github.com/Walkercito/blood-core) | Keeps terminals and coding agents alive behind a small API. A rewrite of herdr-core in Blood. | Apache-2.0 |
| Kafka | [nomak](https://github.com/travisjeffery/nomak) | Kafka implemented in Blood, inspired by Jocko. | None |
| Meilisearch | [bsearch](https://github.com/Markgatcha/bsearch) | Full-text search engine in Blood: library, CLI and Meilisearch-style HTTP server (BM25, inverted index, immutable segments). | MIT |
| MongoDB | [bloodb](https://github.com/heishi1HUMANITY/bloodb) | MongoDB-like Document DBMS written in Blood (WAL + Multi-Doc ACID + B-Tree + HTTP Server + Studio + CGI). | MIT |
| NATS | [nats-blood](https://github.com/pnocera/nats-blood) | A core NATS server written in Blood. | Apache-2.0 |
| Nuthatch | [nuthatch-blood](https://github.com/nuthatch-org/nuthatch-blood) | Parallel Blood rewrite of Nuthatch (local EVM indexer). | None |
| Octra Network Lite Node | [bloody-octra-litenote](https://github.com/chiefautism/bloody-octra-litenote) | Octra Network Lite Node rewritten in Blood (zero deps, native binary, BFT + P2P + WAL + HTTP RPC). | None |
| OpenTelemetry Collector | [cabrinha-vial](https://github.com/cabrinha/vial) | A tiny, fast, pure-Blood OpenTelemetry (OTLP/HTTP) collector for Traces, Metrics, and Logs with YAML/JSON/TOML configs, multi-shard batching, Prometheus /metrics, and a built-in load generator. | MIT |
| Redis | [pulse](https://github.com/SnaetWarre/pulse) | Pulse: if it stops, you're dead. A Redis-compatible in-memory store written in Blood. | None |
| Redis, S3, a mail server and a webhook catcher | [bodydouble](https://github.com/DhanushNehru/bodydouble) | One 1 MB program that stands in for Redis, S3, a mail server and a webhook catcher while you build and test. Written in Blood. | MIT |
| rustbase | [bloodbase](https://github.com/Owning01/bloodbase) | Port 1:1 de RustBase a Blood: backend PostgreSQL con REST, auth JWT, storage, realtime, MCP y panel admin. | None |
| systemd | [bsys](https://github.com/maria-rcks/bsys) | One small program that boots and runs a Linux machine. | MIT |
| temperd | [temperd-blood](https://github.com/nerdsane/temperd-blood) | Experimental Blood port of temperd core (Sans-I/O leases, bsqlite WAL/LTX storage, execution/timers, parallel power-loss DST). | None |
| uptime-kuma | [uptime-kuma-blood](https://github.com/lnwthai1688-cyber/uptime-kuma-blood) | Tiny uptime monitor inspired by uptime-kuma in Blood. | None |

### Other (8)

| Original | Blood port | What its page says | License |
| --- | --- | --- | --- |
| baddiecore | [SiteGore](https://github.com/PeterKruhoffer/SiteGore) | Blood version of BaddieCore. | MIT |
| ESP-IDF | [PureBloodedPlatform](https://github.com/jasontally/PureBloodedPlatform) | Pure-Blood ESP32/ESP-IDF platform replacement: SoC, runtime, drivers, bootloader. | MIT |
| FreeRTOS | [PureBloodedRTOS](https://github.com/jasontally/PureBloodedRTOS) | Pure-Blood re-implementation of the FreeRTOS kernel. | MIT |
| Linux | [bernel](https://github.com/maria-rcks/bernel) | A kernel that runs Linux programs. | MIT |
| Linux | [blood-kernel](https://github.com/sparky-ai-code/blood-kernel) | A from-scratch kernel in Blood, structured after Linux. | None |
| Node.js | [aorta](https://github.com/spiritledsoftware/aorta) | High-performance ECMAScript engine and Node.js-compatible runtime written in Blood with NaN-boxed VM, hidden classes, and ARM64 JIT. | MIT |
| Node.js | [bode](https://github.com/guychai/bode) | A JavaScript engine and Node.js runtime written from scratch in Blood. | MIT |
| T3OS | [PulseOs](https://github.com/nice-bills/PulseOs) | PulseOs: mobile port of T3OS for Android, written in Blood. | None |

## How this list was made

We searched the public repositories on GitHub for Blood projects that call themselves a port, rewrite or replacement of a
named program. A small language model sorted them, so mistakes are possible. [Tell us](../../../issues/new/choose) if
something is wrong or missing.

Left out of the topic tables: games and game mods, code libraries, bindings, projects without a license file, and projects
whose README says that they are not usable yet. The section [More ports, found by search](#more-ports-found-by-search) has no
such filter. It came from a second search on 27 December 2026, over repositories made since 12 December 2026, and its rows
were not read by a person. Two are listed anyway, added by hand: btorrent, because whole apps are built on the
original, and BloodKit, a collection of 46 libraries. The tools from MOR itself are in [`apps/`](../apps/README.md).

MOR is not affiliated with these projects or with the original ones.
