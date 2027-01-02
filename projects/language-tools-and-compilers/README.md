# Language tools and compilers (264)

[All topics](../README.md) · [Benchmarks](../benchmarks.md) · [Download a project](../README.md#download-a-project)

Parsers, formatters, interpreters, linters, and Blood build helpers.

Folders below are relative to `projects/language-tools-and-compilers/`. Third-party projects are untested. Stars reflect the discovery date.

[New projects (174)](#new-projects-174) · [Built here (3)](#built-here-3) · [Command line — system, shell and devices (1)](#command-line--system-shell-and-devices-1) · [Package managers and builds (5)](#package-managers-and-builds-5) · [Language engines and compilers (10)](#language-engines-and-compilers-10) · [Developer tools for Blood (7)](#developer-tools-for-blood-7) · [Blood language tooling (11)](#blood-language-tooling-11) · [Linters, formatters and checks (10)](#linters-formatters-and-checks-10) · [Testing, coverage and code metrics (13)](#testing-coverage-and-code-metrics-13) · [Languages, interpreters and parsers (16)](#languages-interpreters-and-parsers-16) · [Bindings, builds and releases (9)](#bindings-builds-and-releases-9) · [More language tools (5)](#more-language-tools-5)

## New projects (174)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [tanmaypatil123/corpuscle](https://github.com/tanmaypatil123/corpuscle) | `corpuscle` | NVIDIA GPU kernel DSL and compiler written in Blood | library | 5 | MIT |
| [timfewi/jit-blood](https://github.com/timfewi/jit-blood) | `jit-blood` | JIT compiler for the Blood programming language with formal proof | cli | 2 | MIT |
| [jramirez-codes/blood-transfuse](https://github.com/jramirez-codes/blood-transfuse) | `blood-transfuse` | Automates Blood project upgrades, testing before and after compiler changes. | cli | 2 | MIT |
| [doug-andrade/bloodparse](https://github.com/doug-andrade/bloodparse) | `bloodparse` | Document parser converting PDFs, scans, and Office files to Markdown, text, or JSON. | cli | 5 | Apache-2.0 |
| [esshka/bloonk](https://github.com/esshka/bloonk) | `bloonk` | Compiles Clojure-like syntax to Blood with types, ownership, and proofs | cli | 4 | MIT |
| [vitalizecare/blood-clusters](https://github.com/vitalizecare/blood-clusters) | `blood-clusters` | Native Blood runtime implementing Effect Cluster SchemaBinary protocol and PostgreSQL tables | library | 3 | MIT |
| [ryuzcorp/bless](https://github.com/ryuzcorp/bless) | `bless` | A minimal JavaScript engine and runtime for Durable Objects in pure Blood | cli | 14 | Apache-2.0 |
| [nazeeh111/blood-anything](https://github.com/nazeeh111/blood-anything) | `nazeeh111-blood-anything` | Command-line interface that transpiles multiple languages into Blood. | cli | 42 | MIT |
| [ilyasakin/bloodkit](https://github.com/ilyasakin/bloodkit) | `bloodkit` | Sandboxed virtual Bash interpreter and in-memory virtual filesystem with multi-language bindings | library | 10 | MIT |
| [dylang/bloodhound](https://github.com/dylang/bloodhound) | `bloodhound` | Browser extension that highlights and explains Blood code on GitHub and Tangled | app | 2 | MIT |
| [mitsurikan255/bloodthrall](https://github.com/mitsurikan255/bloodthrall) | `bloodthrall` | Coding agent for Blood that writes code, tests, and corrects compiler errors. | app | 1 | MIT |
| [macrossbr/fsx-blood-companion](https://github.com/macrossbr/fsx-blood-companion) | `fsx-blood-companion` | Companion toolchain for FSX: catalog compiler, wire codec, formal verification. | cli | 0 | see repository |
| [manzoor231/brindle](https://github.com/manzoor231/brindle) | `brindle` | A typed backend language and compiler for building APIs | cli | 1 | MIT |
| [jeyep18/blood-advice](https://github.com/jeyep18/blood-advice) | `blood-advice` | Validates Blood compiler and linter advice keeps code working | cli | 0 | MIT |
| [kidikaros/blood-lm](https://github.com/kidikaros/blood-lm) | `blood-lm` | Character-level GPT and diffusion-refine denoiser written in Blood. | cli | 0 | see repository |
| [darshan101005/blood-compiler](https://github.com/darshan101005/blood-compiler) | `blood-compiler` | Online Blood compiler and docs hub running in WebAssembly. | app | 0 | MIT |
| [dreamwaredevelopment/blood-mutate](https://github.com/dreamwaredevelopment/blood-mutate) | `blood-mutate` | Mutation testing CLI and MCP server for Blood language | cli | 0 | MIT |
| [naimworks/blood-whisperer](https://github.com/naimworks/blood-whisperer) | `blood-whisperer` | Local Wayland voice dictation daemon written in Blood and CUDA | server | 1 | MIT |
| [mr-process/blast](https://github.com/mr-process/blast) | `blast` | Blood CLI for tokenizers, dataset tools, embeddings, eval scoring, and numeric kernels. | cli | 0 | MIT |
| [blood-libs/wayland-wire](https://github.com/blood-libs/wayland-wire) | `wayland-wire` | Zero-allocation Wayland binary wire codec and XML protocol parser library | library | 0 | MIT |
| [blood-libs/x509-parser](https://github.com/blood-libs/x509-parser) | `x509-parser` | Pure Blood zero-allocation X.509 certificate, CRL, and CSR parser | library | 0 | MIT |
| [blood-libs/swf-flash](https://github.com/blood-libs/swf-flash) | `swf-flash` | SWF v1-v19 binary animation codec, parser, and writer library | library | 0 | MIT |
| [blood-libs/typed-path](https://github.com/blood-libs/typed-path) | `typed-path` | Pure Blood Unix and Windows path parser and normalizer | library | 0 | MIT |
| [blood-libs/urlpattern](https://github.com/blood-libs/urlpattern) | `urlpattern` | WHATWG URLPattern parser, compiler and matcher library in Blood | library | 0 | MIT |
| [blood-libs/vcd-waveform](https://github.com/blood-libs/vcd-waveform) | `vcd-waveform` | Zero-allocation IEEE 1364 VCD waveform parser and writer library | library | 0 | MIT |
| [blood-libs/smtlib2](https://github.com/blood-libs/smtlib2) | `smtlib2` | Pure Blood SMT-LIB 2.6 parser, arena AST, validator, and round-trip formatter | library | 0 | MIT |
| [blood-libs/ssri-integrity](https://github.com/blood-libs/ssri-integrity) | `ssri-integrity` | Zero-allocation W3C Subresource Integrity parser and verifier library. | library | 0 | Apache-2.0 |
| [blood-libs/ryu](https://github.com/blood-libs/ryu) | `ryu` | Pure Blood IEEE-754 float formatter and parser | library | 0 | Apache-2.0 |
| [blood-libs/sarif-report](https://github.com/blood-libs/sarif-report) | `sarif-report` | Pure Blood SARIF v2.1.0 codec with zero-alloc streaming parser, validator, and writer | library | 0 | MIT |
| [blood-libs/serde-qs](https://github.com/blood-libs/serde-qs) | `serde-qs` | Pure Blood nested query-string parser, arena DOM, and serializer | library | 0 | MIT |
| [blood-libs/resolv-conf](https://github.com/blood-libs/resolv-conf) | `resolv-conf` | Zero-allocation /etc/resolv.conf parser, writer, and streaming codec in Blood. | library | 0 | see repository |
| [blood-libs/rtf-doc](https://github.com/blood-libs/rtf-doc) | `rtf-doc` | Pure Blood RTF 1.9.1 lexer parser plain-text extractor and writer | library | 0 | MIT |
| [blood-libs/rtsp-wire](https://github.com/blood-libs/rtsp-wire) | `rtsp-wire` | Zero-allocation RTSP 1.0/2.0 wire codec with streaming parser | library | 0 | MIT |
| [blood-libs/proguard-map](https://github.com/blood-libs/proguard-map) | `proguard-map` | Zero-allocation ProGuard and R8 mapping parser and stack trace deobfuscator | library | 0 | see repository |
| [blood-libs/node-semver](https://github.com/blood-libs/node-semver) | `node-semver` | SemVer 2.0.0 parser and range algebra library for Blood | library | 0 | Apache-2.0 |
| [blood-libs/oci-spec](https://github.com/blood-libs/oci-spec) | `oci-spec` | Pure Blood OCI Image Runtime and Distribution specification codec library | library | 0 | Apache-2.0 |
| [blood-libs/opml-outline](https://github.com/blood-libs/opml-outline) | `opml-outline` | Zero-dependency OPML 1.0/1.1/2.0 parser and writer library for Blood | library | 0 | Apache-2.0 |
| [blood-libs/mt940-swift](https://github.com/blood-libs/mt940-swift) | `mt940-swift` | SWIFT MT940 and SEPA/ZKA bank statement parser codec | library | 0 | MIT |
| [blood-libs/musicxml](https://github.com/blood-libs/musicxml) | `musicxml` | MusicXML 4.0 zero-dependency parser, streamer, and writer library | library | 0 | MIT |
| [blood-libs/netrc-auth](https://github.com/blood-libs/netrc-auth) | `netrc-auth` | Zero-allocation .netrc credential file parser and writer library in Blood | library | 0 | see repository |
| [blood-libs/nginx-config](https://github.com/blood-libs/nginx-config) | `nginx-config` | Nginx configuration AST parser, semantic validator, and formatter library | library | 0 | Apache-2.0 |
| [blood-libs/logfmt-kv](https://github.com/blood-libs/logfmt-kv) | `logfmt-kv` | Zero-allocation logfmt structured log parser and encoder library | library | 0 | MIT |
| [blood-libs/makefile-ninja](https://github.com/blood-libs/makefile-ninja) | `makefile-ninja` | Pure Blood lossless parser, expander, and writer for Make and Ninja files. | library | 0 | Apache-2.0 |
| [blood-libs/mediatype](https://github.com/blood-libs/mediatype) | `mediatype` | Pure Blood zero-allocation MIME media type parser, canonicalizer, and Accept header toolkit | library | 0 | MIT |
| [blood-libs/lexopt](https://github.com/blood-libs/lexopt) | `lexopt` | CLI argument parser ported from Rust lexopt with zero heap allocations | library | 0 | MIT |
| [blood-libs/har-archive](https://github.com/blood-libs/har-archive) | `har-archive` | W3C HTTP Archive JSON codec with streaming parser and waterfall analyzer | library | 0 | MIT |
| [blood-libs/http-range](https://github.com/blood-libs/http-range) | `http-range` | Zero-allocation HTTP Range, Content-Range, and Accept-Ranges parser library | library | 0 | MIT |
| [blood-libs/fstab-table](https://github.com/blood-libs/fstab-table) | `fstab-table` | Zero-allocation parser, validator, and writer for Linux /etc/fstab files. | library | 0 | MIT |
| [blood-libs/git-conventional](https://github.com/blood-libs/git-conventional) | `git-conventional` | Zero-allocation Conventional Commits parser, validator, and SemVer bump calculator | library | 0 | Apache-2.0 |
| [blood-libs/git-mailmap](https://github.com/blood-libs/git-mailmap) | `git-mailmap` | Pure Blood Git .mailmap parser, resolver, and canonical writer | library | 0 | Apache-2.0 |
| [blood-libs/git-url-parse](https://github.com/blood-libs/git-url-parse) | `git-url-parse` | Zero-allocation Git URL parser, normalizer, and hosting provider metadata extractor. | library | 0 | MIT |
| [blood-libs/glsl-ast](https://github.com/blood-libs/glsl-ast) | `glsl-ast` | Zero-allocation GLSL 4.50 lexer, preprocessor, flat-arena AST parser, and canonical printer | library | 0 | BSD-3-Clause |
| [blood-libs/fast-float](https://github.com/blood-libs/fast-float) | `fast-float` | Exact IEEE-754 decimal-to-binary f64 and f32 parser library | library | 0 | MIT |
| [blood-libs/fb2-ebook](https://github.com/blood-libs/fb2-ebook) | `fb2-ebook` | FictionBook 2.0/2.1 XML e-book parser and writer library | library | 0 | MIT |
| [blood-libs/docx-ooxml](https://github.com/blood-libs/docx-ooxml) | `docx-ooxml` | Pure-Blood ECMA-376 OOXML WordprocessingML .docx codec and OPC ZIP parser | library | 0 | MIT |
| [blood-libs/dotenvy](https://github.com/blood-libs/dotenvy) | `dotenvy` | Pure Blood .env parser, variable substitution engine, and lossless serializer | library | 0 | MIT |
| [blood-libs/dxf-cad](https://github.com/blood-libs/dxf-cad) | `dxf-cad` | Pure Blood AutoCAD DXF ASCII/binary parser, CAD model, and canonical writer | library | 0 | MIT |
| [blood-libs/editorconfig](https://github.com/blood-libs/editorconfig) | `editorconfig` | EditorConfig v0.16+ parser, glob engine, cascade resolver, and writer | library | 0 | Apache-2.0 |
| [blood-libs/email-address](https://github.com/blood-libs/email-address) | `email-address` | Pure Blood zero-allocation RFC 5321/5322/6531 email address validator and parser | library | 0 | MIT |
| [blood-libs/codeowners](https://github.com/blood-libs/codeowners) | `codeowners` | Zero-allocation GitHub and GitLab CODEOWNERS parser matcher linter and writer library | library | 0 | MIT |
| [blood-libs/content-disposition](https://github.com/blood-libs/content-disposition) | `content-disposition` | Pure Blood zero-alloc HTTP Content-Disposition parser and formatter library | library | 0 | MIT |
| [blood-libs/cookie](https://github.com/blood-libs/cookie) | `cookie` | Zero-allocation RFC 6265 HTTP cookie parser and formatter library | library | 0 | MIT |
| [blood-libs/cvss-score](https://github.com/blood-libs/cvss-score) | `cvss-score` | CVSS v2.0/v3.0/v3.1/v4.0 vector parser, scorer, and serializer library | library | 0 | Apache-2.0 |
| [blood-libs/cyclonedx-sbom](https://github.com/blood-libs/cyclonedx-sbom) | `cyclonedx-sbom` | SBOM JSON parser, validator, and writer for CycloneDX v1.3-1.7 | library | 0 | Apache-2.0 |
| [blood-libs/data-url](https://github.com/blood-libs/data-url) | `data-url` | Zero-allocation WHATWG data URL parser and SIMD forgiving-base64 library | library | 0 | MIT |
| [blood-libs/bvh-mocap](https://github.com/blood-libs/bvh-mocap) | `bvh-mocap` | Pure Blood BVH motion capture parser, writer, and forward kinematics library | library | 0 | MIT |
| [blood-libs/bytesize](https://github.com/blood-libs/bytesize) | `bytesize` | Zero-alloc IEC/SI byte size parser and IEEE-754 formatter library | library | 0 | Apache-2.0 |
| [blood-libs/android-dex](https://github.com/blood-libs/android-dex) | `android-dex` | Zero-allocation Android Dalvik Executable parser, Dalvik disassembler, and .dex writer | library | 0 | MIT |
| [blood-libs/bcp47-langtag](https://github.com/blood-libs/bcp47-langtag) | `bcp47-langtag` | Pure Blood zero-alloc BCP 47 parser, canonicalizer, and RFC 4647 matching library. | library | 0 | MIT |
| [blood-libs/beancount](https://github.com/blood-libs/beancount) | `beancount` | Beancount v2/v3 accounting parser, decimal engine, ledger, and writer library | library | 0 | MIT |
| [b13-ss/vexel](https://github.com/b13-ss/vexel) | `vexel` | Blood programming language compiler and standard library | cli | 1 | MIT |
| [0xlulzsec/bloodstack-lint](https://github.com/0xlulzsec/bloodstack-lint) | `bloodstack-lint` | Static linter and formatter for Blood source code | cli | 0 | MIT |
| [knightshadows/bloodport](https://github.com/knightshadows/bloodport) | `bloodport` | CLI and MCP server for porting codebases into Blood. | cli | 10 | MIT |
| [indosaram/bloodscript](https://github.com/indosaram/bloodscript) | `bloodscript` | Independent web language and compiler written in Blood | cli | 1 | see repository |
| [donadnan2002/bloodpad](https://github.com/donadnan2002/bloodpad) | `bloodpad` | GPU-accelerated native text editor written in Blood with syntax highlighting | app | 0 | see repository |
| [blood-libs/wit-parser](https://github.com/blood-libs/wit-parser) | `wit-parser` | Pure Blood WIT IDL lexer, parser, resolver, and validator library | library | 0 | Apache-2.0 |
| [blood-libs/tiktoken](https://github.com/blood-libs/tiktoken) | `tiktoken` | Pure-Blood BPE tokenizer compatible with OpenAI tiktoken for LLMs | library | 0 | see repository |
| [blood-libs/ttf-opentype](https://github.com/blood-libs/ttf-opentype) | `ttf-opentype` | Zero-allocation TrueType/OpenType/TTC font parser and SFNT/TTC builder library. | library | 0 | MIT |
| [blood-libs/typst-syntax](https://github.com/blood-libs/typst-syntax) | `typst-syntax` | Pure Blood lossless Typst lexer, parser, CST, and formatter. | library | 0 | Apache-2.0 |
| [blood-libs/vtt-srt](https://github.com/blood-libs/vtt-srt) | `vtt-srt` | Subtitle parser, validator, time-shifter, and cross-converter for WebVTT, SRT, and ASS/SSA. | library | 0 | MIT |
| [blood-libs/warc-archive](https://github.com/blood-libs/warc-archive) | `warc-archive` | ISO 28500 WARC 1.0/1.1 streaming parser, validator, and writer library | library | 0 | MIT |
| [blood-libs/wasmi](https://github.com/blood-libs/wasmi) | `wasmi` | Pure-Blood WebAssembly 1.0 sandboxed bytecode interpreter with deterministic fuel metering. | library | 0 | Apache-2.0 |
| [blood-libs/wasmparser](https://github.com/blood-libs/wasmparser) | `wasmparser` | WebAssembly 2.0 binary parser, validator, and WAT disassembler library | library | 0 | Apache-2.0 |
| [blood-libs/sourcemap](https://github.com/blood-libs/sourcemap) | `sourcemap` | ECMA-426 Source Map v3 parser, VLQ codec, lookup, and builder library | library | 0 | see repository |
| [blood-libs/spdx](https://github.com/blood-libs/spdx) | `spdx` | SPDX license expression parser, evaluator, and compatibility matcher library | library | 0 | Apache-2.0 |
| [blood-libs/starlark](https://github.com/blood-libs/starlark) | `starlark` | Pure Blood Starlark configuration language lexer, parser, AST, and sandboxed evaluator | library | 0 | Apache-2.0 |
| [blood-libs/thrift-wire](https://github.com/blood-libs/thrift-wire) | `thrift-wire` | Apache Thrift Binary and Compact wire protocols, IDL parser, and framed transport | library | 0 | Apache-2.0 |
| [blood-libs/rdf-turtle](https://github.com/blood-libs/rdf-turtle) | `rdf-turtle` | W3C RDF 1.1 Turtle, TriG, N-Triples, N-Quads parser and serializer | library | 0 | MIT |
| [blood-libs/rego](https://github.com/blood-libs/rego) | `rego` | Pure Blood parser, AST, evaluator, and built-in library for the Rego policy language | library | 0 | Apache-2.0 |
| [blood-libs/rhai](https://github.com/blood-libs/rhai) | `rhai` | Pure Blood Rhai embedded scripting language lexer, parser, AST, and sandboxed evaluator | library | 0 | Apache-2.0 |
| [blood-libs/rnix](https://github.com/blood-libs/rnix) | `rnix` | Nix expression language lexer, lossless parser, formatter, and static linter | library | 0 | MIT |
| [blood-libs/ron](https://github.com/blood-libs/ron) | `ron` | Pure Blood RON parser, AST, serializer, and JSON bridge library | library | 0 | Apache-2.0 |
| [blood-libs/sexpr-edn](https://github.com/blood-libs/sexpr-edn) | `sexpr-edn` | Pure Blood parser, AST, and printer for S-expressions and Clojure EDN formats | library | 0 | Apache-2.0 |
| [blood-libs/orgize](https://github.com/blood-libs/orgize) | `orgize` | Emacs Org-mode AST parser with HTML and JSON exporters | library | 0 | see repository |
| [blood-libs/pest](https://github.com/blood-libs/pest) | `pest` | Pure Blood PEG grammar parser, validator, optimizer, and VM runtime engine | library | 0 | Apache-2.0 |
| [blood-libs/promql](https://github.com/blood-libs/promql) | `promql` | PromQL parser, validator, formatter, and in-memory evaluator library | library | 0 | Apache-2.0 |
| [blood-libs/prql](https://github.com/blood-libs/prql) | `prql` | Pure Blood PRQL parser, resolver, and multi-dialect SQL compiler | library | 0 | Apache-2.0 |
| [blood-libs/purl-cpe](https://github.com/blood-libs/purl-cpe) | `purl-cpe` | Package URL and CPE 2.3 parser, validator, and canonicalizer for SBOMs | library | 0 | see repository |
| [blood-libs/python-ast](https://github.com/blood-libs/python-ast) | `python-ast` | Pure Blood Python 3.12 lexer, parser, typed AST, and canonical unparser library | library | 0 | MIT |
| [blood-libs/midly](https://github.com/blood-libs/midly) | `midly` | Pure Blood MIDI file parser, encoder, tempo map, and timing engine | library | 0 | MIT |
| [blood-libs/mp4-isobmff](https://github.com/blood-libs/mp4-isobmff) | `mp4-isobmff` | ISO BMFF box parser and MP4/MOV writer library | library | 0 | MIT |
| [blood-libs/netflow-ipfix](https://github.com/blood-libs/netflow-ipfix) | `netflow-ipfix` | Pure Blood binary wire codec and parser for NetFlow v5/v7/v9 and IPFIX protocols | library | 0 | MIT |
| [blood-libs/nmea-ais](https://github.com/blood-libs/nmea-ais) | `nmea-ais` | NMEA 0183 parser/formatter and ITU-R M.1371 AIS decoder library | library | 0 | MIT |
| [blood-libs/openapi](https://github.com/blood-libs/openapi) | `openapi` | OpenAPI 3.0/3.1 parser, validator, $ref resolver, and API linter library | library | 0 | Apache-2.0 |
| [blood-libs/openpgp-wire](https://github.com/blood-libs/openpgp-wire) | `openpgp-wire` | Pure Blood OpenPGP wire format parser, encoder, and certificate inspector | library | 0 | MIT |
| [blood-libs/jaq](https://github.com/blood-libs/jaq) | `jaq` | Pure-Blood jq JSON query interpreter with DoS protection | library | 0 | see repository |
| [blood-libs/java-classfile](https://github.com/blood-libs/java-classfile) | `java-classfile` | Pure Blood JVM class file parser, bytecode disassembler, and round-trip writer library | library | 0 | see repository |
| [blood-libs/json-logic](https://github.com/blood-libs/json-logic) | `json-logic` | Pure Blood JSONLogic compiler, evaluator, optimizer, and trace explainer library | library | 0 | Apache-2.0 |
| [blood-libs/kdl](https://github.com/blood-libs/kdl) | `kdl` | KDL document language parser, serializer, formatter, and query engine | library | 0 | Apache-2.0 |
| [blood-libs/graphql-parser](https://github.com/blood-libs/graphql-parser) | `graphql-parser` | GraphQL lexer, parser, AST, validator, formatter, and minifier library | library | 0 | see repository |
| [blood-libs/hcl](https://github.com/blood-libs/hcl) | `hcl` | HCL2 lexer, parser, AST, evaluator, and formatter library | library | 0 | see repository |
| [blood-libs/hl7-v2](https://github.com/blood-libs/hl7-v2) | `hl7-v2` | HL7 v2.x clinical healthcare message parser, escape codec, and ACK generator | library | 0 | MIT |
| [blood-libs/hocon](https://github.com/blood-libs/hocon) | `hocon` | Pure Blood HOCON config parser, merger, resolver, and formatter library | library | 0 | MIT |
| [blood-libs/http-sfv](https://github.com/blood-libs/http-sfv) | `http-sfv` | HTTP Structured Field Values parser and header codec library | library | 0 | Apache-2.0 |
| [blood-libs/ini](https://github.com/blood-libs/ini) | `ini` | Format-preserving INI parser and serializer for Blood | library | 0 | see repository |
| [blood-libs/gpx-kml](https://github.com/blood-libs/gpx-kml) | `gpx-kml` | Pure-Blood GPX, KML, and TCX streaming parser, serializer, and geospatial analytics library | library | 0 | MIT |
| [blood-libs/dns-wire](https://github.com/blood-libs/dns-wire) | `dns-wire` | Pure Blood DNS wire parser, encoder, and RFC 1035 zonefile parser | library | 0 | Apache-2.0 |
| [blood-libs/dockerfile](https://github.com/blood-libs/dockerfile) | `dockerfile` | Pure Blood Dockerfile/Containerfile parser, AST, linter, and multi-stage build graph | library | 0 | see repository |
| [blood-libs/edi-x12-edifact](https://github.com/blood-libs/edi-x12-edifact) | `edi-x12-edifact` | ANSI X12 and UN/EDIFACT EDI parser, validator, builder, and JSON bridge library | library | 0 | MIT |
| [blood-libs/fix-protocol](https://github.com/blood-libs/fix-protocol) | `fix-protocol` | FIX financial messaging wire protocol parser and builder library | library | 0 | MIT |
| [blood-libs/fluent](https://github.com/blood-libs/fluent) | `fluent` | Fluent FTL localization parser, AST, serializer, and bundle resolver library | library | 0 | Apache-2.0 |
| [blood-libs/cddl](https://github.com/blood-libs/cddl) | `cddl` | CDDL parser, AST, and JSON/CBOR schema validator library | library | 0 | see repository |
| [blood-libs/cedar-policy](https://github.com/blood-libs/cedar-policy) | `cedar-policy` | Pure Blood Cedar v4 policy parser, entity store, and authorizer | library | 0 | Apache-2.0 |
| [blood-libs/css-syntax](https://github.com/blood-libs/css-syntax) | `css-syntax` | CSS tokenizer, stylesheet parser, selector engine, minifier, and custom property resolver | library | 0 | MIT |
| [blood-libs/djot](https://github.com/blood-libs/djot) | `djot` | Djot markup language parser, AST, and HTML5 renderer library. | library | 0 | MIT |
| [blood-libs/bencode-torrent](https://github.com/blood-libs/bencode-torrent) | `bencode-torrent` | Bencode codec, BitTorrent torrent parser, InfoHash, and Magnet URI library | library | 0 | MIT |
| [blood-libs/bgp-mrt-wire](https://github.com/blood-libs/bgp-mrt-wire) | `bgp-mrt-wire` | Pure Blood binary parser and encoder for BGP-4 and MRT | library | 0 | MIT |
| [blood-libs/biblatex](https://github.com/blood-libs/biblatex) | `biblatex` | Pure-Blood BibTeX and BibLaTeX parser, macro expander, and formatter | library | 0 | Apache-2.0 |
| [blood-libs/calcard](https://github.com/blood-libs/calcard) | `calcard` | iCalendar and vCard parser, builder, serializer, and JSON bridge | library | 0 | Apache-2.0 |
| [blood-libs/can-dbc](https://github.com/blood-libs/can-dbc) | `can-dbc` | CAN .dbc parser, formatter, and zero-allocation signal encoder/decoder | library | 0 | MIT |
| [blood-libs/asciidoc](https://github.com/blood-libs/asciidoc) | `asciidoc` | AsciiDoc parser, AST, and HTML5/DocBook5/JSON exporters written in Blood | library | 0 | MIT |
| [1rayhan-r/bloodxml](https://github.com/1rayhan-r/bloodxml) | `bloodxml` | Pure Blood XML parser, DOM and serializer with round-trip support | library | 0 | MIT |
| [1rayhan-r/c2blood](https://github.com/1rayhan-r/c2blood) | `c2blood` | Transpiles a C subset to Blood source code | cli | 0 | MIT |
| [1rayhan-r/sandblood](https://github.com/1rayhan-r/sandblood) | `sandblood` | WebAssembly interpreter and sandboxed plugin host written in Blood | app | 0 | MIT |
| [zul-qarnain/blood-whatlang](https://github.com/zul-qarnain/blood-whatlang) | `blood-whatlang` | Detects natural language and script of Blood text with confidence | library | 1 | MIT |
| [vampirichq/blood_highlight](https://github.com/vampirichq/blood_highlight) | `blood_highlight` | Blood-native syntax highlighting lexer and HTML renderer for docs and Obsidian | library | 0 | MIT |
| [twistingtwists/beam-blood](https://github.com/twistingtwists/beam-blood) | `beam-blood` | Experimental BEAM VM running Erlang beam files via Blood interpreter and JIT | cli | 2 | Apache-2.0 |
| [miskoto/blood-multipart](https://github.com/miskoto/blood-multipart) | `blood-multipart` | Strict multipart/form-data parser and body builder for Blood | library | 0 | MIT |
| [midgetbrony/blooddos](https://github.com/midgetbrony/blooddos) | `blooddos` | DOS SDK and COM toolchain for compiling Blood to real-mode executables | cli | 0 | MIT |
| [jrh89/coagulate](https://github.com/jrh89/coagulate) | `coagulate` | Composable runtime JSON schema validation and schema generation for Blood | library | 0 | MIT |
| [hortonsoftware/roblox-transfusion](https://github.com/hortonsoftware/roblox-transfusion) | `roblox-transfusion` | Blood to Luau compiler and framework for Roblox games | cli | 0 | MIT |
| [blood-libs/cel](https://github.com/blood-libs/cel) | `cel` | Google Common Expression Language parser and evaluator written in Blood | library | 0 | see repository |
| [blood-libs/mail-parser](https://github.com/blood-libs/mail-parser) | `mail-parser` | Fault-tolerant RFC 5322 MIME Multipart email parser in Blood | library | 0 | Apache-2.0 |
| [blood-libs/sqlparser](https://github.com/blood-libs/sqlparser) | `sqlparser` | Multi-dialect SQL lexer, parser, AST, formatter, and analyzer library | library | 0 | Apache-2.0 |
| [ameyanagi/heme-blood-lsp](https://github.com/ameyanagi/heme-blood-lsp) | `heme-blood-lsp` | Independent Blood language server for VS Code built with Heme framework | cli | 0 | Apache-2.0 |
| [ameyanagi/heme-jp-patent-lsp](https://github.com/ameyanagi/heme-jp-patent-lsp) | `heme-jp-patent-lsp` | VS Code language server for Japanese patent claim drafts in Blood | app | 0 | Apache-2.0 |
| [ameyanagi/heme-lsp](https://github.com/ameyanagi/heme-lsp) | `heme-lsp` | Language server framework for building LSP servers in Blood | library | 0 | Apache-2.0 |
| [ameyanagi/heme-python-lsp](https://github.com/ameyanagi/heme-python-lsp) | `heme-python-lsp` | Lightweight Python language server for VS Code built in Blood with Heme. | cli | 0 | Apache-2.0 |
| [ameyanagi/heme-us-patent-lsp](https://github.com/ameyanagi/heme-us-patent-lsp) | `heme-us-patent-lsp` | VS Code LSP for US patent claim navigation and reference checks in Blood | app | 0 | Apache-2.0 |
| [ahmethacibalgil/redcell](https://github.com/ahmethacibalgil/redcell) | `redcell` | Data science library for Blood: CSV to trained model, no runtime Python. | library | 0 | MIT |
| [actions-marketplace-validations/vibe-with-me-tools_phpwhiff](https://github.com/actions-marketplace-validations/vibe-with-me-tools_phpwhiff) | `vibe-with-me-tools_phpwhiff` | A fast PHP code style sniffer, a Blood port of PHP_CodeSniffer | cli | 0 | see repository |
| [danijel-enoch/bloodity](https://github.com/danijel-enoch/bloodity) | `bloodity` | Transpiler written in Blood that compiles Blood to Solidity or Yul. | cli | 0 | MIT |
| [jgarzik/bpython](https://github.com/jgarzik/bpython) | `bpython` | Free-threaded Python 3.12 interpreter and compiler written in Blood | cli | 4 | MIT |
| [yumemi-thomas/globin](https://github.com/yumemi-thomas/globin) | `globin` | Incremental JavaScript TypeScript JSX and TSX parser written in Blood | library | 0 | MIT |
| [uhudsavasindankacanokcu2/sparsix](https://github.com/uhudsavasindankacanokcu2/sparsix) | `sparsix` | Zero-dependency structured sparsity compiler and live zero-skipping SpMV engine (CSR / BSR-4x4 / 2:4 N:M) written 100% in Anomaly Blood | other | 0 | MIT |
| [paulofranco/bloodletting](https://github.com/paulofranco/bloodletting) | `bloodletting` | Pure Blood PDF parser and text extractor library | library | 1 | MIT |
| [musubiresearch/tinylm](https://github.com/musubiresearch/tinylm) | `tinylm` | Tiny character-level language model trained and run from scratch in Blood | cli | 0 | Apache-2.0 |
| [mahdikalantari555/bloodtorch](https://github.com/mahdikalantari555/bloodtorch) | `bloodtorch` | CPU-first tensor runtime with reverse-mode autograd written in Blood. | library | 0 | see repository |
| [jrh89/serum](https://github.com/jrh89/serum) | `serum` | Static API documentation generator and llms.txt exporter for Blood projects. | cli | 0 | MIT |
| [cinderflaer/rust2blood](https://github.com/cinderflaer/rust2blood) | `rust2blood` | Rust to Blood transpiler with workspace migration and C-ABI bridge generation | cli | 0 | MIT |
| [bloodhq/wasm](https://github.com/bloodhq/wasm) | `wasm` | WebAssembly runtime library and command-line tool written in Blood | library | 0 | MIT |
| [bloodhq/js](https://github.com/bloodhq/js) | `js` | JavaScript engine and runtime written in Blood with an ARM64 JIT compiler | library | 0 | MIT |
| [bencehornyak/btempl](https://github.com/bencehornyak/btempl) | `btempl` | HTML templating compiler, transpiler, runtime, formatter, and LSP proxy for Blood | cli | 0 | MIT |
| [aaronp/bfsc](https://github.com/aaronp/bfsc) | `bfsc` | A fast Solidity compiler written in Blood for the Cancun EVM. | cli | 1 | Apache-2.0 |
| [crucibis/tholin-blood](https://github.com/crucibis/tholin-blood) | `tholin-blood` | Prototype Tholin compiler written in Blood that emits verified Blood code. | cli | 0 | MIT |
| [obselate/vkblood](https://github.com/obselate/vkblood) | `vkblood` | Drop-in Linux Vulkan loader, runtime validator, and C/C++ header generator | library | 18 | Apache-2.0 |
| [cinderflaer/fireblood](https://github.com/cinderflaer/fireblood) | `fireblood` | Low-RAM browser runtime and drop-in allocator | app | 2 | MIT |
| [JayJamieson/spark](https://github.com/JayJamieson/spark) | `spark` | AWS Lambda runtime support library for Blood language | library | 1 | MIT |
| [adityuhkapoor/lune-blood](https://github.com/adityuhkapoor/lune-blood) | `lune-blood` | High-performance standalone Luau runtime and CLI with JIT and bytecode caching | cli | 0 | MIT |
| [Charled1/blood-port](https://github.com/Charled1/blood-port) | `blood-port` | MCP server that verifies Blood code ports match originals bit for bit | server | 0 | MPL-2.0 |
| [CodeRitzy/Blood2Prompt](https://github.com/CodeRitzy/Blood2Prompt) | `Blood2Prompt` | Turns a whole codebase into one AI prompt | cli | 0 | MIT |
| [Dawe1600/sejf-cli](https://github.com/Dawe1600/sejf-cli) | `sejf-cli` | Linter for Obsidian vaults and daily notes written in Blood | cli | 0 | MIT |
| [Helms-AI/ferro](https://github.com/Helms-AI/ferro) | `ferro` | Systems programming language compiler and standard library | cli | 0 | MIT |
| [Scottcjn/blood-power](https://github.com/Scottcjn/blood-power) | `blood-power` | POWER ppc64le Linux port of the Blood compiler | cli | 0 | MIT |

## Built here (3)

| Project | Folder | What it does | Original | Status and limits |
| --- | --- | --- | --- | --- |
| [yamllint-blood](https://github.com/Angroys/yamllint-blood) | `yamllint-blood` | Checks YAML files with the rules, configuration and reports of yamllint 1.38.0 | yamllint | [Details](../benchmarks.md#yamllint-blood) |
| [markdownlint-blood](https://github.com/Angroys/markdownlint-blood) | `markdownlint-blood` | Checks and fixes Markdown files like markdownlint-cli 0.50.1, without Node | markdownlint-cli | [Details](../benchmarks.md#markdownlint-blood) |
| [codespell-blood](https://github.com/Angroys/codespell-blood) | `codespell-blood` | Finds and corrects common misspellings with the dictionaries of codespell 2.4.3 | codespell | [Details](../benchmarks.md#codespell-blood) |

## Command line — system, shell and devices (1)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [AZGDO/flex](https://github.com/AZGDO/flex) | `flex` | Decompiler for x86-64 Linux and Windows programs, with a window and a command line | none stated | yes |

## Package managers and builds (5)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [anomalyco/thorn](https://github.com/anomalyco/thorn) | `thorn` | Package manager and build system | none stated | yes |
| [tryalan-ai/bpip](https://github.com/tryalan-ai/bpip) | `bpip` | Python packages, after `pip` | MIT | no, build it yourself |
| [wired-layer-co-labs/uv-blood](https://github.com/wired-layer-co-labs/uv-blood) | `uv-blood` | Python packages, a rewrite of `uv` | none stated | see its releases |
| [Artemis-Development-Group/slice](https://github.com/Artemis-Development-Group/slice) | `slice` | Android's Soong build system | MIT | no, build it yourself |
| [Grandbusta/gush](https://github.com/Grandbusta/gush) | `gush` | Node packages, after `npm` | none stated | yes |

## Language engines and compilers (10)

| Project | Folder | What it does | Licence | Mac download |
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

## Developer tools for Blood (7)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [vincentkoc/blood-anything](https://github.com/vincentkoc/blood-anything) | `blood-anything` | Ports one function at a time and catches changes in behaviour | MIT | see its releases |
| [anveld-dev/bandage](https://github.com/anveld-dev/bandage) | `bandage` | Finds dead code, unused dependencies and repeated code | MIT | yes |
| [grisetio/blood-nix](https://github.com/grisetio/blood-nix) | `blood-nix` | Nix packages and builds for Blood | MIT | no, build it yourself |
| [haalp/paint2blood](https://github.com/haalp/paint2blood) | `paint2blood` | Ports Python, Go, TypeScript and Rust to Blood and checks the result against the original | MIT | no, build it yourself |
| [jonnyzzz/ij-blood](https://github.com/jonnyzzz/ij-blood) | link only (SHA-256) | Blood support for IntelliJ and related editors | Apache-2.0 | see its releases |
| [hashgraph-online/blood-scanner](https://github.com/hashgraph-online/blood-scanner) | `blood-scanner` | Security scanner for Blood projects | Apache-2.0 | yes |
| [drj613/pathogen](https://github.com/drj613/pathogen) | `pathogen` | Mutation testing | MIT | no, build it yourself |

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

## Linters, formatters and checks (10)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [johnsonav1992/bloodgates](https://github.com/johnsonav1992/bloodgates) | `bloodgates` | Zero-config software craftsmanship gate CLI for code checks and tests | cli | 4 | MIT |
| [devalade/bloodfmt](https://github.com/devalade/bloodfmt) | `bloodfmt` | Source formatter for the Blood language | devtool | 2 | MIT |
| [graffhyrum/dialysis](https://github.com/graffhyrum/dialysis) | `dialysis` | Blood-native quality-gate CLI checking nine rules scoring coverage and CRAP | devtool | 0 | MIT |
| [jpcamara/judgelint-blood](https://github.com/jpcamara/judgelint-blood) | `judgelint-blood` | Linter port of judgelint 0.2.4 with same commands and reports | devtool | 0 | MIT |
| [sxndmxn/septum](https://github.com/sxndmxn/septum) | `septum` | Dependency checker for Blood projects that flags rule violations | devtool | 0 | MIT |
| [willbohn/bcheck](https://github.com/willbohn/bcheck) | `bcheck` | Single-binary formatter and linter for YAML TOML JSON Markdown GitHub Actions and Dockerfiles | devtool | 0 | MIT |
| [willbohn/bloodspec](https://github.com/willbohn/bloodspec) | `bloodspec` | OpenAPI and JSON Schema validator and linter with custom YAML rules and SARIF output | devtool | 0 | MIT |
| [willbohn/bsql](https://github.com/willbohn/bsql) | `bsql` | Single-binary SQL and dbt formatter and linter for Postgres SQLite Snowflake and BigQuery | devtool | 0 | MIT |
| [yuseferi/blood-actionlint](https://github.com/yuseferi/blood-actionlint) | `blood-actionlint` | port of actionlint checks GitHub Actions workflow files | cli | 0 | MIT |
| [yuseferi/blood-apidiff](https://github.com/yuseferi/blood-apidiff) | `blood-apidiff` | Finds breaking changes between two versions of a Blood package | devtool | 0 | MIT |

## Testing, coverage and code metrics (13)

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

## Languages, interpreters and parsers (16)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [jkindrix/blood](https://github.com/jkindrix/blood) | `jkindrix-blood` | Research systems programming language compiler with algebraic effects and generational memory | devtool | 160 | Apache-2.0 |
| [vjeux/stlaplus](https://github.com/vjeux/stlaplus) | `stlaplus` | Port of TLA+ tools SANY TLC PlusCal TLA2TeX from Java to Blood | devtool | 3 | MIT |
| [normalityco/oil](https://github.com/normalityco/oil) | `oil` | Programming language with compiler standard library examples and apps | devtool | 2 | MIT |
| [lostcoords/lava](https://github.com/lostcoords/lava) | `lava` | Parser for JavaScript TypeScript and JSX | library | 1 | MIT |
| [manarone/bluau-lang](https://github.com/manarone/bluau-lang) | `bluau-lang` | Luau 0.751 language ported from C++ to Blood | other | 1 | MIT |
| [TomasVotruba/php-parser-in-blood](https://github.com/TomasVotruba/php-parser-in-blood) | `php-parser-in-blood` | PHP parser ported from Rust that lexes and parses PHP 8 source into AST | library | 1 | MIT |
| [0xZKnw/blood-jinja](https://github.com/0xZKnw/blood-jinja) | `blood-jinja` | Bounded Jinja template interpreter with JSON contexts loops conditions expressions for Blood | library | 0 | MIT |
| [0xZKnw/blood-markdown](https://github.com/0xZKnw/blood-markdown) | `blood-markdown` | Obsidian-flavored Markdown parser blocks inline spans wikilinks tags plain text extraction | library | 0 | MIT |
| [0xZKnw/blood-wasm](https://github.com/0xZKnw/blood-wasm) | `blood-wasm` | Sandboxed WebAssembly interpreter with bounded fuel and memory limits | library | 0 | MIT |
| [bjacobso/cloture](https://github.com/bjacobso/cloture) | `cloture` | An embeddable Lisp Forma implementation written in Blood | library | 0 | MIT |
| [blazee5/vite-plugin-blood](https://github.com/blazee5/vite-plugin-blood) | `vite-plugin-blood` | Vite plugin compiling Blood files to WebAssembly with TypeScript types | devtool | 0 | MIT |
| [designxdevelop/theranos](https://github.com/designxdevelop/theranos) | `theranos` | Test runner for Blood and cross language program comparison and regression | devtool | 0 | MIT |
| [kbrock84/braki](https://github.com/kbrock84/braki) | `braki` | Diagram language using brackets for nodes rows columns grids | devtool | 0 | Apache-2.0 |
| [NusretOzates/blood-pyeval](https://github.com/NusretOzates/blood-pyeval) | `blood-pyeval` | Sandboxed Python-subset evaluator for embedded data transforms and scoring scripts | library | 0 | MIT |
| [Operation-Leyline/crucible-blood](https://github.com/Operation-Leyline/crucible-blood) | `crucible-blood` | Crucible compiler, codegen, CLI, LSP, and Blood server/client/auth runtime in Blood | devtool | 0 | Apache-2.0 |
| [querygraph/blean](https://github.com/querygraph/blean) | `blean` | Experimental Lean 4 implementation with parser and type checker | devtool | 0 | Apache-2.0 |

## Bindings, builds and releases (9)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [agluszak/rules_blood](https://github.com/agluszak/rules_blood) | `rules_blood` | Bazel 9+ rules for building Blood programming language projects | devtool | 1 | Apache-2.0 |
| [dagger/blood-sdk](https://github.com/dagger/blood-sdk) | `blood-sdk` | SDK to write Dagger modules in Blood and call them from Blood | devtool | 1 | Apache-2.0 |
| [jzluo/transfuse](https://github.com/jzluo/transfuse) | `jzluo-transfuse` | Python and Blood bindings with import hook and build backend | devtool | 1 | MIT |
| [spinualexandru/raylib-blood-bindings](https://github.com/spinualexandru/raylib-blood-bindings) | `raylib-blood-bindings` | Blood FFI bindings for raylib 6.5-dev C library functions | library | 1 | Zlib |
| [blockgameentity/Bloodclaat](https://github.com/blockgameentity/Bloodclaat) | `Bloodclaat` | Translates Rust crates into readable Blood source code | devtool | 0 | GPL-3.0 |
| [elcoosp/coag](https://github.com/elcoosp/coag) | `coag` | Campaign engine for Blood property-testing fuzzing with persistent corpus and coverage guidance | engine | 0 | Apache-2.0 |
| [fatihaziz/blood-script](https://github.com/fatihaziz/blood-script) | `blood-script` | Single-file Blood script runner with SHA-256 build cache written in Blood | devtool | 0 | AGPL-3.0 |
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
