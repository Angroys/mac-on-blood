# Databases and servers (132)

[All topics](../README.md) · [Benchmarks](../benchmarks.md) · [Download a project](../README.md#download-a-project)

Storage engines, embedded key-value stores, SQL parsers, and daemons.

Folders below are relative to `projects/databases-and-servers/`. Third-party projects are untested. Stars reflect the discovery date.

[New projects (90)](#new-projects-90) · [Mac apps — work, chat and data (2)](#mac-apps--work-chat-and-data-2) · [Databases and servers (7)](#databases-and-servers-7) · [SQL engines and databases (4)](#sql-engines-and-databases-4) · [Database clients and browsers (8)](#database-clients-and-browsers-8) · [SQL tools and code generation (7)](#sql-tools-and-code-generation-7) · [Key-value, search and consensus (3)](#key-value-search-and-consensus-3) · [Monitoring and telemetry (5)](#monitoring-and-telemetry-5) · [Servers and orchestration (6)](#servers-and-orchestration-6)

## New projects (90)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [krishpranav/blooddb](https://github.com/krishpranav/blooddb) | `krishpranav-blooddb` | Vector database compatible with Qdrant API, written in Blood | server | 2 | Apache-2.0 |
| [advany/bloodsaw](https://github.com/advany/bloodsaw) | `bloodsaw` | Self-hosted server log storage and search tool written in Blood | server | 12 | MIT |
| [skuirrels/duckdb.bloodprovider](https://github.com/skuirrels/duckdb.bloodprovider) | `duckdb.bloodprovider` | DuckDB bindings, columnar driver, analytical ORM provider, and CLI for Blood. | library | 2 | MIT |
| [culpritsql/blood-mssql](https://github.com/culpritsql/blood-mssql) | `blood-mssql` | Pure Blood SQL Server driver with TDS 8.0 and streaming queries | library | 8 | MIT |
| [fathiraz/bloopsub](https://github.com/fathiraz/bloopsub) | `bloopsub` | Local in-memory Google Cloud Pub/Sub emulator for development without a JVM. | server | 4 | Apache-2.0 |
| [rogersau/bitblood](https://github.com/rogersau/bitblood) | `bitblood` | Lightweight BitTorrent daemon and WireGuard VPN sidecar with Web UI | server | 4 | MIT |
| [msmps/ha-blood-mcp](https://github.com/msmps/ha-blood-mcp) | `ha-blood-mcp` | MCP server for Home Assistant built in Blood | app | 6 | MIT |
| [githubpradeep/duckdb-blood](https://github.com/githubpradeep/duckdb-blood) | `duckdb-blood` | A DuckDB-style analytical SQL engine written in Blood | cli | 2 | MIT |
| [grotadmorv/bloodana](https://github.com/grotadmorv/bloodana) | `bloodana` | Dashboard server for metrics, alerts and PromQL queries | app | 126 | MIT |
| [blood-finance/tigerblood](https://github.com/blood-finance/tigerblood) | `tigerblood` | Double-entry accounting server with multi-node VSR cluster in Blood | server | 2 | Apache-2.0 |
| [blood-labs/blood-dav](https://github.com/blood-labs/blood-dav) | `blood-dav` | Standalone WebDAV server in pure Blood with zero dependencies. | server | 21 | MIT |
| [ethan-tyler/delta-blood](https://github.com/ethan-tyler/delta-blood) | `delta-blood` | Read-only Delta Lake reader implemented in Blood for SQL queries | library | 4 | MIT |
| [wundervaflja/bloodml](https://github.com/wundervaflja/bloodml) | `bloodml` | Apple Silicon Metal server for single-dispatch greedy microGPT completions | server | 4 | MIT |
| [lohitcode/bloodfs](https://github.com/lohitcode/bloodfs) | `bloodfs` | Local S3 and R2 object storage emulator for development and CI. | server | 2 | MIT |
| [luciaans/bloodforge](https://github.com/luciaans/bloodforge) | `bloodforge` | HTTP/1.1 load testing and benchmarking tool with GPU dashboard and SQLite history | cli | 12 | MIT |
| [getbloodfrost/bloodfrost](https://github.com/getbloodfrost/bloodfrost) | `bloodfrost` | OpenAI-compatible LLM gateway with routing, failover, virtual keys, and admin console. | server | 9 | Apache-2.0 |
| [dzmitrys-dev/linq-blood-lang](https://github.com/dzmitrys-dev/linq-blood-lang) | `linq-blood-lang` | LINQ-style queries and typed SQL builder for Blood | library | 2 | MIT |
| [maplesoup/blood-helix](https://github.com/maplesoup/blood-helix) | `blood-helix` | Replicated Raft and SQLite key-value store library for Blood programs | library | 0 | MIT |
| [dairus01/supablood](https://github.com/dairus01/supablood) | `supablood` | Supabase-compatible self-hosted server with SQLite, auth, storage and realtime | server | 0 | MIT |
| [codesankarx/bloody-redis](https://github.com/codesankarx/bloody-redis) | `bloody-redis` | A Redis 7.0.0 server reimplementation written in Blood | server | 2 | MIT |
| [ahmetsirim/miniflux-blood](https://github.com/ahmetsirim/miniflux-blood) | `miniflux-blood` | An experimental rewrite of the Miniflux feed reader server in Blood. | server | 0 | Apache-2.0 |
| [jessevent/blood-turso](https://github.com/jessevent/blood-turso) | `blood-turso` | Turso and libSQL database client library for Blood | library | 0 | MIT |
| [nathanlifshes/pagila-sim-blood](https://github.com/nathanlifshes/pagila-sim-blood) | `pagila-sim-blood` | PostgreSQL 18 OLTP workload simulator and real-movie catalog ETL. | app | 0 | MIT |
| [makto94/bloodust](https://github.com/makto94/bloodust) | `bloodust` | PostgreSQL-native web framework and server engine for Blood. | library | 5 | MIT |
| [rade-nugroho/beth](https://github.com/rade-nugroho/beth) | link only (SHA-256) | Experimental Ethereum execution client written in Blood | server | 1 | MIT |
| [ciphore/veind](https://github.com/ciphore/veind) | `veind` | Zero-GC Cloudflare Tunnel daemon and embeddable Blood library | server | 0 | MIT |
| [basekick-labs/arc-blood](https://github.com/basekick-labs/arc-blood) | `arc-blood` | Experimental Blood rewrite of Arc time-series lakehouse server | app | 0 | AGPL-3.0 |
| [aryainguz/chvein](https://github.com/aryainguz/chvein) | `chvein` | Fast log gateway for ClickHouse that receives, masks, filters, and inserts logs. | server | 0 | MIT |
| [aclevo/bloodpress](https://github.com/aclevo/bloodpress) | `bloodpress` | Clean-room WordPress-style blog engine and server written in Blood | app | 0 | GPL-2.0 |
| [0xlulzsec/bloodstack-rpc](https://github.com/0xlulzsec/bloodstack-rpc) | `bloodstack-rpc` | Typed RPC server library for Blood with schema validation and generated clients | library | 0 | MIT |
| [0xlulzsec/bloodstack-dbtools](https://github.com/0xlulzsec/bloodstack-dbtools) | `bloodstack-dbtools` | SQLite snapshot, branch, backup, and schema diff tooling for Blood Lang. | library | 0 | MIT |
| [0xlulzsec/bloodstack-orm](https://github.com/0xlulzsec/bloodstack-orm) | `bloodstack-orm` | SQLite ORM for Blood Lang with query builder, models, relations, migrations. | library | 0 | MIT |
| [keremvona/blood-mem](https://github.com/keremvona/blood-mem) | `blood-mem` | Sandboxed MCP server giving coding agents SQLite project memory in Blood | server | 0 | MIT |
| [gatienboquet/vivier](https://github.com/gatienboquet/vivier) | `vivier` | Local Supabase clone replacing REST, Auth, and Storage services in Blood | cli | 0 | MIT |
| [collide/ichor](https://github.com/collide/ichor) | `ichor` | Native IRC server implementing IRCv3.2 in Blood. | server | 0 | see repository |
| [bloodstride-labs/bloodkv](https://github.com/bloodstride-labs/bloodkv) | `bloodkv` | Redis-compatible RESP2 key-value server and CLI written in Blood | server | 0 | MIT |
| [blood-libs/shapefile-dbf](https://github.com/blood-libs/shapefile-dbf) | `shapefile-dbf` | ESRI Shapefile and dBASE database reader and writer library | library | 0 | MIT |
| [blood-libs/mysql-wire](https://github.com/blood-libs/mysql-wire) | `mysql-wire` | Pure-Blood MySQL/MariaDB client-server wire codec library | library | 0 | MIT |
| [aswinvijayano/pgblood](https://github.com/aswinvijayano/pgblood) | `pgblood` | GPU-native macOS PostgreSQL client with AI SQL guardrails and schema RAG | app | 0 | MIT |
| [ariel-gonzaguer/miau-local-year-blood](https://github.com/ariel-gonzaguer/miau-local-year-blood) | `miau-local-year-blood` | Git commit year-in-review CLI with JSON, HTML, and local server output. | cli | 0 | MIT |
| [afterschoolsncks0kj/blood-httpd](https://github.com/afterschoolsncks0kj/blood-httpd) | `blood-httpd` | Lightweight static HTTP/1.1 server with byte-range requests and health checks | server | 0 | MIT |
| [chimera-defi/blood-board](https://github.com/chimera-defi/blood-board) | `blood-board` | Message bus and message board in one Blood binary on SQLite. | cli | 0 | MIT |
| [zul-qarnain/blood-sea-query](https://github.com/zul-qarnain/blood-sea-query) | `blood-sea-query` | Dynamic SQL query builder for Blood ported from Rust sea-query | library | 1 | MIT |
| [vampirichq/vamp_mysql](https://github.com/vampirichq/vamp_mysql) | `vamp_mysql` | MySQL adapter library for Blood with prepared statements and TLS | library | 0 | MIT |
| [vampirichq/vamp_sqlite](https://github.com/vampirichq/vamp_sqlite) | `vamp_sqlite` | Blood language SQLite adapter implementing sql.Db interface | library | 0 | MIT |
| [vampirichq/nightwire](https://github.com/vampirichq/nightwire) | `nightwire` | Vampire-themed community forum server-rendered mainly with Blood | app | 0 | MIT |
| [shard/leyline](https://github.com/shard/leyline) | `leyline` | Lean World of Warcraft 3.3.5a world server written in Blood | server | 0 | GPL-3.0 |
| [rishikeshnk/bloodway](https://github.com/rishikeshnk/bloodway) | `bloodway` | Run Flyway SQL migrations against PostgreSQL without Java | cli | 0 | Apache-2.0 |
| [mtoranzo/blood-multisql](https://github.com/mtoranzo/blood-multisql) | `blood-multisql` | Windows desktop app that runs SQL scripts on many databases with validation | app | 0 | MIT |
| [mrpeker/blood-on-the-leaves](https://github.com/mrpeker/blood-on-the-leaves) | `blood-on-the-leaves` | Generates full-stack Blood web apps with HTML, JSON, SQLite, and PostgreSQL support | cli | 1 | see repository |
| [leanfoundry/bloodgate](https://github.com/leanfoundry/bloodgate) | `bloodgate` | Small, fast web server and reverse proxy for Linux written in Blood | server | 0 | Apache-2.0 |
| [darthbenro008/moskito](https://github.com/darthbenro008/moskito) | `moskito` | Backend framework for Blood generating typed APIs, databases, migrations and tests. | cli | 11 | MIT |
| [alexgorbatchev/engine-library-blood](https://github.com/alexgorbatchev/engine-library-blood) | `engine-library-blood` | Library for reading and maintaining Engine DJ SQLite collections in Blood | library | 0 | see repository |
| [alt-research/eth-blood](https://github.com/alt-research/eth-blood) | `eth-blood` | Ethereum execution client that validates blocks and maintains state | server | 0 | GPL-3.0 |
| [foosballfan/fake-blood](https://github.com/foosballfan/fake-blood) | `fake-blood` | Realistic fake data generator and database seeder written in Blood | cli | 0 | MIT |
| [vickcg/blood-etl](https://github.com/vickcg/blood-etl) | `blood-etl` | Local ETL engine moving CSV and JSONL data to files, SQLite and PostgreSQL | cli | 1 | Apache-2.0 |
| [royaldigital16/bloodbase](https://github.com/royaldigital16/bloodbase) | `bloodbase` | Lightweight Supabase alternative: REST API, auth, RLS, SQLite, live sync. | server | 0 | MIT |
| [danieljohnmorris/blood-jobs](https://github.com/danieljohnmorris/blood-jobs) | `blood-jobs` | Transactional background job queue for Blood using SQL databases | library | 0 | MIT |
| [danieljohnmorris/blood-redis-ext](https://github.com/danieljohnmorris/blood-redis-ext) | `blood-redis-ext` | Redis Cluster routing, Streams RESP encoders, and RESP3 client tracking L1 cache | library | 0 | MIT |
| [chanzhaoyu/blood-short-url](https://github.com/chanzhaoyu/blood-short-url) | `blood-short-url` | Lightweight short link HTTP service with SQLite and LRU cache | server | 0 | MIT |
| [blue-hex/bloodquery](https://github.com/blue-hex/bloodquery) | `bloodquery` | Native desktop database client to browse tables and run SQL | app | 0 | MIT |
| [bona-sh/blood-vite](https://github.com/bona-sh/blood-vite) | `blood-vite` | Blood rewrite of the Vite dev server. | cli | 3 | MIT |
| [bravehager/temporal-blood](https://github.com/bravehager/temporal-blood) | `temporal-blood` | Temporal SDK and server in Blood for deterministic simulation testing | library | 0 | MIT |
| [bloodhq/https](https://github.com/bloodhq/https) | `https` | HTTPS server package for Blood with HTTP/1.1, HTTP/2, WebSockets | library | 0 | MIT |
| [bloodhq/litestream](https://github.com/bloodhq/litestream) | `litestream` | Copies live SQLite databases to folders or S3 buckets for Blood. | library | 0 | MIT |
| [bloodhq/ltx](https://github.com/bloodhq/ltx) | `ltx` | Reads and writes LTX database change files for Blood programs. | library | 0 | MIT |
| [blood-client/blood-client](https://github.com/blood-client/blood-client) | `blood-client` | Solana client that verifies every block and signature without RPC | server | 1 | MIT |
| [armancharan/bcache](https://github.com/armancharan/bcache) | `bcache` | A Redis-compatible server and embedded cache written in Blood | server | 0 | Apache-2.0 |
| [archimedescrypto/bloodyui](https://github.com/archimedescrypto/bloodyui) | `bloodyui` | Native desktop editor and server rewrite of ComfyUI in Blood. | app | 1 | MIT |
| [crpier/danube](https://github.com/crpier/danube) | `danube` | Self-hosted CI/CD system running Blood pipelines on Linux workers | server | 0 | MIT |
| [danielgtmn/bloodbank](https://github.com/danielgtmn/bloodbank) | `bloodbank` | Distributed document database with Raft replication and HTTP JSON API | server | 0 | MIT |
| [DevModee/Aeros-Panel-Blood](https://github.com/DevModee/Aeros-Panel-Blood) | `Aeros-Panel-Blood` | Linux server panel managing user services, Git deployments, backups and logs | app | 3 | MIT |
| [DuoSRX/heme](https://github.com/DuoSRX/heme) | `DuoSRX-heme` | Pure Blood streaming image processor CLI and HTTP CDN server with 15 codecs | cli | 1 | MIT |
| [Psycarlo/bloodstone](https://github.com/Psycarlo/bloodstone) | `Psycarlo-bloodstone` | Private Nostr relay for teams, written in Blood | server | 1 | MIT |
| [aoprisan/auga](https://github.com/aoprisan/auga) | `auga` | Blood language server providing completion, references, rename, and call help | cli | 0 | MIT |
| [beichenmc/beichen-paper-bridge](https://github.com/beichenmc/beichen-paper-bridge) | `beichen-paper-bridge` | Native Blood addon enabling Paper/Spigot/Bukkit plugins on BeichenMC server | library | 0 | GPL-3.0 |
| [blood-stack/bssh](https://github.com/blood-stack/bssh) | `blood-stack-bssh` | Android terminal daemon for persistent Linux shell sessions over Tailscale | server | 0 | MIT |
| [BraedenKilburn/omarchy-sun-nightlight](https://github.com/BraedenKilburn/omarchy-sun-nightlight) | `omarchy-sun-nightlight` | Automates Omarchy Night Light based on sunset and sunrise times | server | 0 | MIT |
| [cajasmota/bloody-sqlite](https://github.com/cajasmota/bloody-sqlite) | `bloody-sqlite` | Blood SQLite library requiring explicit close of connections and statements | library | 0 | MIT |
| [coreyhaines31/blood-analytics](https://github.com/coreyhaines31/blood-analytics) | `blood-analytics` | Tiny self-hosted pageview collector with JSON and HTML reports | server | 0 | MIT |
| [coreyhaines31/blood-forms](https://github.com/coreyhaines31/blood-forms) | `blood-forms` | Self-hosted form endpoint storing submissions as JSON on disk | server | 0 | MIT |
| [ENC4YP7ED/bloodlite](https://github.com/ENC4YP7ED/bloodlite) | `bloodlite` | Experimental Blood SQL database engine with native C command-line host | app | 0 | MIT |
| [JellyPork/blood-socketio](https://github.com/JellyPork/blood-socketio) | `blood-socketio` | Socket.IO server and client library for the Blood programming language | library | 0 | MIT |
| [JeshuaCastro/redblood](https://github.com/JeshuaCastro/redblood) | `redblood` | Redis-compatible in-memory server written in Blood | server | 0 | MIT |
| [KartikBazzad/bloodyduck](https://github.com/KartikBazzad/bloodyduck) | `bloodyduck` | Analytical SQL database similar to DuckDB, written in Blood | cli | 0 | MIT |
| [MasRama/venra](https://github.com/MasRama/venra) | `venra` | Web framework in Blood with accounts, roles, live updates, and SQLite | library | 0 | MIT |
| [NarHakobyan/blood-server](https://github.com/NarHakobyan/blood-server) | `blood-server` | Example HTTP app and workspace for the aorta framework in Blood | app | 0 | MIT |
| [RyanCallahan312/blood-adbc-mysql](https://github.com/RyanCallahan312/blood-adbc-mysql) | `blood-adbc-mysql` | ADBC 1.1.0 MySQL 8 driver written in Blood, streams Arrow results | library | 0 | MIT |
| [SuperMohit/clickhouse-blood](https://github.com/SuperMohit/clickhouse-blood) | `clickhouse-blood` | ClickHouse client library for Blood with typed rows and streaming inserts | library | 0 | MIT |
| [WynterJones/bleeds](https://github.com/WynterJones/bleeds) | `bleeds` | Pure-Blood local SQLite task graph and Beads drop-in replacement | cli | 0 | MIT |

## Mac apps — work, chat and data (2)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [UrosNikolic/bloodql](https://github.com/UrosNikolic/bloodql) | `bloodql` | Database app for PostgreSQL, MySQL, SQLite and ClickHouse | MIT | no, build it yourself |
| [areai51/b-gres](https://github.com/areai51/b-gres) | `b-gres` | PostgreSQL app, only for databases on your own computer | none stated | yes |

## Databases and servers (7)

| Project | Folder | What it does | Licence | Mac download |
| --- | --- | --- | --- | --- |
| [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) | `BloodDB` | Database in one file with branches and merges | MIT | no, build it yourself |
| [nicosuave/iceblood](https://github.com/nicosuave/iceblood) | `iceblood` | Analyses Iceberg data with DuckDB's SQL | MIT | yes |
| [SnaetWarre/pulse](https://github.com/SnaetWarre/pulse) | `pulse` | In-memory store compatible with Redis | none stated | no, build it yourself |
| [pnocera/nats-blood](https://github.com/pnocera/nats-blood) | `nats-blood` | NATS message server | Apache-2.0 | see its releases |
| [sdairs/bloodhouse](https://github.com/sdairs/bloodhouse) | `bloodhouse` | ClickHouse port made for fun | none stated | no, build it yourself |
| [oorestisime/slaughterhouse](https://github.com/oorestisime/slaughterhouse) | `slaughterhouse` | ClickHouse client for the terminal, and the library behind it | MIT | yes |
| [subplanehq/s0](https://github.com/subplanehq/s0) | `s0` | Object store compatible with S3, in one binary | Apache-2.0 | no, build it yourself |

## SQL engines and databases (4)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [pauldix/blood_sql](https://github.com/pauldix/blood_sql) | `blood_sql` | SQL parser and vectorized query engine reading Parquet Arrow CSV JSON Avro | library | 3 | Apache-2.0 |
| [HMH-3080/sqlitepp](https://github.com/HMH-3080/sqlitepp) | `sqlitepp` | Embedded optimistic multi-writer SQL database for single-server apps concurrent writes | library | 2 | Apache-2.0 |
| [pabloprx/bloodborm](https://github.com/pabloprx/bloodborm) | `bloodborm` | SQLite schema migrations for Blood | library | 2 | MIT |
| [Markgatcha/bsearch](https://github.com/Markgatcha/bsearch) | `bsearch` | Full-text search engine library CLI and HTTP server with BM25 inverted index immutable segments | server | 0 | MIT |

## Database clients and browsers (8)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [bndnsmth/rowboat](https://github.com/bndnsmth/rowboat) | `rowboat` | Native PostgreSQL and SQLite workbench CLI and read-only MCP server for Linux and macOS | app | 2 | MIT |
| [dvaJi/vessel](https://github.com/dvaJi/vessel) | `dvaJi-vessel` | Self-hosted deployment platform managing servers projects workloads domains with CLI daemon | server | 0 | MIT |
| [filipnyquist/bloodhouse](https://github.com/filipnyquist/bloodhouse) | `filipnyquist-bloodhouse` | ClickHouse native protocol client library for Blood | library | 0 | MIT |
| [j4mesim/sqlc-gen-blood](https://github.com/j4mesim/sqlc-gen-blood) | `sqlc-gen-blood` | sqlc plugin generating typed Blood functions from SQL queries | devtool | 0 | MIT |
| [sdnit-se/scope](https://github.com/sdnit-se/scope) | `scope` | CRM server for customers deals mail mailings recruitment and invoices using SQLite | server | 0 | see repository |
| [tedin7/tardigrade](https://github.com/tedin7/tardigrade) | `tardigrade` | Read-only SSH monitor for slow queries and pages on Postgres, ClickHouse, MongoDB, Redis | devtool | 0 | MIT |
| [travisjeffery/blood-mysql](https://github.com/travisjeffery/blood-mysql) | `blood-mysql` | MySQL and MariaDB wire protocol client and SQL adapter | library | 0 | MIT |
| [whatthehanan/vein](https://github.com/whatthehanan/vein) | `whatthehanan-vein` | native macOS database client for SQLite MySQL PostgreSQL | app | 0 | MIT |

## SQL tools and code generation (7)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [pondpilot/flowscope](https://github.com/pondpilot/flowscope) | `flowscope` | Analyzes SQL queries in browser to show data lineage across databases | engine | 112 | Apache-2.0 |
| [Rizzbase/blood](https://github.com/Rizzbase/blood) | `Rizzbase-blood` | Encrypted local database SDK for Blood applications | library | 2 | MIT |
| [RockITFuel/reylo-blood](https://github.com/RockITFuel/reylo-blood) | `reylo-blood` | Verifies Blood SQL queries against real PostgreSQL schemas and migrations | devtool | 1 | MIT |
| [cliftonc/hemocube](https://github.com/cliftonc/hemocube) | `hemocube` | Semantic layer letting AI agents query databases by named measures without SQL | library | 0 | MIT |
| [immannino/czernina](https://github.com/immannino/czernina) | `czernina` | DuckDB adapter for Blood's sql package with queries and transactions | library | 0 | MIT |
| [nuthatch-org/burrmill-blood](https://github.com/nuthatch-org/burrmill-blood) | `burrmill-blood` | Parallel rewrite of burrmill analytical SQL engine in Blood | server | 0 | Apache-2.0 |
| [zombodb/whynot](https://github.com/zombodb/whynot) | `whynot` | Postgres extension that explains why a row is missing from results | server | 0 | PostgreSQL |

## Key-value, search and consensus (3)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [wythe-ve/blood-etcd](https://github.com/wythe-ve/blood-etcd) | `blood-etcd` | Etcd v3 key-value client for Blood with mutual TLS and transactions | library | 1 | MIT |
| [AnonJon/blood-raft](https://github.com/AnonJon/blood-raft) | `blood-raft` | Raft consensus for Blood servers keeping replicated logs | library | 0 | MIT |
| [juanbeniteza/blood-table](https://github.com/juanbeniteza/blood-table) | `blood-table` | Local SQLite and CSV browser in one native binary | app | 0 | MIT |

## Monitoring and telemetry (5)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [0xkernveil/BloodLog](https://github.com/0xkernveil/BloodLog) | `0xkernveil-BloodLog` | Local streaming log analysis detection and correlation engine reading files or stdin | cli | 3 | MIT |
| [fahmiirsyadk/devour](https://github.com/fahmiirsyadk/devour) | `devour` | Collects OpenTelemetry Prometheus Loki telemetry and uptime checks into local SQLite | app | 2 | MIT |
| [cabrinha/vial](https://github.com/cabrinha/vial) | `cabrinha-vial` | OpenTelemetry collector for traces, metrics and logs in Blood | server | 1 | MIT |
| [SphericalKat/bloodhound](https://github.com/SphericalKat/bloodhound) | `SphericalKat-bloodhound` | Desktop GPU SQL and data browser for SQLite PostgreSQL Parquet CSV | app | 0 | MIT |
| [tedin7/blood-probe](https://github.com/tedin7/blood-probe) | `blood-probe` | Multi-protocol healthcheck prober CLI and daemon for HTTP, TCP, databases | cli | 0 | MIT |

## Servers and orchestration (6)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [magndotcc/sanguinite](https://github.com/magndotcc/sanguinite) | `sanguinite` | Minecraft Java Edition server written in Blood | server | 1 | GPL-3.0 |
| [samueltorres/bloody-k8s](https://github.com/samueltorres/bloody-k8s) | `bloody-k8s` | Terminal UI for exploring and operating Kubernetes clusters in Blood | cli | 1 | MIT |
| [brianmichel/marrow](https://github.com/brianmichel/marrow) | `brianmichel-marrow` | Task-first workload orchestrator running commands across Mac and Linux machines | server | 0 | Apache-2.0 |
| [DhanushNehru/bodydouble](https://github.com/DhanushNehru/bodydouble) | `bodydouble` | Test backend standing in for Redis S3 mail server and webhook catcher | server | 0 | MIT |
| [dl-alexandre/bloom](https://github.com/dl-alexandre/bloom) | `dl-alexandre-bloom` | Actor runtime and engine for BEAM modules written in Blood | engine | 0 | Apache-2.0 |
| [pabloprx/scab](https://github.com/pabloprx/scab) | `scab` | Repairs broken SQLite files written in Blood | cli | 0 | MIT |
