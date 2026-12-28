# AI and agents (82)

[All topics](../../README.md) · [Mac on Blood](../../../README.md) · [Download a project](../../README.md#download-a-project)

MCP servers, coding-agent helpers, tokenizers, and local LLM tooling.

These are untested third-party projects. Stars reflect the discovery date. Check the licence and source before use.

[New projects (20)](#new-projects-20) · [Coding agents and harnesses (9)](#coding-agents-and-harnesses-9) · [Agent frameworks and SDKs (6)](#agent-frameworks-and-sdks-6) · [MCP servers and agent tools (7)](#mcp-servers-and-agent-tools-7) · [Model inference and training (18)](#model-inference-and-training-18) · [Memory, context and search (10)](#memory-context-and-search-10) · [Usage and cost (3)](#usage-and-cost-3) · [Model APIs and clients (4)](#model-apis-and-clients-4) · [More AI projects (5)](#more-ai-projects-5)

## New projects (20)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [ahmed-dev25/bloodmcp](https://github.com/ahmed-dev25/bloodmcp) | `bloodmcp` | Native binary bundling six MCP reference servers with pinning, supervision, and config migration | cli | 6 | MIT |
| [arsyadal/blood-impact](https://github.com/arsyadal/blood-impact) | `blood-impact` | Local MCP server for Blood that analyzes callers and tests before function changes | cli | 1 | MIT |
| [Neky777/ichor](https://github.com/Neky777/ichor) | `ichor` | Terminal engine for people and AI agents with headless sessions and C API | library | 1 | Apache-2.0 |
| [1uv0cean/redreel](https://github.com/1uv0cean/redreel) | `redreel` | Native macOS app to scrub and review AI coding agent sessions in Blood | app | 0 | MIT |
| [anomalyco/blood-discord-bot](https://github.com/anomalyco/blood-discord-bot) | `blood-discord-bot` | Zero-dependency Discord REST API v10 MCP server | server | 0 | MIT |
| [anshuishere/veinwave](https://github.com/anshuishere/veinwave) | `veinwave` | Agent-first deterministic music engine, CLI, and MCP server written in Blood | other | 0 | MIT |
| [arm00pv/pulsenet](https://github.com/arm00pv/pulsenet) | `pulsenet` | Blood-native 1.58-bit AI embedding server, trainer, and edge inference tool | app | 0 | see repository |
| [Belweave/duniya](https://github.com/Belweave/duniya) | `duniya` | A third-person story game engine and agent-drivable tool written in Blood | app | 0 | MIT |
| [bernajaber/BloodyWerk](https://github.com/bernajaber/BloodyWerk) | `BloodyWerk` | Native Blood port of n8n Werk agent workspace, CLI, and self-hosted server | app | 0 | Apache-2.0 |
| [blood-grimoire/bloodlock](https://github.com/blood-grimoire/bloodlock) | `bloodlock` | Judge-held mandate-gated one-shot key custody for Blood agents | cli | 0 | MIT |
| [bozp-pzob/bloodstream](https://github.com/bozp-pzob/bloodstream) | `bloodstream` | Real-time CPU video streaming, H.264 codec, and AI inference engine | cli | 0 | MIT |
| [californiaAlmonds/vein-code](https://github.com/californiaAlmonds/vein-code) | `vein-code` | Lightweight agentic IDE written in Blood, native, no Electron | app | 0 | MIT |
| [codeatspeed/bloodlet](https://github.com/codeatspeed/bloodlet) | `bloodlet` | Monitor AI coding agents' token usage, costs, and detect loops in real time | cli | 0 | MIT |
| [Facug03/hemorook](https://github.com/Facug03/hemorook) | `hemorook` | chess engine written from scratch in Blood with a neural network | cli | 0 | MIT |
| [JeffreyVdb/blood-source](https://github.com/JeffreyVdb/blood-source) | link only (SHA-256) | Self-hosted Git forge where coding agents have their own accounts | server | 0 | MIT |
| [Karavil/bloodspill](https://github.com/Karavil/bloodspill) | `bloodspill` | Shell secret and PII redactor for AI coding agents | cli | 0 | MIT |
| [NoxLoveYa/bloodbank](https://github.com/NoxLoveYa/bloodbank) | `bloodbank` | CLI and GUI to build Roblox maps with agents | app | 0 | MIT |
| [PatrickBamber/ballastd-blood](https://github.com/PatrickBamber/ballastd-blood) | `ballastd-blood` | Single-binary resource and lease daemon for AI coding agents | server | 0 | Apache-2.0 |
| [SuarezPM/bloodopolis](https://github.com/SuarezPM/bloodopolis) | `bloodopolis` | Browser-based city simulation game with AI-written mayors | app | 0 | GPL-3.0 |
| [Tygaclaw/blood-strata](https://github.com/Tygaclaw/blood-strata) | `blood-strata` | Port of Strata AI model weight placement tool to Blood language | cli | 0 | MIT |

## Coding agents and harnesses (9)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [ericjuta/omb](https://github.com/ericjuta/omb) | `omb` | Terminal coding agent rewritten in Blood, rewrite of oh-my-pi | devtool | 7 | MIT |
| [darshanlarekal/freeblood](https://github.com/darshanlarekal/freeblood) | `freeblood` | Agent harness rewrite of FreeHand with TUI, streaming, plugins and MCP | app | 1 | MIT |
| [agonn78/a1code-blood](https://github.com/agonn78/a1code-blood) | `a1code-blood` | Code agent harness in Blood with streaming loop, file/shell tools, session log | devtool | 0 | Apache-2.0 |
| [arnavprabhu/mini](https://github.com/arnavprabhu/mini) | `mini` | Terminal coding agent that runs shell commands and edits files via OpenAI-compatible API | cli | 0 | MIT |
| [azs06/blade](https://github.com/azs06/blade) | `blade` | Mac app or web page for coding agents that edit files and run commands | app | 0 | MIT |
| [ff0rg3t/vein](https://github.com/ff0rg3t/vein) | `ff0rg3t-vein` | Coding-agent harness with terminal UI scriptable CLI and ACP server written in Blood | devtool | 0 | MIT |
| [krilantis/blood-harness](https://github.com/krilantis/blood-harness) | `blood-harness` | Coding agent harness with Rattle skill and tool platform written in Blood | devtool | 0 | MIT |
| [LaraGuardiola/kinoko](https://github.com/LaraGuardiola/kinoko) | `kinoko` | A small fast hackable coding-agent harness in Blood with zero runtime dependencies | devtool | 0 | MIT |
| [uhvesta/bloodcode](https://github.com/uhvesta/bloodcode) | `bloodcode` | CheapHand coding agent rewritten in Blood | app | 0 | MIT |

## Agent frameworks and SDKs (6)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [cargopete/blood-bot](https://github.com/cargopete/blood-bot) | `blood-bot` | Local AI agent daemon and multi-LLM router | server | 2 | MIT |
| [Giton22/genai-blood](https://github.com/Giton22/genai-blood) | `genai-blood` | Blood library for language models with agents and chat UIs | library | 0 | see repository |
| [jimmystridh/claude-agents-sdk-blood](https://github.com/jimmystridh/claude-agents-sdk-blood) | `claude-agents-sdk-blood` | Unofficial Blood SDK for Claude Code agents, ported from Python SDK | library | 0 | MIT |
| [jimmystridh/codex-sdk-blood](https://github.com/jimmystridh/codex-sdk-blood) | `codex-sdk-blood` | Blood SDK for OpenAI Codex app server, ported from Python SDK | library | 0 | Apache-2.0 |
| [Meetmendapara09/NeuroRuntime](https://github.com/Meetmendapara09/NeuroRuntime) | `NeuroRuntime` | Systems runtime for brain-inspired AI with tensor graph and BLAS modules | library | 0 | MIT |
| [scaryrawr/blood-mcp-sdk](https://github.com/scaryrawr/blood-mcp-sdk) | `blood-mcp-sdk` | Blood SDK for the Model Context Protocol with events skills and tasks | library | 0 | MIT |

## MCP servers and agent tools (7)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [jamesward/ghskills](https://github.com/jamesward/ghskills) | `ghskills` | MCP server serving Agent Skills from GitHub repositories | server | 2 | Apache-2.0 |
| [agilajah/vein](https://github.com/agilajah/vein) | `agilajah-vein` | Safety-first browser engine for AI agents with MCP stdio and SQLite recorder | devtool | 1 | MIT |
| [gigantino/whatsapp-mcp](https://github.com/gigantino/whatsapp-mcp) | `whatsapp-mcp` | WhatsApp server for AI agents via MCP | server | 1 | MIT |
| [chachaa10/skills](https://github.com/chachaa10/skills) | `skills` | Agent skill for Conventional Commits with selective staging and secret scanning | devtool | 0 | MIT |
| [CNife/skill-manager](https://github.com/CNife/skill-manager) | `skill-manager` | Project-scoped declarative skill manager for coding agents distributed as Blood binary | devtool | 0 | MIT |
| [msalexms/blood-agent](https://github.com/msalexms/blood-agent) | `blood-agent` | Local HTTP API letting AI tools control terminals over loopback with bearer token | server | 0 | MIT |
| [Sukhendu2002/redcell](https://github.com/Sukhendu2002/redcell) | `redcell` | Browser automation for AI agents via Chrome DevTools Protocol with MCP server | server | 0 | MIT |

## Model inference and training (18)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [aahmed-se/hemera](https://github.com/aahmed-se/hemera) | `hemera` | Tensor and automatic differentiation engine with Python API and mini GPT | library | 3 | Apache-2.0 |
| [bruce3401/llm.blood](https://github.com/bruce3401/llm.blood) | `llm.blood` | Llama inference engine running llama2.c models as floats or INT8 | engine | 1 | Apache-2.0 |
| [KiyokoDev/vein](https://github.com/KiyokoDev/vein) | `KiyokoDev-vein` | Qwen2 LLM inference engine running GGUF files on CPU | engine | 1 | see repository |
| [vignesh07/transformer](https://github.com/vignesh07/transformer) | `transformer` | Zero unsafe Transformer training engine and online neural lossless compressor written in Blood | engine | 1 | MIT |
| [0xZKnw/blood-attention](https://github.com/0xZKnw/blood-attention) | `blood-attention` | Grouped-query causal attention library for Blood on Metal | library | 0 | MIT |
| [0xZKnw/blood-moe](https://github.com/0xZKnw/blood-moe) | `blood-moe` | Mixture-of-experts routing and dispatch primitives for Blood | library | 0 | MIT |
| [0xZKnw/blood-nn-metal](https://github.com/0xZKnw/blood-nn-metal) | `blood-nn-metal` | Neural network operators for Apple Metal embeddings RMSNorm residuals convolution SwiGLU FP16 output heads | library | 0 | MIT |
| [0xZKnw/blood-quant](https://github.com/0xZKnw/blood-quant) | `blood-quant` | Grouped low-bit quantization symmetric affine packing dequantization packed matrix-vector products for Blood | library | 0 | MIT |
| [0xZKnw/blood-sampling-metal](https://github.com/0xZKnw/blood-sampling-metal) | `blood-sampling-metal` | Deterministic GPU argmax top-k token selection repetition presence penalties for Blood on Metal | library | 0 | MIT |
| [0xZKnw/blood-speculative](https://github.com/0xZKnw/blood-speculative) | `blood-speculative` | Speculative decoding primitives with prompt lookup and acceptance strategies | library | 0 | MIT |
| [adonm/blood-onnx](https://github.com/adonm/blood-onnx) | `blood-onnx` | Pure-Blood ONNX inference engine protobuf decoder tensor executor | engine | 0 | Apache-2.0 |
| [Conifer-Development/blood-inference-engine](https://github.com/Conifer-Development/blood-inference-engine) | `blood-inference-engine` | LLM inference engine running GGUF models on CPU via terminal or HTTP | engine | 0 | MIT |
| [mixlayer/bloody-tokens](https://github.com/mixlayer/bloody-tokens) | `bloody-tokens` | Chat client and OpenAI API server for Qwen models with CPU and Vulkan inference | server | 0 | see repository |
| [s-smits/qwen4-blood-ring](https://github.com/s-smits/qwen4-blood-ring) | `qwen4-blood-ring` | Distributed pipeline-parallel inference server for Qwen4-35B-A3B in Blood | server | 0 | MIT |
| [socialitehermit/blood-infer](https://github.com/socialitehermit/blood-infer) | `blood-infer` | Local LLM inference engine for GGUF models | engine | 0 | MIT |
| [sopenlaz0/kiri-asr-blood](https://github.com/sopenlaz0/kiri-asr-blood) | `kiri-asr-blood` | Native offline Khmer and English speech recognition engine | engine | 0 | Apache-2.0 |
| [TheOnlyArtz/bloosalt](https://github.com/TheOnlyArtz/bloosalt) | `bloosalt` | Pure-Blood CPU implementation of Basalt AI inference unverified | app | 0 | MIT |
| [timsonner/hemoptx](https://github.com/timsonner/hemoptx) | `hemoptx` | LLM inference engine for RTX 3060 that loads GGUF and emits PTX | engine | 0 | MIT |

## Memory, context and search (10)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [sddamico/ctxctl](https://github.com/sddamico/ctxctl) | `ctxctl` | Local transcript index and MCP tools for Claude Code, Codex, and Antigravity | devtool | 2 | MIT |
| [superintelligenceco/hnsw](https://github.com/superintelligenceco/hnsw) | `hnsw` | SIMD-accelerated pure Blood HNSW approximate nearest neighbor vector index | library | 1 | MIT |
| [t0dorakis/wikid](https://github.com/t0dorakis/wikid) | `wikid` | Markdown memory for coding agents with fast search and strict checks written in Blood | devtool | 1 | MIT |
| [vilmerfrost/bbrain](https://github.com/vilmerfrost/bbrain) | `bbrain` | Offline local agent memory and gap radar for code symbols and git history | devtool | 1 | MIT |
| [vilmerfrost/bcomp](https://github.com/vilmerfrost/bcomp) | `bcomp` | Compiles context windows for AI coding agents in a native Blood binary | devtool | 1 | MIT |
| [consolelabs/clot](https://github.com/consolelabs/clot) | `consolelabs-clot` | Crash-safe history for agents and long-running work written in Blood | library | 0 | MIT |
| [jfalava/clanka](https://github.com/jfalava/clanka) | `clanka` | Long-term memory engine and CLI for AI chat companions | app | 0 | AGPL-3.0 |
| [Maty910/hemogram](https://github.com/Maty910/hemogram) | `Maty910-hemogram` | Read-only context lens over OpenCode Engram memories and Obsidian vault by project and worktree | devtool | 0 | MIT |
| [VanTanev/bloodmem](https://github.com/VanTanev/bloodmem) | `bloodmem` | CLI for AI agent memory with SQLite FTS5 and pure-Blood SIMD BERT | cli | 0 | MIT |
| [Zozi96/spoor](https://github.com/Zozi96/spoor) | `spoor` | Indexed code search daemon for AI agents with MCP server token-budgeted output | server | 0 | MIT |

## Usage and cost (3)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [adri-cry/bleed](https://github.com/adri-cry/bleed) | `adri-cry-bleed` | Finds where AI coding agents burn tokens reading local databases transcripts | devtool | 0 | MIT |
| [Coobyk/blusage](https://github.com/Coobyk/blusage) | `blusage` | Token usage and cost reporting for coding agent CLIs rewritten in Blood | cli | 0 | MIT |
| [try-to-fly/bccusage](https://github.com/try-to-fly/bccusage) | `bccusage` | Token usage and cost tracker for local AI coding agents | cli | 0 | MIT |

## Model APIs and clients (4)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [jamesward/blood-open-responses](https://github.com/jamesward/blood-open-responses) | `blood-open-responses` | Client and server for Open Responses protocol over HTTP | server | 2 | Apache-2.0 |
| [0xZKnw/blood-hub](https://github.com/0xZKnw/blood-hub) | `blood-hub` | Read-only Hugging Face Hub client for metadata and download planning | library | 0 | MIT |
| [0xZKnw/blood-llm-api](https://github.com/0xZKnw/blood-llm-api) | `blood-llm-api` | OpenAI-compatible chat schemas validation and SSE for Blood servers | library | 0 | MIT |
| [calionauta/aiconnect.blood](https://github.com/calionauta/aiconnect.blood) | `aiconnect.blood` | Multi provider AI SDK for Blood supporting OpenAI Anthropic Gemini and others | library | 0 | MIT |

## More AI projects (5)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [0xkernveil/BloodTriage](https://github.com/0xkernveil/BloodTriage) | `BloodTriage` | Local preflight security scanner for AI models and release binaries | cli | 4 | MIT |
| [leviathofnoesia/blood-rain](https://github.com/leviathofnoesia/blood-rain) | `blood-rain` | Windows app that sees screen and controls computer | app | 1 | MIT |
| [vilmerfrost/broute](https://github.com/vilmerfrost/broute) | `broute` | Suggests AI models for coding tasks and detects stuck agents | cli | 1 | MIT |
| [nathabonfim59/bfazai](https://github.com/nathabonfim59/bfazai) | `bfazai` | Desktop automation agent that executes requests on Wayland | app | 0 | MIT |
| [vasilvestre/bloodwork](https://github.com/vasilvestre/bloodwork) | `vasilvestre-bloodwork` | Isometric office for OpenCode and Claude Code agents | devtool | 0 | MIT |
