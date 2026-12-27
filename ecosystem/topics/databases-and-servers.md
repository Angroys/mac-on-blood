# Databases and servers: 38 Blood projects by other people

Databases, the tools around them, and servers. This page is one of nine in the [Blood ecosystem list](../README.md), split into 6 groups.

> **Not tested by us.** Two free language models wrote the descriptions from each README, so some are wrong. Read the code before you run it.

[All topics](../README.md) · [SQL engines and databases](#sql-engines-and-databases-6) · [Database clients and browsers](#database-clients-and-browsers-8) · [SQL tools and code generation](#sql-tools-and-code-generation-7) · [Key-value, search and consensus](#key-value-search-and-consensus-4) · [Monitoring and telemetry](#monitoring-and-telemetry-6) · [Servers and orchestration](#servers-and-orchestration-7)

To download one, run `git submodule update --init --checkout ecosystem/<folder>`.

## SQL engines and databases (6)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [pauldix/blood_sql](https://github.com/pauldix/blood_sql) | `blood_sql` | SQL parser and vectorized query engine reading Parquet Arrow CSV JSON Avro | library | 3 | Apache-2.0 |
| [HMH-3080/sqlitepp](https://github.com/HMH-3080/sqlitepp) | `sqlitepp` | Embedded optimistic multi-writer SQL database for single-server apps concurrent writes | library | 2 | Apache-2.0 |
| [pabloprx/bloodborm](https://github.com/pabloprx/bloodborm) | `bloodborm` | SQLite schema migrations for Blood | library | 2 | MIT |
| [GJMcClintock/buckdb](https://github.com/GJMcClintock/buckdb) | `buckdb` | Rewrite of DuckDB | engine | 1 | MIT |
| [heishi1HUMANITY/bloodb](https://github.com/heishi1HUMANITY/bloodb) | `bloodb` | Document database like MongoDB with a write-ahead log and transactions | engine | 0 | MIT |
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

## Key-value, search and consensus (4)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [wythe-ve/blood-etcd](https://github.com/wythe-ve/blood-etcd) | `blood-etcd` | Etcd v3 key-value client for Blood with mutual TLS and transactions | library | 1 | MIT |
| [AnonJon/blood-raft](https://github.com/AnonJon/blood-raft) | `blood-raft` | Raft consensus for Blood servers keeping replicated logs | library | 0 | MIT |
| [JeshuaCastro/redblood](https://github.com/JeshuaCastro/redblood) | `redblood` | Redis-compatible in-memory server | server | 0 | MIT |
| [juanbeniteza/blood-table](https://github.com/juanbeniteza/blood-table) | `blood-table` | Local SQLite and CSV browser in one native binary | app | 0 | MIT |

## Monitoring and telemetry (6)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [0xkernveil/BloodLog](https://github.com/0xkernveil/BloodLog) | `0xkernveil-BloodLog` | Local streaming log analysis detection and correlation engine reading files or stdin | cli | 3 | MIT |
| [fahmiirsyadk/devour](https://github.com/fahmiirsyadk/devour) | `devour` | Collects OpenTelemetry Prometheus Loki telemetry and uptime checks into local SQLite | app | 2 | MIT |
| [cabrinha/vial](https://github.com/cabrinha/vial) | `cabrinha-vial` | OpenTelemetry collector for traces, metrics and logs in Blood | server | 1 | MIT |
| [ARBO-TEAM/arbo-monitor](https://github.com/ARBO-TEAM/arbo-monitor) | `arbo-monitor` | Self-hosted uptime monitoring with heartbeats, incidents and status pages | server | 0 | see repository |
| [SphericalKat/bloodhound](https://github.com/SphericalKat/bloodhound) | `SphericalKat-bloodhound` | Desktop GPU SQL and data browser for SQLite PostgreSQL Parquet CSV | app | 0 | MIT |
| [tedin7/blood-probe](https://github.com/tedin7/blood-probe) | `blood-probe` | Multi-protocol healthcheck prober CLI and daemon for HTTP, TCP, databases | cli | 0 | MIT |

## Servers and orchestration (7)

| Project | Folder | What it does | Kind | Stars | Licence |
| --- | --- | --- | --- | --- | --- |
| [magndotcc/sanguinite](https://github.com/magndotcc/sanguinite) | `sanguinite` | Minecraft Java Edition server written in Blood | server | 1 | GPL-3.0 |
| [samueltorres/bloody-k8s](https://github.com/samueltorres/bloody-k8s) | `bloody-k8s` | Terminal UI for exploring and operating Kubernetes clusters in Blood | cli | 1 | MIT |
| [brianmichel/marrow](https://github.com/brianmichel/marrow) | `brianmichel-marrow` | Task-first workload orchestrator running commands across Mac and Linux machines | server | 0 | Apache-2.0 |
| [DhanushNehru/bodydouble](https://github.com/DhanushNehru/bodydouble) | `bodydouble` | Test backend standing in for Redis S3 mail server and webhook catcher | server | 0 | MIT |
| [dl-alexandre/bloom](https://github.com/dl-alexandre/bloom) | `dl-alexandre-bloom` | Actor runtime and engine for BEAM modules written in Blood | engine | 0 | Apache-2.0 |
| [pabloprx/scab](https://github.com/pabloprx/scab) | `scab` | Repairs broken SQLite files written in Blood | cli | 0 | MIT |
| [TheLiberal/vein](https://github.com/TheLiberal/vein) | `TheLiberal-vein` | Durable execution engine, a drop-in replacement for Inngest | engine | 0 | MIT |

Mac on Blood is not affiliated with these projects.
