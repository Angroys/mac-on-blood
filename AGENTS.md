# Rules for agents

## Every ported library is its own repository (must)

This holds for every library ported to Blood, without exception, from the first published version on:

1. The port gets its own public repository, `<name>-blood`, in lower case. If that name is taken by a fuller version, use
   `<name>-port-blood`.
2. The repository stands alone: Blood code, `port.py`, `suite.py`, `run.py`, `mor_ffi.py`, results, license and README. It must build
   and pass its tests from its own folder. [base58-blood](../../../base58-blood) is the model.
3. It has a clear title, honest questions and answers in the README, an about text, topics and the website link.
4. It is linked in this repository as a git submodule, `libraries/<name>-blood`, and has a row on its page in
   `libraries/topics/`. The website, `docs/`, lists it too.
5. Port code is never committed to this repository. A port is not done until steps 1 to 4 are done.

## Never split Python libraries into "libraries" vs "ports" (must)

All Python library repositories rebuilt in Blood — both those packaged for `pip install` and those built from source — are one single category: **Python libraries**.

1. Never present them as two separate top-level categories (such as "11 Python libraries" and "129 ports" or "129 smaller library ports") in `docs/`, `README.md`, `libraries/README.md`, `docs/llms.txt`, `docs/og-image.png`, metadata, JSON-LD, navigation, or filters.
2. Always count and list them together as **Python libraries** (140 today).
3. Packaging or build method (`pip` wheel vs. build from source) is a detail on a Python library, never a separate category called "ports".

Run `scripts/guard.sh` before every commit. It blocks secrets and personal data. Do not bypass it.
