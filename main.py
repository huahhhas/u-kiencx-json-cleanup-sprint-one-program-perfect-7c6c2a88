import os

ENTRY = r"""// JSON cleanup (Node.js 22, stdlib only): keep the first record
// for each id, sort survivors by ascending numeric id.
// One indexing pass plus the sort: O(n log n) time, O(n) space.
const fs = require("node:fs");

// Read stdin to EOF; parse the JSON array (always valid).
const records = JSON.parse(fs.readFileSync(0, "utf8"));

// One pass: keep the first record per id; later duplicates
// are dropped, whatever data they carry.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by id value, so negatives and large safe integers order
// numerically, never as strings. Records keep every field as-is.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly the resulting JSON array on stdout, nothing else.
process.stdout.write(JSON.stringify(cleaned));
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
