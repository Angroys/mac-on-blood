# Graph and catalogue of every project

All 1,317 projects that this repository lists are in one file and one graph, so you can search them without opening
each page.

[Back to Mac on Blood](../README.md) · [Open the graph](https://angroys.github.io/mac-on-blood/graph.html) · [Apps](../apps/README.md) · [Libraries](../libraries/README.md) · [Ecosystem](../ecosystem/README.md)

## What is here

| File | What it is |
| --- | --- |
| [`catalogue.tsv`](catalogue.tsv) | One row per project: name, area, who built it, topic, group, what it does, licence, original, folder and address |
| [`graph.json`](graph.json) | The same projects as a graph with 1,732 nodes and 2,227 links, in the format of [graphify](https://github.com/safishamsi/graphify) |
| [`../docs/graph.html`](../docs/graph.html) | The graph as a page you can zoom and search |
| [`build.py`](build.py) | Makes all three from the lists in `apps/`, `libraries/` and `ecosystem/` |

The graph links each project to its group, each group to its topic and each topic to its area. A port also links to its
original, and a project by an account with three or more projects links to that account.

## Search the catalogue

No tools needed. This finds every project that has to do with PDF files:

```sh
grep -i pdf graph/catalogue.tsv | cut -f1,4,5,6
```

## Ask the graph

Install graphify with `pip install graphifyy`, then run these from the repository root:

```sh
graphify query "PDF" --graph graph/graph.json
graphify explain "httpie-blood" --graph graph/graph.json
graphify path "httpie-blood" "blood-curl" --graph graph/graph.json --undirected
```

`query` lists the projects that match and what is next to them. `explain` shows one project with its topic and
original. `path` shows how two projects are connected.

## Rebuild

Run this after a list changes:

```sh
python3 graph/build.py
```

The descriptions of the 970 ecosystem projects were written by language models and are not checked. The graph repeats
them as they are.
