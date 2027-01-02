# Systems and hardware (103)

[All topics](../README.md) · [Benchmarks](../benchmarks.md) · [Download a project](../README.md#download-a-project)

OS kernels, emulators, embedded firmware, and Apple silicon monitors.

Folders below are relative to `projects/systems-and-hardware/`. Third-party projects are untested. Stars reflect the discovery date.

[New projects (30)](#new-projects-30) · [Built here (2)](#built-here-2) · [Windows apps (1)](#windows-apps-1) · [Command line — system, shell and devices (4)](#command-line--system-shell-and-devices-4) · [Package managers and builds (1)](#package-managers-and-builds-1) · [System monitors (10)](#system-monitors-10) · [Cleaning disks and caches (10)](#cleaning-disks-and-caches-10) · [Operating systems and kernels (3)](#operating-systems-and-kernels-3) · [Embedded and microcontrollers (2)](#embedded-and-microcontrollers-2) · [Linux desktop and Wayland (5)](#linux-desktop-and-wayland-5) · [Windows helpers (4)](#windows-helpers-4) · [Containers, virtual machines and sandboxes (7)](#containers-virtual-machines-and-sandboxes-7) · [Devices and drivers (2)](#devices-and-drivers-2) · [Processes, remote jobs and services (9)](#processes-remote-jobs-and-services-9) · [Security and debugging (6)](#security-and-debugging-6) · [Builds and working trees (7)](#builds-and-working-trees-7)

## New projects (30)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [mrichman/bloodline](https://github.com/mrichman/bloodline) | `bloodline` | Cross-platform desktop system monitor showing CPU GPU memory network storage and process data | app | 4 | MIT |
| [saboorsarem/bloodos](https://github.com/saboorsarem/bloodos) | `saboorsarem-bloodos` | Phased pure-Blood operating system with userspace CLI and bootable x86-64 kernel. | other | 8 | MIT |
| [ticktrace-sdk/ticktrace-blood](https://github.com/ticktrace-sdk/ticktrace-blood) | `ticktrace-blood` | SDK for writing microcontroller firmware in Blood on TickTrace Raspberry Pi Pico 2 | library | 2 | MIT |
| [saie12/blood-embedded](https://github.com/saie12/blood-embedded) | `blood-embedded` | Embedded toolkit, HAL, and simulator for STM32 microcontrollers in Blood | library | 3 | MIT |
| [shelter41/bloodboxer](https://github.com/shelter41/bloodboxer) | `bloodboxer` | Standalone microVM monitor for x86-64 Linux that boots guests directly on KVM. | app | 42 | Apache-2.0 |
| [blood-finance/blood-evm](https://github.com/blood-finance/blood-evm) | `blood-evm` | Pure Blood Ethereum Virtual Machine with 10 precompiles and WASM engine | library | 2 | Apache-2.0 |
| [noeljackson/blood-hypervisor](https://github.com/noeljackson/blood-hypervisor) | link only (SHA-256) | KVM microVM hypervisor rewritten in Blood for direct Linux kernel boot | server | 2 | MIT |
| [nskier/blood-esp](https://github.com/nskier/blood-esp) | `blood-esp` | Bare-metal ESP32-C6 toolchain, PAC, HAL, and TCP/IP stack for Blood. | library | 12 | MIT |
| [audiojones-dev/clot](https://github.com/audiojones-dev/clot) | `clot` | Fail-closed Docker/Kiri container-create policy gate in Blood (pure core, Stdio-only MCP server, HTTP/1.1 sidecar) | other | 0 | MIT |
| [0xlulzsec/bloodos](https://github.com/0xlulzsec/bloodos) | `0xlulzsec-bloodos` | Operating system kernel written in Blood Lang with GUI and networking. | other | 0 | GPL-3.0 |
| [blood-libs/squashfs](https://github.com/blood-libs/squashfs) | `squashfs` | Pure-Blood SquashFS v4.0 filesystem image codec library | library | 0 | MIT |
| [blood-libs/ntfs-image](https://github.com/blood-libs/ntfs-image) | `ntfs-image` | Zero-allocation NTFS filesystem image codec and writer library | library | 0 | Apache-2.0 |
| [blood-libs/iso9660](https://github.com/blood-libs/iso9660) | `iso9660` | Zero-allocation ISO 9660, Joliet, and Rock Ridge filesystem image codec | library | 0 | MIT |
| [blood-libs/ext4-image](https://github.com/blood-libs/ext4-image) | `ext4-image` | Zero-allocation Linux ext4 filesystem image codec for reading and building images | library | 0 | MIT |
| [blood-libs/fatfs-image](https://github.com/blood-libs/fatfs-image) | `fatfs-image` | Zero-allocation FAT12/FAT16/FAT32 filesystem image codec with VFAT LFN support. | library | 0 | MIT |
| [blood-libs/cfb-ole2](https://github.com/blood-libs/cfb-ole2) | `cfb-ole2` | Zero-allocation MS-CFB/OLE2 binary filesystem codec library in Blood | library | 0 | MIT |
| [0xbbuddha/bloodcryptfs](https://github.com/0xbbuddha/bloodcryptfs) | `bloodcryptfs` | Encrypted filesystem compatible with gocryptfs, written in Blood | app | 1 | MIT |
| [blood-libs/ihex-srec](https://github.com/blood-libs/ihex-srec) | `ihex-srec` | Zero-alloc Intel HEX, Motorola S-Record, and UF2 firmware codec library. | library | 0 | MIT |
| [bernardxu123/openwrt-bcore](https://github.com/bernardxu123/openwrt-bcore) | `openwrt-bcore` | Pure Blood proxy kernel compatible with OpenWrt-nikki and Clash/Mihomo | server | 2 | MIT |
| [jrh89/hemos](https://github.com/jrh89/hemos) | `hemos` | Pure Blood capability microkernel OS with JSON VFS and tiling desktop | other | 0 | MIT |
| [grammercy/bloodkernel](https://github.com/grammercy/bloodkernel) | `bloodkernel` | Blood translation of the Linux kernel and its modules. | other | 0 | see repository |
| [deissson/sanguinalis](https://github.com/deissson/sanguinalis) | `sanguinalis` | A freestanding x86-64 kernel running static FreeBSD programs under QEMU. | other | 0 | BSD-2-Clause |
| [ataraxy-labs/bloodykernel](https://github.com/ataraxy-labs/bloodykernel) | `bloodykernel` | A Linux-compatible kernel for AI agents written from scratch in Blood | other | 3 | MIT |
| [ashutoshpw/blood-vm](https://github.com/ashutoshpw/blood-vm) | `blood-vm` | Linux microVM monitor alternative to Firecracker written in Blood | server | 0 | MIT |
| [crbanman/bloodpod](https://github.com/crbanman/bloodpod) | `bloodpod` | Bare-metal operating system for second-generation iPod touch | other | 0 | MIT |
| [Deepam02/bloodvm](https://github.com/Deepam02/bloodvm) | `bloodvm` | A virtual machine monitor for microVMs compatible with Firecracker | server | 3 | MIT |
| [Bloodstride-Labs/windowjoin](https://github.com/Bloodstride-Labs/windowjoin) | `windowjoin` | Grouped as-of time-series index library with Blood kernel | library | 2 | MIT |
| [adityuhkapoor/ffmpeg-blood](https://github.com/adityuhkapoor/ffmpeg-blood) | `ffmpeg-blood` | Drop-in ffmpeg/ffprobe acceleration layer using native Blood fast-paths and hardware encoders | cli | 0 | MIT |
| [atlury/rboxb-services](https://github.com/atlury/rboxb-services) | `rboxb-services` | Optional Blood OS services and workers for rboxb desktop | server | 0 | MIT |
| [UnderLotus/bloodkey-rp2350](https://github.com/UnderLotus/bloodkey-rp2350) | `bloodkey-rp2350` | Experimental FIDO2/CTAP2 USB security key firmware for RP2350 RISC-V | app | 0 | MIT |

## Built here (2)

| Project | Folder | What it does | Original | Status and limits |
| --- | --- | --- | --- | --- |
| [usbfluxd-blood](https://github.com/Angroys/usbfluxd-blood) | `usbfluxd-blood` | Shares iOS devices that are connected to other computers through one local socket, like usbfluxd | usbfluxd | [Details](../benchmarks.md#usbfluxd-blood) |
| [fanbar-blood](https://github.com/Angroys/fanbar-blood) | `fanbar-blood` | Temperatures and fan speed in the menu bar: the core of FanBar | FanBar | [Details](../benchmarks.md#fanbar-blood) |

## Windows apps (1)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [shivamnarkar47/hemopod](https://github.com/shivamnarkar47/hemopod) | `hemopod` | Shows, starts and stops Docker containers | MIT | no, Windows only |

## Command line — system, shell and devices (4)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [sauryagur/bloodtop](https://github.com/sauryagur/bloodtop) | `bloodtop` | System monitor for Linux | MIT | see its releases |
| [lusor-ai/blood-phone](https://github.com/lusor-ai/blood-phone) | `blood-phone` | Controls Android phones and iPhones from the terminal or over MCP | MIT | yes |
| [TibixDev/blooddisk](https://github.com/TibixDev/blooddisk) | `blooddisk` | Disk usage viewer with a treemap, for Linux | none stated | no, Linux only |
| [mortezaom/bloodfetch](https://github.com/mortezaom/bloodfetch) | `bloodfetch` | Shows system information on Windows, Linux and Mac | MIT | yes |

## Package managers and builds (1)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/bpack](https://github.com/anomalyco/bpack) | `bpack` | Builds Linux container images from Dockerfiles without Docker | MIT | no, build it yourself |

## System monitors (10)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [metalpoch/moniblood](https://github.com/metalpoch/moniblood) | `moniblood` | Terminal resource monitor for Linux showing CPU memory GPU network disk processes | app | 2 | MIT |
| [burakbuilds/qtop](https://github.com/burakbuilds/qtop) | `qtop` | Terminal system monitor for macOS to see and quit apps | cli | 1 | MIT |
| [DanielMellen-University/Barometer](https://github.com/DanielMellen-University/Barometer) | `Barometer` | Linux network timing tool measuring latency loss DNS and Wi Fi health | cli | 1 | MIT |
| [adelvillar1/curfew](https://github.com/adelvillar1/curfew) | `curfew` | Native macOS system observatory and safe cleaner for coding-agent residue | app | 0 | see repository |
| [fedeya/blood-pressure](https://github.com/fedeya/blood-pressure) | `blood-pressure` | Terminal heart monitor that tracks Mac or process CPU load and memory | app | 0 | MIT |
| [Jensderond/vitals](https://github.com/Jensderond/vitals) | `Jensderond-vitals` | System monitor showing CPU memory usage with graphs for Linux and macOS | app | 0 | MIT |
| [luongnv89/mdoctor-blood](https://github.com/luongnv89/mdoctor-blood) | `mdoctor-blood` | mdoctor rewrite: macOS and Linux health checks and cache cleanup | cli | 0 | MIT |
| [phall1/btop](https://github.com/phall1/btop) | `btop` | Resource monitor for Linux and macOS showing CPU memory disks network and processes | cli | 0 | Apache-2.0 |
| [RohithReddy-45/vitals](https://github.com/RohithReddy-45/vitals) | `RohithReddy-45-vitals` | Terminal system monitor and disk space explorer | cli | 0 | MIT |
| [welshofer/hemotop](https://github.com/welshofer/hemotop) | `hemotop` | Read-only terminal system monitor port of btop++ showing CPU memory and process tree | app | 0 | Apache-2.0 |

## Cleaning disks and caches (10)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [diegopluna/bloodlet](https://github.com/diegopluna/bloodlet) | `diegopluna-bloodlet` | Finds and deletes unneeded project disk space on macOS and Linux | app | 1 | MIT |
| [Vassity/BloodWhite](https://github.com/Vassity/BloodWhite) | `BloodWhite` | PC cleaner memory manager and cross-OS app updater | app | 1 | MIT |
| [Wibias/bloodroot](https://github.com/Wibias/bloodroot) | `Wibias-bloodroot` | Windows disk-space explorer with live map and cleanup findings | app | 1 | MIT |
| [dest92/ezcleaner](https://github.com/dest92/ezcleaner) | `ezcleaner` | Minimal cleaner and optimizer for Windows written natively in Blood | app | 0 | MIT |
| [iarmankhan/sweep](https://github.com/iarmankhan/sweep) | `sweep` | CLI finding build artifacts and moving caches aside on macOS and Linux | cli | 0 | GPL-3.0 |
| [mineiro/leech](https://github.com/mineiro/leech) | `mineiro-leech` | Finds rebuildable build folders and caches shows size and age prints delete commands | cli | 0 | MIT |
| [Mr-sanabi/fileharbor-blood](https://github.com/Mr-sanabi/fileharbor-blood) | `fileharbor-blood` | NTFS MFT disk scanner port of FileHarbor showing folder tree and space usage | app | 0 | MIT |
| [Nay78/BDirStat](https://github.com/Nay78/BDirStat) | `BDirStat` | Read-only Linux disk usage explorer with animated treemaps inspired by QDirStat | app | 0 | MIT |
| [sreejithraman/coroner](https://github.com/sreejithraman/coroner) | `coroner` | Reports macOS disk space freed by deleting folders and dependencies | cli | 0 | MIT |
| [winterrx/sweepwt](https://github.com/winterrx/sweepwt) | `sweepwt` | read-only scanner for reclaimable build folders and git worktrees | cli | 0 | MIT |

## Operating systems and kernels (3)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [maria-rcks/bernel](https://github.com/maria-rcks/bernel) | `bernel` | Kernel that runs Linux programs in a virtual machine | other | 4 | MIT |
| [Ajinkgupta/bloodos](https://github.com/Ajinkgupta/bloodos) | `bloodos` | Independent x86_64 operating system for autonomous agents with a kernel and desktop | other | 0 | MIT |
| [maria-rcks/blibc](https://github.com/maria-rcks/blibc) | `blibc` | C library replacement for glibc written in Blood used by Linux programs | library | 0 | MIT |

## Embedded and microcontrollers (2)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [jasontally/PureBloodedESP32S3](https://github.com/jasontally/PureBloodedESP32S3) | `PureBloodedESP32S3` | ESP32-S3 hardware integration layers for MMIO, CPU, interrupts, flash and boot | library | 0 | MIT |
| [jasontally/PureBloodedRTOS](https://github.com/jasontally/PureBloodedRTOS) | `PureBloodedRTOS` | Re-implements FreeRTOS kernel behavior for ESP32-S3 in Blood | other | 0 | MIT |

## Linux desktop and Wayland (5)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [ribelo/argos](https://github.com/ribelo/argos) | `argos` | Headless virtual Wayland window manager and MCP server for AI agents | server | 3 | MIT |
| [ribelo/bwl](https://github.com/ribelo/bwl) | `bwl` | Pure-Blood Wayland wire protocol codegen and client library | library | 2 | MIT |
| [adonm/blood-wayland-shm](https://github.com/adonm/blood-wayland-shm) | `blood-wayland-shm` | Header-free Wayland SHM CSD window host SIMD BGRA8 compositor Blood ui | library | 0 | Apache-2.0 |
| [codebam/artery](https://github.com/codebam/artery) | `codebam-artery` | Zero-Rust Linux Wayland compositor with web-engine desktop shell written in Blood | server | 0 | MIT |
| [rvben/dbus.blood](https://github.com/rvben/dbus.blood) | `dbus.blood` | Client-side D-Bus library for calls signals properties and exported objects | library | 0 | MIT |

## Windows helpers (4)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [0ver1aw/watchman.shutdown-when-agents-idle](https://github.com/0ver1aw/watchman.shutdown-when-agents-idle) | `watchman.shutdown-when-agents-idle` | Monitors idle agents in WSL and schedules Windows shutdown when idle | app | 0 | MIT |
| [msalexms/blood-childproc](https://github.com/msalexms/blood-childproc) | `blood-childproc` | Non-blocking child process pipes for Windows and Linux without threads | library | 0 | MIT |
| [msalexms/blood-credentials](https://github.com/msalexms/blood-credentials) | `blood-credentials` | Save read and delete secrets in Windows Credential Manager and Linux Secret Service | library | 0 | MIT |
| [msalexms/blood-elevate](https://github.com/msalexms/blood-elevate) | `blood-elevate` | Starts elevated second process with private channel for Windows administrator rights | library | 0 | MIT |

## Containers, virtual machines and sandboxes (7)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [cabrinha/vessel](https://github.com/cabrinha/vessel) | `cabrinha-vessel` | Kubernetes API client for Blood applications | library | 2 | MIT |
| [AnonJon/hemodock](https://github.com/AnonJon/hemodock) | `hemodock` | Docker for Mac container engine written in Blood | app | 0 | MIT |
| [jamesward/blood-in-blood](https://github.com/jamesward/blood-in-blood) | `blood-in-blood` | Runs untrusted Blood source without container or virtual machine | devtool | 0 | Apache-2.0 |
| [javadroid/blood-emu](https://github.com/javadroid/blood-emu) | `blood-emu` | WHPX hypervisor VMM and Android emulator for Windows 11 | other | 0 | MIT |
| [KAIA-SYSTEMS/clot](https://github.com/KAIA-SYSTEMS/clot) | `KAIA-SYSTEMS-clot` | Docker commands without a daemon or root in Blood | cli | 0 | MIT |
| [mattmartinez/Vial](https://github.com/mattmartinez/Vial) | `mattmartinez-Vial` | Local Linux virtual machines for Docker on macOS and Linux written in Blood | app | 0 | MIT |
| [shanmukha-sai-chinnam/bloody-nix](https://github.com/shanmukha-sai-chinnam/bloody-nix) | `bloody-nix` | Memory-safe port of Nix package manager and OS in Blood | other | 0 | LGPL-2.1 |

## Devices and drivers (2)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [burakbuilds/blood-touch-id](https://github.com/burakbuilds/blood-touch-id) | `blood-touch-id` | Touch ID integration for macOS programs through Objective C FFI | library | 3 | MIT |
| [waynenilsen/linux-auto](https://github.com/waynenilsen/linux-auto) | `linux-auto` | Android Auto phone side reimplementation for Linux | app | 0 | MIT |

## Processes, remote jobs and services (9)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [ale0aranda/vein](https://github.com/ale0aranda/vein) | `ale0aranda-vein` | Process execution library for Blood with output capture and exit status | library | 3 | MIT |
| [maria-rcks/bleet](https://github.com/maria-rcks/bleet) | `bleet` | Run jobs on remote machines and view them on one page | server | 2 | MIT |
| [hu553in/garrote](https://github.com/hu553in/garrote) | `garrote` | Kills processes and frees ports with signal escalation | cli | 1 | MIT |
| [ebastos/blood-procnet](https://github.com/ebastos/blood-procnet) | `blood-procnet` | Process and TCP socket introspection library for Blood on macOS and Linux | library | 0 | MIT |
| [iarmankhan/portwho](https://github.com/iarmankhan/portwho) | `portwho` | Finds local process and project owning a listening TCP port | cli | 0 | MIT |
| [msalexms/blood-backup](https://github.com/msalexms/blood-backup) | `blood-backup` | Daily config file backups with single-file restore ported from ams-term | library | 0 | MIT |
| [msalexms/blood-console](https://github.com/msalexms/blood-console) | `blood-console` | Raw mode terminal size and key input with timeout for Blood programs | library | 0 | MIT |
| [msalexms/blood-filesearch](https://github.com/msalexms/blood-filesearch) | `blood-filesearch` | Searches and filters text in large files in 4 MB pieces without loading all | library | 0 | MIT |
| [vilmerfrost/bssh](https://github.com/vilmerfrost/bssh) | `bssh` | remote execution delta sync persistent PTY terminal port forwarder | cli | 0 | MIT |

## Security and debugging (6)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [vilmerfrost/bsynth](https://github.com/vilmerfrost/bsynth) | `bsynth` | Finds crash race SQLite durability and timing bugs via deterministic chaos | devtool | 1 | MIT |
| [agluszak/bloodelf](https://github.com/agluszak/bloodelf) | `bloodelf` | Inspects and edits ELF32 and ELF64 objects and loader strings | library | 0 | MIT |
| [DomGrieco/clot](https://github.com/DomGrieco/clot) | `DomGrieco-clot` | Leak guard for git push that stops private data reaching public repositories | devtool | 0 | MIT |
| [Noisemaker111/runtime-hook](https://github.com/Noisemaker111/runtime-hook) | `runtime-hook` | Hook functions and watch live values in a running native x86-64 program | devtool | 0 | MIT |
| [PinkGremlin/REX](https://github.com/PinkGremlin/REX) | `REX` | Headless ELF reverse-engineering engine for AI agents written in Blood with C helpers | engine | 0 | Apache-2.0 |
| [tedin7/clotwall](https://github.com/tedin7/clotwall) | `clotwall` | fail2ban successor intrusion-prevention daemon using kernel nftables sets | server | 0 | MIT |

## Builds and working trees (7)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [andreicstoica/kit](https://github.com/andreicstoica/kit) | `kit` | Run several Git worktrees at once with isolated ports services and | devtool | 2 | see repository |
| [vilmerfrost/btest](https://github.com/vilmerfrost/btest) | `btest` | Runs Python and Blood test suites without spawning subprocesses | devtool | 1 | MIT |
| [207studio-oss/vein](https://github.com/207studio-oss/vein) | `207studio-oss-vein` | Content-addressed build cache and remote CAS accelerator for Blood worktrees | devtool | 0 | MIT |
| [grisetio/iced-t3](https://github.com/grisetio/iced-t3) | `iced-t3` | Declarative Nix adapter for T3 Code shipped as Blood binary | devtool | 0 | MIT |
| [henriquemeireles7/bloodgate](https://github.com/henriquemeireles7/bloodgate) | `henriquemeireles7-bloodgate` | Local CI gate anti-cheat linter and serialized merge queue for AI repos | devtool | 0 | MIT |
| [maximilianpw/shakedown](https://github.com/maximilianpw/shakedown) | `shakedown` | Verifies builds work on throwaway stages and remembers progress | devtool | 0 | MIT |
| [sanguine-blood/blood-checkpoint](https://github.com/sanguine-blood/blood-checkpoint) | `blood-checkpoint` | Snapshots and restores a working tree without touching .git | cli | 0 | MIT |
