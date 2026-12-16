const assert = require("node:assert/strict");
require("./snapshot.js");
const review = require("./capacity.js");
const q = CP.tests["2021Q2"];
for (const [limit, n, k] of [
  [0, 0, 0],
  [68635, 0, 0],
  [68636, 68636, 931],
  [100000, 68636, 931],
  [150576, 150576, 1004],
  [956195, 956195, 1538],
]) {
  const { selected: r, unused } = review(q, limit, 2, 5);
  assert.deepEqual(
    [r.files, r.hits, r.missed, unused, r.total_cost],
    [n, k, 1538 - k, limit - n, n * 2],
  );
  assert.equal(r.hours, (n * 5) / 60);
}
for (const bad of [
  [-1, 0, 0],
  [1.2, 5, 6],
  [0, -1, 2],
  [0, 0, NaN],
  [1, Infinity, 1],
])
  assert.throws(() => review(q, ...bad));
for (const t of Object.values(CP.tests)) {
  const { selected: r, rows } = review(t, t.updated.n, 0, 0);
  assert.equal(r.coverage, 1);
  assert.equal(r.lift, 1);
  for (const row of rows) {
    const scope = review(t, row.files, 1, 1);
    assert.equal(scope.selected.hits, row.hits);
    assert.equal(scope.selected.files, row.files);
    assert.ok(review(t, row.files - 1, 1, 1).selected.files < row.files);
  }
  const mismatched = structuredClone(t);
  mismatched.bands[0][2]++;
  assert.throws(() => review(mismatched, 100000, 1, 1));
}
assert.equal(review(q, 0, 0, 0).selected.cost_per_hit, null);
assert.equal(
  review(q, 100000, 2, 5).rows[1].marginal_cost_per_hit,
  (81940 * 2) / 73,
);
console.log(
  "PASS capacity boundaries, cost, full coverage, invalid inputs and tampering",
);
