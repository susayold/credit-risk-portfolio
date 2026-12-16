"use strict";
function review(test, limit, cost, minutes) {
  if (
    !Number.isSafeInteger(limit) ||
    limit < 0 ||
    ![cost, minutes].every((v) => Number.isFinite(v) && v >= 0 && v <= 1e9)
  )
    throw RangeError("Invalid input");
  const { n, events } = test.updated;
  const ratio = (a, b) => (b ? a / b : null);
  let files = 0,
    hits = 0;
  const rows = test.bands
    .slice()
    .reverse()
    .map(([_, loans, bad], i) => {
      files += loans;
      hits += bad;
      return {
        from_band: 10 - i,
        files,
        hits,
        missed: events - hits,
        non_events: files - hits,
        share: ratio(files, n),
        coverage: ratio(hits, events),
        rate: ratio(hits, files),
        lift: ratio(hits * n, files * events),
        random_hits: (files * events) / n,
        added_files: loans,
        added_hits: bad,
        files_per_extra: ratio(loans, bad),
        marginal_cost_per_hit: ratio(loans * cost, bad),
        hours: (files * minutes) / 60,
        total_cost: files * cost,
        cost_per_hit: ratio(files * cost, hits),
        fits: files <= limit,
      };
    });
  if (files !== n || hits !== events) throw Error("Reconciliation");
  const selected = rows.filter((r) => r.fits).pop() || {
    from_band: null,
    files: 0,
    hits: 0,
    missed: events,
    non_events: 0,
    coverage: events ? 0 : null,
    share: 0,
    rate: null,
    lift: null,
    random_hits: 0,
    total_cost: 0,
    hours: 0,
    cost_per_hit: null,
  };
  return { rows, selected, unused: limit - selected.files };
}
if (typeof module !== "undefined") module.exports = review;
