// JSON Cleanup Sprint: first record per id wins, sorted by id.
// Node.js 22, standard library only: JSON array in on stdin,
// cleaned JSON array out on stdout.
const fs = require("node:fs");

const input = fs.readFileSync(0, "utf8").trim();
const records = input === "" ? [] : JSON.parse(input);

// One pass: index the first record seen for each id. Later
// duplicates drop out, even when their other fields differ.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Ascending numeric order, negatives included. Comparing with
// > and < stays exact for every safe-integer id, where the
// subtraction a.id - b.id could round at the extremes.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

// Surviving records keep every field exactly as parsed, and
// stdout carries only the resulting JSON array.
process.stdout.write(JSON.stringify(cleaned) + "\n");
