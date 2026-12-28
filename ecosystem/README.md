# The Blood ecosystem (1,141 repositories)

[Mac on Blood](../README.md) · [Search the catalogue](../graph/catalogue.tsv) · [Explore the graph](../graph/README.md)

The December 28, 2026 update adds 283 projects to the original 858. Open a topic to browse all its projects,
or use the New column to jump to the additions.

| Topic | Projects | New |
| --- | ---: | ---: |
| [Command line](topics/command-line/README.md) | 164 | [34](topics/command-line/README.md#new-projects-34) |
| [Apps](topics/apps/README.md) | 153 | [39](topics/apps/README.md#new-projects-39) |
| [Web and network](topics/web-and-network/README.md) | 125 | [24](topics/web-and-network/README.md#new-projects-24) |
| [Databases and servers](topics/databases-and-servers/README.md) | 52 | [19](topics/databases-and-servers/README.md#new-projects-19) |
| [AI and agents](topics/ai-and-agents/README.md) | 82 | [20](topics/ai-and-agents/README.md#new-projects-20) |
| [Graphics, audio and games](topics/graphics-audio-and-games/README.md) | 190 | [53](topics/graphics-audio-and-games/README.md#new-projects-53) |
| [Language tools and compilers](topics/language-tools-and-compilers/README.md) | 72 | [8](topics/language-tools-and-compilers/README.md#new-projects-8) |
| [Systems and hardware](topics/systems-and-hardware/README.md) | 70 | [5](topics/systems-and-hardware/README.md#new-projects-5) |
| [Libraries](topics/libraries/README.md) | 231 | [79](topics/libraries/README.md#new-projects-79) |
| [Other](topics/other/README.md) | 2 | [2](topics/other/README.md#new-projects-2) |
| Total | 1,141 | 283 |

## Download a project

1,138 projects are pinned as Git submodules. 3 use SHA-256 commits and are listed as links because this repository uses SHA-1.
Third-party projects use `update = none`, so cloning recursively skips them. Use the folder shown on the topic page
to fetch a single project.

```sh
git submodule update --init --checkout ecosystem/<folder>
```

## How we select projects

The initial GitHub search found 2,772 candidates. The watcher checks for Blood files, a licence, forks and archives.
For this update, the local Dory model scored the saved evidence. We included projects that scored above 50%,
had a description and passed the additional filters. We held back entries awaiting review, including tutorials,
templates, benchmarks and projects with little Blood code.

The scores are estimates. The summaries are model-assisted and may contain errors. We have not tested these
third-party projects. Check the source and licence before using them.

[Report a missing or incorrect entry](https://github.com/Angroys/mac-on-blood/issues/new/choose)
