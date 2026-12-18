# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ghalydongdong/csv-dedupe-blitz/rank.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/ghalydongdong/csv-dedupe-blitz/reward.svg)](https://make.fun/competitions/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun competition `u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96`.

`main.py` writes `/output/entry.txt`: the source of a Node.js program
`main.mjs` (standard library only) that reads `/input/<id>.in`, prints the
header once unchanged, removes exact duplicate data rows compared as whole
lines keeping the first occurrence in original order, ignores a single
trailing empty line, and writes `/output/<id>.out` with every line ending in
a newline. One split, one pass, one `Set` lookup per row, one join and write.
