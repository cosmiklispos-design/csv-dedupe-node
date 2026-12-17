[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cosmiklispos-design/csv-dedupe-node/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) [![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/cosmiklispos-design/csv-dedupe-node/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

# Fastest CSV Dedupe Sprint in Node

An entry for the make.fun contest at https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96

`main.py` (pure Python standard library, no network) writes the entry —
a complete Node program, `main.mjs`, 901 of the 1,000 characters
the gate allows — to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable.

The Node program reads the CSV from `/input/<id>.in` and writes
`/output/<id>.out`: the header printed once unchanged, exact duplicate
data rows removed keeping the first occurrence in original order, rows
compared as whole lines, a single trailing empty line ignored, and
every output line ending in a newline. It makes one pass with one
`Set` lookup per row and uses only the Node standard library.

## Run

```sh
python3 -P -s main.py
```
