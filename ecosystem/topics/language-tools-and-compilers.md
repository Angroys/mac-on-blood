# Language tools and compilers: 76 Blood projects by other people

Tools for Blood code, and other languages built in Blood. This page is one of nine in the [Blood ecosystem list](../README.md), split into 6 groups.

> **Not tested by us.** Two free language models wrote the descriptions from each README, so some are wrong. Read the code before you run it.

[All topics](../README.md) · [Blood language tooling](#blood-language-tooling-11) · [Linters, formatters and checks](#linters-formatters-and-checks-14) · [Testing, coverage and code metrics](#testing-coverage-and-code-metrics-14) · [Languages, interpreters and parsers](#languages-interpreters-and-parsers-22) · [Bindings, builds and releases](#bindings-builds-and-releases-10) · [More language tools](#more-language-tools-5)

To download one, run `git submodule update --init --checkout ecosystem/<folder>`.

## Blood language tooling (11)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [arazorda/blood-ml](https://github.com/arazorda/blood-ml) | `blood-ml` | ML-style syntax layer that compiles to Blood source | devtool | 2 | MIT |
| [2na3k/blud](https://github.com/2na3k/blud) | `2na3k-blud` | Blood language server with VS Code Zed and Neovim integrations | devtool | 0 | MIT |
| [alvroble/blood-esp](https://github.com/alvroble/blood-esp) | `blood-esp` | Blood programming language compiler and standard library | devtool | 0 | MIT |
| [blood-grimoire/blood-presence](https://github.com/blood-grimoire/blood-presence) | `blood-presence` | Reads Blood source and renders a capability stance card | devtool | 0 | MIT |
| [bwplotka/benchfmt.blood](https://github.com/bwplotka/benchfmt.blood) | `benchfmt.blood` | Writes validates and converts Blood benchmark results to JSON for benchstat | devtool | 0 | Apache-2.0 |
| [JackShort/venom](https://github.com/JackShort/venom) | `venom` | Specialized Blood compiler fork for PsychoEngine with WGSL shaders | devtool | 0 | MIT |
| [jamesward/bloodstain](https://github.com/jamesward/bloodstain) | `bloodstain` | Renders Blood source code as colored HTML | devtool | 0 | Apache-2.0 |
| [jaypatel1227/blood-syntax](https://github.com/jaypatel1227/blood-syntax) | `blood-syntax` | VS Code and Cursor syntax highlighting for Blood language | devtool | 0 | MIT |
| [msalexms/blood-highlight](https://github.com/msalexms/blood-highlight) | `blood-highlight` | Line-based syntax highlighting and language detection for Blood | library | 0 | MIT |
| [sharifhsn/blood-analyzer](https://github.com/sharifhsn/blood-analyzer) | `blood-analyzer` | Language server for Blood completion references diagnostics ownership information | devtool | 0 | MIT |
| [sigmaSd/blood-repl](https://github.com/sigmaSd/blood-repl) | `blood-repl` | REPL for Blood language in terminal and browser | devtool | 0 | MIT |

## Linters, formatters and checks (14)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [johnsonav1992/bloodgates](https://github.com/johnsonav1992/bloodgates) | `bloodgates` | Zero-config software craftsmanship gate CLI for code checks and tests | cli | 4 | MIT |
| [devalade/bloodfmt](https://github.com/devalade/bloodfmt) | `bloodfmt` | Source formatter for the Blood language | devtool | 2 | MIT |
| [FilipLjubic/tla-blood](https://github.com/FilipLjubic/tla-blood) | `tla-blood` | TLA+ model checker, the checking core of ttla 0.16.0 | devtool | 0 | see repository |
| [graffhyrum/dialysis](https://github.com/graffhyrum/dialysis) | `dialysis` | Blood-native quality-gate CLI checking nine rules scoring coverage and CRAP | devtool | 0 | MIT |
| [jakekaplan/blooq](https://github.com/jakekaplan/blooq) | `blooq` | Experimental port of loq, which enforces file line limits | cli | 0 | MIT |
| [jpcamara/judgelint-blood](https://github.com/jpcamara/judgelint-blood) | `judgelint-blood` | Linter port of judgelint 0.2.4 with same commands and reports | devtool | 0 | MIT |
| [mschieller/hemolint](https://github.com/mschieller/hemolint) | `hemolint` | Finds mistakes in Dockerfiles, a port of hadolint | cli | 0 | GPL-3.0 |
| [mschieller/limulus](https://github.com/mschieller/limulus) | `limulus` | Finds mistakes in shell scripts, a port of ShellCheck | cli | 0 | GPL-3.0 |
| [sxndmxn/septum](https://github.com/sxndmxn/septum) | `septum` | Dependency checker for Blood projects that flags rule violations | devtool | 0 | MIT |
| [willbohn/bcheck](https://github.com/willbohn/bcheck) | `bcheck` | Single-binary formatter and linter for YAML TOML JSON Markdown GitHub Actions and Dockerfiles | devtool | 0 | MIT |
| [willbohn/bloodspec](https://github.com/willbohn/bloodspec) | `bloodspec` | OpenAPI and JSON Schema validator and linter with custom YAML rules and SARIF output | devtool | 0 | MIT |
| [willbohn/bsql](https://github.com/willbohn/bsql) | `bsql` | Single-binary SQL and dbt formatter and linter for Postgres SQLite Snowflake and BigQuery | devtool | 0 | MIT |
| [yuseferi/blood-actionlint](https://github.com/yuseferi/blood-actionlint) | `blood-actionlint` | port of actionlint checks GitHub Actions workflow files | cli | 0 | MIT |
| [yuseferi/blood-apidiff](https://github.com/yuseferi/blood-apidiff) | `blood-apidiff` | Finds breaking changes between two versions of a Blood package | devtool | 0 | MIT |

## Testing, coverage and code metrics (14)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [OneNoted/ghf](https://github.com/OneNoted/ghf) | `ghf` | Counts code, tests, comments, docs and finds useless tests in a repository | devtool | 1 | MIT |
| [cjanietz/graphql.blood](https://github.com/cjanietz/graphql.blood) | `graphql.blood` | GraphQL syntax parser and schema library for Blood | library | 0 | MIT |
| [dl-alexandre/blood_nif](https://github.com/dl-alexandre/blood_nif) | `blood_nif` | Write NIFs in Blood and call them from Elixir experimental | devtool | 0 | MIT |
| [gamesbrainiac/haemoglobin](https://github.com/gamesbrainiac/haemoglobin) | `haemoglobin` | Gherkin BDD framework for Blood with haemo command and scenario step results | framework | 0 | MIT |
| [gothammm/bloodwork](https://github.com/gothammm/bloodwork) | `gothammm-bloodwork` | Test coverage tool for Blood projects showing covered and uncovered lines | devtool | 0 | MIT |
| [jah2488/blood-cov](https://github.com/jah2488/blood-cov) | `blood-cov` | Code coverage for Blood projects listing unreached functions and branches | devtool | 0 | MIT |
| [jdqniel/ci-flake-bisect](https://github.com/jdqniel/ci-flake-bisect) | `ci-flake-bisect` | Detects order-dependent flaky tests and minimizes failing sequences | devtool | 0 | MIT |
| [jimmystridh/rloc-blood](https://github.com/jimmystridh/rloc-blood) | `rloc-blood` | Counts lines of code comments and blanks ported from rloc | cli | 0 | MIT |
| [joshuadavidthomas/bloodpressure](https://github.com/joshuadavidthomas/bloodpressure) | `bloodpressure` | Fast code complexity metrics for coding agents port of backpressure | cli | 0 | MIT |
| [phall1/clot](https://github.com/phall1/clot) | `phall1-clot` | Counts McCabe cyclomatic complexity for Blood functions using language branches | devtool | 0 | MIT |
| [phall1/kettokei](https://github.com/phall1/kettokei) | `kettokei` | Code counter measuring code comments docs and blanks in a tree | devtool | 0 | MIT |
| [santiberis/blood-verify-patterns](https://github.com/santiberis/blood-verify-patterns) | `blood-verify-patterns` | Formal state machines and mutation gates for Blood verification | library | 0 | MIT |
| [YukioTheSage/bcpd](https://github.com/YukioTheSage/bcpd) | `bcpd` | Finds copied code in JavaScript and TypeScript, a jscpd clone | devtool | 0 | MIT |
| [Zero-State-LLC/pawl-blood](https://github.com/Zero-State-LLC/pawl-blood) | `pawl-blood` | Port of Pawl, a ratchet and guard for test suites | cli | 0 | Apache-2.0 |

## Languages, interpreters and parsers (22)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [jkindrix/blood](https://github.com/jkindrix/blood) | `jkindrix-blood` | Research systems programming language compiler with algebraic effects and generational memory | devtool | 160 | Apache-2.0 |
| [simon-marcus/ts-blood](https://github.com/simon-marcus/ts-blood) | `ts-blood` | Experimental TypeScript 7 compiler | devtool | 3 | Apache-2.0 |
| [vjeux/stlaplus](https://github.com/vjeux/stlaplus) | `stlaplus` | Port of TLA+ tools SANY TLC PlusCal TLA2TeX from Java to Blood | devtool | 3 | MIT |
| [normalityco/oil](https://github.com/normalityco/oil) | `oil` | Programming language with compiler standard library examples and apps | devtool | 2 | MIT |
| [aewing/blood-runes](https://github.com/aewing/blood-runes) | `blood-runes` | Svelte 5 compiler with the same output as svelte/compiler | devtool | 1 | MIT |
| [cinderflaer/Quarz](https://github.com/cinderflaer/Quarz) | `Quarz` | Rust compiler, formatter, linter and language server | devtool | 1 | MIT |
| [lostcoords/lava](https://github.com/lostcoords/lava) | `lava` | Parser for JavaScript TypeScript and JSX | library | 1 | MIT |
| [manarone/bluau-lang](https://github.com/manarone/bluau-lang) | `bluau-lang` | Luau 0.751 language ported from C++ to Blood | other | 1 | MIT |
| [TomasVotruba/php-parser-in-blood](https://github.com/TomasVotruba/php-parser-in-blood) | `php-parser-in-blood` | PHP parser ported from Rust that lexes and parses PHP 8 source into AST | library | 1 | MIT |
| [0xZKnw/blood-jinja](https://github.com/0xZKnw/blood-jinja) | `blood-jinja` | Bounded Jinja template interpreter with JSON contexts loops conditions expressions for Blood | library | 0 | MIT |
| [0xZKnw/blood-markdown](https://github.com/0xZKnw/blood-markdown) | `blood-markdown` | Obsidian-flavored Markdown parser blocks inline spans wikilinks tags plain text extraction | library | 0 | MIT |
| [0xZKnw/blood-wasm](https://github.com/0xZKnw/blood-wasm) | `blood-wasm` | Sandboxed WebAssembly interpreter with bounded fuel and memory limits | library | 0 | MIT |
| [bjacobso/cloture](https://github.com/bjacobso/cloture) | `cloture` | An embeddable Lisp Forma implementation written in Blood | library | 0 | MIT |
| [blazee5/vite-plugin-blood](https://github.com/blazee5/vite-plugin-blood) | `vite-plugin-blood` | Vite plugin compiling Blood files to WebAssembly with TypeScript types | devtool | 0 | MIT |
| [daniprol/lua.blood](https://github.com/daniprol/lua.blood) | `lua.blood` | Lua interpreter | engine | 0 | MIT |
| [designxdevelop/theranos](https://github.com/designxdevelop/theranos) | `theranos` | Test runner for Blood and cross language program comparison and regression | devtool | 0 | MIT |
| [jmorrell/typst-blood](https://github.com/jmorrell/typst-blood) | `typst-blood` | Port of the Typst typesetting engine | engine | 0 | see repository |
| [kbrock84/braki](https://github.com/kbrock84/braki) | `braki` | Diagram language using brackets for nodes rows columns grids | devtool | 0 | Apache-2.0 |
| [NusretOzates/blood-pyeval](https://github.com/NusretOzates/blood-pyeval) | `blood-pyeval` | Sandboxed Python-subset evaluator for embedded data transforms and scoring scripts | library | 0 | MIT |
| [Operation-Leyline/crucible-blood](https://github.com/Operation-Leyline/crucible-blood) | `crucible-blood` | Crucible compiler, codegen, CLI, LSP, and Blood server/client/auth runtime in Blood | devtool | 0 | Apache-2.0 |
| [peculiarnewbie/bloodyscript](https://github.com/peculiarnewbie/bloodyscript) | `bloodyscript` | JavaScript engine for sandboxed programs | engine | 0 | MIT |
| [querygraph/blean](https://github.com/querygraph/blean) | `blean` | Experimental Lean 4 implementation with parser and type checker | devtool | 0 | Apache-2.0 |

## Bindings, builds and releases (10)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [agluszak/rules_blood](https://github.com/agluszak/rules_blood) | `rules_blood` | Bazel 9+ rules for building Blood programming language projects | devtool | 1 | Apache-2.0 |
| [dagger/blood-sdk](https://github.com/dagger/blood-sdk) | `blood-sdk` | SDK to write Dagger modules in Blood and call them from Blood | devtool | 1 | Apache-2.0 |
| [jzluo/transfuse](https://github.com/jzluo/transfuse) | `jzluo-transfuse` | Python and Blood bindings with import hook and build backend | devtool | 1 | MIT |
| [spinualexandru/raylib-blood-bindings](https://github.com/spinualexandru/raylib-blood-bindings) | `raylib-blood-bindings` | Blood FFI bindings for raylib 6.5-dev C library functions | library | 1 | Zlib |
| [blockgameentity/Bloodclaat](https://github.com/blockgameentity/Bloodclaat) | `Bloodclaat` | Translates Rust crates into readable Blood source code | devtool | 0 | GPL-3.0 |
| [elcoosp/coag](https://github.com/elcoosp/coag) | `coag` | Campaign engine for Blood property-testing fuzzing with persistent corpus and coverage guidance | engine | 0 | Apache-2.0 |
| [fatihaziz/blood-script](https://github.com/fatihaziz/blood-script) | `blood-script` | Single-file Blood script runner with SHA-256 build cache written in Blood | devtool | 0 | AGPL-3.0 |
| [medmo13/ir](https://github.com/medmo13/ir) | `ir` | Python package and environment manager | cli | 0 | MIT |
| [Onik97/blood-transfusion](https://github.com/Onik97/blood-transfusion) | `Onik97-blood-transfusion` | Cross-link Blood programs for Windows macOS and Linux ARM from Linux using Zig | devtool | 0 | MIT |
| [six-tech/BloodyRelease](https://github.com/six-tech/BloodyRelease) | `BloodyRelease` | Publish Blood packages from CI with a Release PR | devtool | 0 | Apache-2.0 |

## More language tools (5)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [codeatspeed/bloodmap](https://github.com/codeatspeed/bloodmap) | `bloodmap` | Structural codebase index for AI agents with symbols and references | devtool | 1 | MIT |
| [ericfode/knowledge-compiler-blood](https://github.com/ericfode/knowledge-compiler-blood) | `knowledge-compiler-blood` | Compiles a Git repository into a searchable library with graphs and diagrams | devtool | 0 | Apache-2.0 |
| [michidk/clot](https://github.com/michidk/clot) | `michidk-clot` | Env variables config files validation rules and richer help for Blood std.cli | library | 0 | MIT |
| [ravixalgorithm/vein](https://github.com/ravixalgorithm/vein) | `ravixalgorithm-vein` | Small coding agent for Claude written in Blood | devtool | 0 | MIT |
| [samonide/bloodmix](https://github.com/samonide/bloodmix) | `bloodmix` | Repomix port to Blood that packs a repo into one AI-ready file | cli | 0 | MIT |

Mac on Blood is not affiliated with these projects.
