"""Publish the HCRIS field dictionary as data.

Writes ``web/data/hcris_dictionary_2552-10.json``: one object per variable, in
the order of the YAML, with the worksheet, line and column it is read from. The
keys are the fields of ``hcris.dictionary.Variable``, so a field added there is
exported without a change here.

Line and column codes are the zero-padded strings CMS uses in its files. A
variable with ``line_num_end`` is the ``aggregation`` of every line from
``line_num`` to ``line_num_end``, not the first line alone, and
``wksht_cd_aliases`` lists other worksheet codes the same cell is filed under.

Re-run after editing ``packages/hcris/src/hcris/dictionaries/2552-10.yaml``.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from hcris import load_dictionary

FORM = "2552-10"
OUT = Path(f"web/data/hcris_dictionary_{FORM}.json")


def render() -> str:
    rows = [asdict(v) for v in load_dictionary(FORM)]
    return json.dumps(rows, indent=2, ensure_ascii=False) + "\n"


def main() -> None:
    text = render()
    OUT.write_text(text, encoding="utf-8")
    print(f"  → {OUT} ({len(json.loads(text))} variables, {OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
