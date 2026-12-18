"""Write the judged entry text: a Node.js CSV-dedupe program (main.mjs)."""

import os

ENTRY = r"""// CSV dedupe: header once, first occurrence of each row kept, in order.
import { readFileSync, writeFileSync, readdirSync } from "node:fs";

const id = readdirSync("/input").find((f) => f.endsWith(".in")).slice(0, -3);
const lines = readFileSync(`/input/${id}.in`, "utf8").split("\n");
if (lines.at(-1) === "") lines.pop(); // ignore a single trailing empty line

const seen = new Set();
const out = lines.length ? [lines[0]] : []; // header, unchanged, never deduped
for (let i = 1; i < lines.length; i++) {
  const row = lines[i]; // rows compared as whole lines, exactly
  const before = seen.size;
  seen.add(row); // one hash lookup: size grows only for a first occurrence
  if (seen.size !== before) out.push(row);
}
// One join, one write; every output line ends in a newline.
writeFileSync(`/output/${id}.out`, out.length ? out.join("\n") + "\n" : "");
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
