"use strict";
const $ = (s) => document.querySelector(s),
  main = $("main"),
  D = CP,
  base = "https://github.com/susayold/credit-risk-portfolio/",
  src = base + "blob/main/creditparam/",
  q2 = "2021Q2",
  q4 = "2021Q4";
let en = new URLSearchParams(location.search).get("lang") === "en",
  v = q2,
  year = "2020Q1",
  limit = 100000,
  cost = 2,
  minutes = 5,
  adjusted = true;
const tr = (a, b) => (en ? b : a),
  fmt = (x, p = 0) =>
    x == null || !Number.isFinite(x)
      ? "—"
      : x.toLocaleString(en ? "en-US" : "vi-VN", {
          minimumFractionDigits: p,
          maximumFractionDigits: p,
        }),
  pct = (x, p = 2) => (x == null ? "—" : fmt(x * 100, p) + "%"),
  signed = (x, p = 0) => (x > 0 ? "+" : "") + fmt(x, p),
  div = (x, y) => (y ? x / y : null);
const names = () => ({
  home: tr("Tổng quan", "Overview"),
  backtest: tr("Kiểm định", "Backtest"),
  calibration: tr("Hiệu chỉnh", "Calibration"),
  review: tr("Rà soát", "Review"),
  validation: tr("Quý mới", "New vintage"),
  losses: tr("Tổn thất", "Loss studies"),
  report: "Power BI",
  proof: tr("Tài liệu", "Evidence"),
});
const panel = (title, body) =>
    '<section class="panel"><h2>' + title + "</h2>" + body + "</section>",
  note = (s, w = false) =>
    '<div class="notice ' + (w ? "warn" : "") + '">' + s + "</div>",
  p = (s) => "<p>" + s + "</p>",
  cap = (s) => '<p class="caption">' + s + "</p>",
  grid = (...a) => '<div class="grid">' + a.join("") + "</div>",
  title = (k, h, s) =>
    '<div><span class="over">' +
    k +
    "</span><h1>" +
    h +
    "</h1>" +
    p(s) +
    "</div>",
  btn = (url, label, cls = "") =>
    '<a class="button ' + cls + '" href="' + url + '">' + label + "</a>",
  actions = (s) => '<div class="actions">' + s + "</div>",
  stats = (...a) =>
    '<div class="stats">' +
    a
      .map(
        ([l, n, s]) =>
          '<div class="stat"><small>' +
          l +
          "</small><b>" +
          n +
          "</b><small>" +
          s +
          "</small></div>",
      )
      .join("") +
    "</div>";
function table(cols, rows, active = -1) {
  return (
    '<div class="table" tabindex="0" role="region" aria-label="' +
    cols[0] +
    '"><table><thead><tr>' +
    cols.map((c) => '<th scope="col">' + c + "</th>").join("") +
    "</tr></thead><tbody>" +
    rows
      .map(
        (r, i) =>
          '<tr class="' +
          (i === active ? "active" : "") +
          '">' +
          r.map((x) => "<td>" + x + "</td>").join("") +
          "</tr>",
      )
      .join("") +
    "</tbody></table></div>"
  );
}
const picks = (k, vals, x) =>
    '<div class="switch">' +
    vals
      .map(
        ([a, b]) =>
          "<button data-" +
          k +
          '="' +
          a +
          '" aria-pressed="' +
          (x === a) +
          '">' +
          b +
          "</button>",
      )
      .join("") +
    "</div>",
  quarter = () =>
    picks(
      "q",
      [
        [q2, "Q2/2021"],
        [q4, "Q4/2021"],
      ],
      v,
    );
const bandLabel = (n) => (n === 10 ? "10" : n ? n + "–10" : "—");
function curve(t, r, dark = false) {
  const ink = dark ? "#e0eaff" : "#46607a",
    green = dark ? "#81ebd3" : "#097064",
    grey = dark ? "#a0b7cf" : "#889fb6",
    x = (n) => 41 + 340 * n,
    y = (n) => 216 - 188 * n;
  const ticks = [0, 0.25, 0.5, 0.75, 1],
    point = (a, b) => x(a) + "," + y(b),
    pts = [point(0, 0), ...t.map((a) => point(a.share, a.coverage))].join(" ");
  return (
    "<figure><h3>" +
    tr("Tỷ lệ D3+ được bao phủ", "Share of D3+ events captured") +
    '</h3><svg aria-hidden="true" viewBox="0 0 405 267">' +
    ticks
      .map(
        (k) =>
          '<path d="M41 ' +
          y(k) +
          'H381" stroke="' +
          grey +
          '" opacity=".27"/><text x="34" y="' +
          (y(k) + 4) +
          '" text-anchor="end" fill="' +
          ink +
          '">' +
          k * 100 +
          '%</text><text x="' +
          x(k) +
          '" y="236" text-anchor="middle" fill="' +
          ink +
          '">' +
          k * 100 +
          "%</text>",
      )
      .join("") +
    '<polygon points="' +
    pts +
    ' 381,216" fill="' +
    green +
    '" opacity=".10"/><path d="M41 216L381 28" stroke="' +
    grey +
    '" stroke-width="2" stroke-dasharray="6 5"/><polyline points="' +
    pts +
    '" fill="none" stroke="' +
    green +
    '" stroke-width="3"/>' +
    t
      .map(
        (a) =>
          '<circle cx="' +
          x(a.share) +
          '" cy="' +
          y(a.coverage) +
          '" r="3.6" fill="' +
          green +
          '"/>',
      )
      .join("") +
    '<path d="M' +
    x(r.share) +
    " 216V" +
    y(r.coverage) +
    '" stroke="#e58a43" stroke-dasharray="4 3"/><circle cx="' +
    x(r.share) +
    '" cy="' +
    y(r.coverage) +
    '" r="6.5" stroke="white" stroke-width="2" fill="#dc6d29"/><text x="211" y="261" text-anchor="middle" fill="' +
    ink +
    '">' +
    tr("Tỷ lệ hồ sơ rà soát", "Share of files reviewed") +
    '</text></svg><div class="legend"><span style="--key:' +
    green +
    '">' +
    tr("Theo điểm", "Score order") +
    '</span><span style="--key:' +
    grey +
    '">' +
    tr("Ngẫu nhiên", "Random") +
    '</span><span style="--key:#e3833a">' +
    pct(r.share) +
    " → " +
    pct(r.coverage) +
    "</span></div></figure>"
  );
}
function home() {
  const t = D.tests[v],
    { rows, selected: r } = review(t, limit, cost, minutes),
    h = D.history[year],
    other = v === q2 ? q4 : q2,
    u = review(D.tests[other], limit, cost, minutes).selected;
  const label = (q) => q.slice(-2) + "/2021";
  const tile = (id, k, a, b, c) =>
    '<a href="#' +
    id +
    '" class="tile"><div class="line"><h3>' +
    k +
    '</h3><span class="pill">' +
    a +
    "</span></div><b>" +
    b +
    "</b>" +
    p(c) +
    '<span class="next">' +
    names()[id] +
    " ↗</span></a>";
  return (
    '<section class="hero"><div><span class="over">' +
    tr("Thế chấp Mỹ · 4 tháng", "US mortgages · 4 months") +
    "</span>" +
    quarter() +
    "<h1>" +
    tr(
      "Có " + fmt(limit) + " lượt, nên rà soát khoản vay nào?",
      "Which loans should we review with " + fmt(limit) + " slots?",
    ) +
    "</h1>" +
    p(
      r.files
        ? tr(
            "Nhóm " + bandLabel(r.from_band) + " chiếm ",
            "Bands " + bandLabel(r.from_band) + " cover ",
          ) +
            "<strong>" +
            pct(r.share) +
            "</strong>" +
            tr(" số khoản vay và tập trung ", " of loans and contain ") +
            "<strong>" +
            pct(r.coverage) +
            "</strong>" +
            tr(
              " số ca trễ từ ba kỳ thanh toán (D3+).",
              " of cases with at least three missed payments (D3+).",
            )
        : tr(
            "Chưa đủ lượt để rà soát trọn nhóm 10 nên chưa chọn hồ sơ nào. Cần ít nhất ",
            "No files selected because only whole bands are reviewed. Band 10 needs at least ",
          ) +
            fmt(rows[0].files) +
            tr(" lượt.", " slots."),
    ) +
    actions(
      btn("#review", tr("Thử chọn hồ sơ →", "Simulate reviews →"), "primary") +
        btn("#validation", tr("So sánh hai quý", "Compare vintages"), "ghost"),
    ) +
    "</div>" +
    curve(rows, r, true) +
    "</section>" +
    grid(
      tile(
        "backtest",
        tr("12 tháng · Q1/", "12 months · Q1/") + year.slice(0, 4),
        tr("Chưa nên dùng mô hình", "Model on hold"),
        fmt(h.expected) + " / " + fmt(h.d3),
        tr("Ca D3+ dự báo / thực tế. Số ca ghi nhận bằng ", "Expected / observed first D3+ events. Observed count was ") +
          fmt(h.oe, 2) + tr(" lần dự báo.", "× the forecast."),
      ),
      tile(
        "calibration",
        tr("4 tháng · ", "4 months · ") + label(v),
        tr("Mô hình thử nghiệm", "Trial model only"),
        tr("Giảm ", "") +
          pct(t.reduction, 1) +
          tr(" sai số", " lower count error"),
        tr(
          "Dịch hệ số chặn giúp dự báo tổng sát hơn. Thứ tự rủi ro không đổi, một số nhóm vẫn bị dự báo thiếu.",
          "An intercept shift brings totals closer. Ranking is unchanged and some bands remain underpredicted.",
        ),
      ),
    ) +
    stats(
      [
        tr("Hồ sơ được chọn", "Selected files"),
        fmt(r.files),
        tr("Trong ", "Out of ") + fmt(t.updated.n),
      ],
      [
        tr("Ca D3+ trong nhóm", "D3+ in scope"),
        fmt(r.hits),
        tr("Trong ", "Out of ") + fmt(t.updated.events),
      ],
      [
        tr("Mức tập trung", "Lift"),
        r.lift == null ? "—" : fmt(r.lift, 2) + "×",
        tr("So với bình quân", "Relative to average"),
      ],
      [
        tr("Ca ngoài nhóm", "Missed events"),
        fmt(r.missed),
        tr("Chưa được bao phủ", "Outside scope"),
      ],
    ) +
    panel(
      tr("So sánh cùng giới hạn", "Same capacity across vintages"),
      p(
        tr(
          "Với " +
            fmt(limit) +
            " lượt, các nhóm trọn vẹn của " +
            label(other) +
            " bao phủ ",
          "With " +
            fmt(limit) +
            " slots, complete " +
            label(other) +
            " bands capture ",
        ) +
          pct(u.coverage) +
          tr(
            " số ca. Không coi số ca trong nhóm là số ca có thể ngăn chặn.",
            " of events. Coverage does not measure preventable cases.",
          ),
      ) +
        actions(
          btn("#validation", tr("Đối chiếu hai quý →", "Compare vintages →")) +
            btn(
              "evidence/Decision-Memo.pdf",
              tr("PDF mẫu · 100.000 lượt", "Memo · 100,000 slots"),
            ),
        ),
    ) +
    cap(
      tr(
        "Hai nghiên cứu độc lập trên dữ liệu Mỹ. D3+ là chỉ báo hành vi. Không quy đổi thành vỡ nợ pháp lý hay tổn thất tại VIB.",
        "Independent studies on US mortgages. D3+ is a behavioural signal. No inference of regulatory default or VIB loss.",
      ),
    )
  );
}
function backtest() {
  const h = D.history[year],
    mx = Math.max(
      ...Object.values(D.history).flatMap((x) => [x.expected, x.d3]),
    );
  const bar = (l, n, color) =>
    '<div class="bar"><span>' +
    l +
    '</span><div class="track"><i style="width:' +
    (100 * n) / mx +
    "%;background:" +
    color +
    '"></i></div><b>' +
    fmt(n) +
    "</b></div>";
  const chart = Object.entries(D.history).map(([q, a]) =>
    panel(
      q,
      bar(tr("Dự báo", "Expected"), a.expected, "#214fc3") +
        bar(tr("Thực tế", "Actual"), a.d3, "#097064") +
        cap(
          fmt(a.known) +
            tr(" khoản có nhãn · O/E ", " known outcomes · O/E ") +
            fmt(a.oe, 3),
        ),
    ),
  );
  return (
    title(
      "01 / " + tr("D3+ lần đầu · 12 tháng", "First D3+ · 12 months"),
      tr("Từ dự báo thừa sang dự báo thiếu", "From overprediction to underprediction"),
      tr(
        "Mô hình phân nhóm theo lãi suất, dư nợ và số kỳ quá hạn ở mốc đầu. Xác suất D3+ theo tháng có xét khả năng tất toán và thoát khác.",
        "The model groups loans by starting rate, balance and arrears. Monthly first-D3 probabilities account for payoffs and other exits.",
      ),
    ) +
    grid(...chart) +
    picks(
      "year",
      [
        ["2019Q1", "Q1/2019"],
        ["2020Q1", "Q1/2020"],
      ],
      year,
    ) +
    stats(
      [
        tr("Thực tế − dự báo", "Observed − expected"),
        signed(h.d3 - h.expected, 1),
        year,
      ],
      [
        tr("Tỷ lệ thực tế", "Observed rate"),
        pct(h.d3 / h.known, 3),
        tr("Dự báo ", "Forecast ") + pct(h.expected / h.known, 3),
      ],
      ["ROC-AUC", fmt(h.auc, 4), tr("Xếp hạng", "Discrimination")],
      ["O/E · 95%", fmt(h.oe, 3), h.interval.map((n) => fmt(n, 3)).join(" – ")],
    ) +
    panel(
      tr("So với xác suất chung", "Against the common-rate baseline"),
      table(
        [tr("Chỉ tiêu", "Metric"), "2019Q1", "2020Q1"],
        [
          ["Brier", "brier", 7],
          [tr("Brier chung", "Baseline Brier"), "baseline", 7],
          [tr("Tất toán dự báo", "Expected payoffs"), "pred_payoff", 1],
          [tr("Tất toán thực tế", "Observed payoffs"), "payoff", 0],
          [tr("Mẫu ban đầu đủ điều kiện", "Eligible"), "n", 0],
          [tr("Nhãn xác định", "Known outcomes"), "known", 0],
        ].map(([l, k, n]) => [
          l,
          ...Object.values(D.history).map((r) => fmt(r[k], n)),
        ]),
      ) +
        note(
          tr(
            "Khuyến nghị chưa triển khai mô hình 12 tháng. Điểm Brier của mô hình cao hơn mốc chung ở cả hai quý. Cả hai đều dự báo thiếu tất toán. Dữ liệu này chưa xác định nguyên nhân của thay đổi.",
            "Recommendation for the 12-month model: defer deployment. Its Brier score is worse than baseline in both cohorts. Both underpredict payoffs. These results do not identify a cause.",
          ),
          true,
        ) +
        cap(
          tr(
            "Mỗi quý loại một nhãn chưa rõ khỏi chỉ tiêu đếm. D3+ được ưu tiên nếu trùng tháng thoát. Khoảng Wilson 95% giả định dự báo cố định và các khoản độc lập, chưa phản ánh cú sốc chung.",
            "One unknown label per cohort is excluded from counts. First D3+ wins same-month exit ties. Wilson intervals assume fixed expected values and independent loans, omitting common shocks.",
          ),
        ) +
        actions(
          btn(
            src + "README.md#first-d3",
            tr("Đọc nghiên cứu ↗", "Study report ↗"),
          ) +
            btn(
              "#calibration",
              tr("Nghiên cứu 4 tháng →", "Four-month study →"),
            ),
        ),
    )
  );
}
function reliability(t) {
  const i = adjusted ? 3 : 4,
    max =
      Math.max(
        ...t.bands.flatMap((b, j) => [
          b[3] / b[1],
          b[4] / b[1],
          t.wilson[j][1],
        ]),
      ) * 1.1;
  const x = (a) => 52 + (300 * a) / max,
    y = (a) => 306 - (274 * a) / max;
  return (
    '<figure class="chart"><svg viewBox="0 0 390 360" aria-hidden="true">' +
    [0, 0.25, 0.5, 0.75, 1]
      .map(
        (m) =>
          '<path d="M52 ' +
          y(m * max) +
          'H352" stroke="#dde6f1"/><text x="47" y="' +
          (y(m * max) + 4) +
          '" text-anchor="end">' +
          pct(m * max, 1) +
          '</text><text x="' +
          x(m * max) +
          '" y="325" text-anchor="middle">' +
          pct(m * max, 1) +
          "</text>",
      )
      .join("") +
    '<path d="M52 306L352 32" stroke="#71849d" stroke-dasharray="5 5"/>' +
    t.bands
      .map((b, j) => {
        let a = x(b[i] / b[1]),
          low = y(t.wilson[j][0]),
          high = y(t.wilson[j][1]);
        return (
          '<path d="M' +
          a +
          " " +
          low +
          "V" +
          high +
          '" stroke="#71849d" stroke-width="2"/><circle cx="' +
          a +
          '" cy="' +
          y(b[2] / b[1]) +
          '" r="4" fill="#214fc3"/>'
        );
      })
      .join("") +
    '<text x="14" y="16">' +
    tr("Thực tế", "Observed") +
    '</text><text x="201" y="350" text-anchor="middle">' +
    tr("Dự báo", "Expected") +
    "</text></svg></figure>"
  );
}
function calibration() {
  const t = D.tests[v],
    a = t.original,
    b = t.updated,
    m = adjusted ? b : a;
  return (
    title(
      "02 / " + tr("Mô hình độc lập · 4 tháng", "Separate model · 4 months"),
      tr(
        "Dịch hệ số chặn thay đổi điều gì?",
        "What changes after an intercept shift?",
      ),
      tr(
        "Mô hình logistic dùng tuổi khoản vay, lãi suất, log dư nợ và số kỳ quá hạn. Chỉ dịch hệ số chặn theo Q4/2020. Giữ cố định điều chỉnh khi đánh giá hai quý sau.",
        "A logistic model uses loan age, rate, log balance and arrears. Only the intercept is adjusted on Q4 2020, then locked for both later cohorts.",
      ),
    ) +
    '<div class="line">' +
    quarter() +
    picks(
      "mode",
      [
        ["raw", tr("Gốc", "Original")],
        ["adj", tr("Đã hiệu chỉnh", "Adjusted")],
      ],
      adjusted ? "adj" : "raw",
    ) +
    "</div>" +
    stats(
      [
        tr("Thực tế", "Observed"),
        fmt(m.events),
        fmt(m.n) + tr(" khoản vay", " loans"),
      ],
      [
        tr("Dự báo", "Expected"),
        fmt(m.expected, 1),
        tr("Chênh O − E ", "Gap O − E ") + signed(m.events - m.expected, 1),
      ],
      ["O/E", fmt(m.oe, 3), tr("Mốc cân bằng 1", "Parity at 1")],
      [
        tr("Giảm sai số đếm", "Error reduction"),
        pct(t.reduction, 1),
        tr("Gốc → hiệu chỉnh", "Original → adjusted"),
      ],
    ) +
    grid(
      panel(
        tr("So sánh xác suất", "Calibration plot"),
        cap(
          tr(
            "Đường chéo biểu thị khớp hoàn hảo. Mỗi điểm là một nhóm, vạch dọc là khoảng Wilson 95%. Các điểm sát gốc được tách trong bảng dưới.",
            "Diagonal marks perfect calibration. Each dot is one band with a 95% Wilson interval. See the table for clustered points near zero.",
          ),
        ) + reliability(t),
      ),
      panel(
        tr("Kiểm tra hiệu quả", "Performance checks"),
        table(
          [
            tr("Chỉ tiêu", "Metric"),
            tr("Gốc", "Original"),
            tr("Sau", "Adjusted"),
          ],
          [
            ["O/E", "oe", 4],
            ["ROC-AUC", "auc", 4],
            ["KS", "ks", 4],
            ["Brier", "brier", 7],
          ].map(([l, k, j]) => [l, fmt(a[k], j), fmt(b[k], j)]),
        ) +
          note(
            tr("Dịch log-odds ", "Log-odds shift ") +
              fmt(D.shift, 4) +
              tr(
                " giữ nguyên thứ tự điểm. Sai số đếm đo bằng |O − E|. Số âm ở mức giảm nghĩa là sai số tăng.",
                " preserves ranking. Count error is |O − E|. Negative reduction means the error grew.",
              ),
          ) +
          p(
            tr("Nhóm 1 ghi nhận ", "Band 1 recorded ") +
              fmt(t.bands[0][2]) +
              tr(" ca so với ", " events versus ") +
              fmt(t.bands[0][adjusted ? 3 : 4], 2) +
              tr(
                " dự báo. Dấu sai lệch chưa chứng minh khác biệt có ý nghĩa thống kê.",
                " expected. The sign alone does not establish significance.",
              ),
          ) +
          cap(
            tr(
              "Khoảng ước lượng giả định các khoản độc lập và chưa tính sai số mô hình hay tương quan giữa người vay.",
              "Intervals assume independent loans and omit model uncertainty and borrower correlation.",
            ),
          ),
      ),
    ) +
    panel(
      tr("10 nhóm theo ngưỡng huấn luyện", "Ten bands using training cutoffs"),
      table(
        [
          tr("Nhóm", "Band"),
          tr("Hồ sơ", "Loans"),
          "D3+",
          tr("Gốc", "Original"),
          tr("Sau", "Adjusted"),
          tr("Thực tế", "Actual"),
          tr("Dự báo chọn", "Selected rate"),
          "Wilson 95%",
          "O/E",
        ],
        t.bands.map((r, j) => [
          j + 1,
          fmt(r[1]),
          fmt(r[2]),
          fmt(r[4], 2),
          fmt(r[3], 2),
          pct(r[2] / r[1], 3),
          pct(r[adjusted ? 3 : 4] / r[1], 3),
          t.wilson[j].map((x) => pct(x, 3)).join(" – "),
          fmt(div(r[2], r[adjusted ? 3 : 4]), 3),
        ]),
      ) +
        cap(
          tr(
            "D3+ trong bốn tháng có thể gồm tái quá hạn. Thoát được ưu tiên khi trùng kỳ. Mô hình này không sửa kết quả 12 tháng.",
            "Four-month D3+ can include repeat events. Exit wins ties. This model does not repair the 12-month study.",
          ),
        ) +
        actions(
          btn("#review", tr("Thử chọn nhóm →", "Choose bands →"), "primary") +
            btn("evidence/bands.csv", tr("Tải bảng CSV", "Download CSV")),
        ),
    )
  );
}
function simulator() {
  return (
    title(
      "03 / " + tr("Cảnh báo sớm · 4 tháng", "Early warning · 4 months"),
      tr("Chọn phạm vi rà soát", "Set a review budget"),
      tr(
        "Chọn từ điểm cao xuống, chỉ lấy nhóm trọn vẹn. Mỗi khoản tính một lượt. Thay đổi chi phí và thời gian để ước lượng nguồn lực.",
        "Start with the highest scores and include complete bands only. One file per loan. Adjust time and cost to estimate resources.",
      ),
    ) +
    '<section class="panel"><div class="line"><h2>' +
    tr("Giả định vận hành", "Operating assumptions") +
    "</h2>" +
    quarter() +
    '</div><div class="controls">' +
    [
      [tr("Giới hạn hồ sơ", "Maximum files"), "limit", limit, 1],
      [tr("USD mỗi lượt", "USD per review"), "cost", cost, 0.01],
      [tr("Phút mỗi lượt", "Minutes per review"), "minutes", minutes, 0.1],
    ]
      .map(
        ([l, id, n, z]) =>
          "<label>" +
          l +
          '<input type="number" min="0" max="1000000000" required step="' +
          z +
          '" id="' +
          id +
          '" value="' +
          n +
          '"></label>',
      )
      .join("") +
    "<label>" +
    tr("Hoặc chọn nhóm", "Or select bands") +
    '<select id="choose"><option value="">' +
    tr("Theo giới hạn", "By capacity") +
    "</option>" +
    review(D.tests[v], 0, 0, 0)
      .rows.map(
        (r) =>
          '<option value="' +
          r.files +
          '">' +
          bandLabel(r.from_band) +
          " · " +
          fmt(r.files) +
          "</option>",
      )
      .join("") +
    "</select></label></div>" +
    cap(
      tr(
        "Mặc định 2 USD và 5 phút là giả định minh họa. Không nội suy trong nhóm, không suy diễn số ca ngăn chặn được.",
        "Default USD 2 and 5 minutes are illustrative. No interpolation or claims of prevented events.",
      ),
    ) +
    '</section><div id="output" class="stack"></div>'
  );
}
function update() {
  const a = ["limit", "cost", "minutes"].map((k) => $("#" + k)),
    out = $("#output");
  if (a.some((i) => !i.validity.valid || i.value === "")) {
    out.innerHTML =
      '<p role="alert">' +
      tr(
        "Nhập số hợp lệ từ 0 đến một tỷ. Số lượt phải nguyên, chi phí tối đa hai số lẻ, phút tối đa một số lẻ.",
        "Use 0 to one billion, whole files, up to two decimals for cost and one for minutes.",
      ) +
      "</p>";
    return;
  }
  [limit, cost, minutes] = a.map((i) => i.valueAsNumber);
  persist();
  const t = D.tests[v],
    { rows, selected: r, unused } = review(t, limit, cost, minutes),
    next = rows.find((k) => !k.fits);
  $("#choose").value = rows.some((k) => k.files === limit) ? String(limit) : "";
  out.innerHTML =
    stats(
      [
        tr("Hồ sơ chọn", "Selected"),
        fmt(r.files),
        tr("Còn dư ", "Unused ") + fmt(unused),
      ],
      [
        tr("Bao phủ D3+", "D3+ coverage"),
        pct(r.coverage),
        fmt(r.hits) + " / " + fmt(t.updated.events),
      ],
      [
        tr("Tỷ lệ D3+", "Precision"),
        pct(r.rate, 3),
        tr("Mức tập trung ", "Lift ") + fmt(r.lift, 2) + (r.lift ? "×" : ""),
      ],
      [
        tr("Ca ngoài nhóm", "Missed events"),
        fmt(r.missed),
        tr("Trong kỳ", "Within horizon"),
      ],
    ) +
    '<div role="status" class="notice">' +
    (r.files
      ? tr("Nhóm ", "Bands ") +
        bandLabel(r.from_band) +
        " · " +
        fmt(r.files) +
        tr(
          " lượt. Ngẫu nhiên cùng dung lượng dự kiến bao phủ ",
          " reviews. Random selection of the same size would capture ",
        ) +
        fmt(r.random_hits, 1) +
        tr(" ca, so với ", " events on average versus ") +
        fmt(r.hits) +
        tr(" ca trong nhóm.", " in scope.")
      : tr(
          "Chưa đủ lượt cho cả nhóm 10. Không chọn từng phần nên các tỷ lệ chưa tính được hiển thị bằng dấu gạch ngang. Số lượt tối thiểu là ",
          "No files selected. Only whole bands are reviewed. A dash means the rate cannot be calculated. Band 10 needs at least ",
        ) +
        fmt(rows[0].files) +
        tr(" lượt.", " slots.")) +
    "</div>" +
    grid(
      '<section class="panel">' + curve(rows, r) + "</section>",
      panel(
        tr("Nguồn lực cần thiết", "Resource estimate"),
        table(
          [tr("Chỉ tiêu", "Measure"), v],
          [
            [tr("Hồ sơ không có D3+", "Files without D3+"), fmt(r.non_events)],
            [tr("Giờ làm việc", "Staff hours"), fmt(r.hours, 1)],
            [tr("Tổng chi phí", "Total cost"), fmt(r.total_cost, 2) + " USD"],
            [
              tr("Chi phí / ca trong nhóm", "Cost per captured event"),
              fmt(r.cost_per_hit, 2) + " USD",
            ],
          ],
        ) +
          (next
            ? note(
                tr("Thêm nhóm ", "Add band ") +
                  next.from_band +
                  tr(" cần thêm ", " for another ") +
                  fmt(next.added_files) +
                  tr(" hồ sơ để bao phủ thêm ", " files and ") +
                  fmt(next.added_hits) +
                  tr(
                    " ca. Chi phí mỗi ca tăng thêm ",
                    " more events. Marginal cost per event ",
                  ) +
                  fmt(next.marginal_cost_per_hit, 2) +
                  " USD.",
              ) +
              actions(
                '<button data-add="' +
                  next.files +
                  '">' +
                  tr("Đặt giới hạn ", "Set limit to ") +
                  fmt(next.files) +
                  "</button>",
              )
            : note(tr("Đã chọn toàn danh mục.", "All files are included."))),
      ),
    ) +
    panel(
      tr("Đánh đổi khi mở rộng danh sách", "Marginal review workload"),
      cap(
        tr(
          "Chọn một dòng bằng nút ở cột đầu. Dòng tô màu là phạm vi đang chọn.",
          "Use the first column to select a row. Shading marks the selected scope.",
        ),
      ) +
        table(
          [
            tr("Nhóm", "Bands"),
            tr("Hồ sơ", "Files"),
            tr("Tỷ trọng", "Share"),
            "D3+",
            tr("Bao phủ", "Coverage"),
            tr("Bỏ sót", "Missed"),
            tr("Tỷ lệ D3+", "Precision"),
            "Lift",
            tr("Lượt thêm", "Extra files"),
            tr("Ca thêm", "Extra D3+"),
            tr("Lượt / ca thêm", "Files / extra D3+"),
            tr("USD / ca thêm", "USD / extra D3+"),
          ],
          rows.map((k) => [
            '<button data-add="' +
              k.files +
              '" aria-pressed="' +
              (r.files === k.files) +
              '">' +
              bandLabel(k.from_band) +
              "</button>",
            fmt(k.files),
            pct(k.share),
            fmt(k.hits),
            pct(k.coverage),
            fmt(k.missed),
            pct(k.rate, 3),
            fmt(k.lift, 2),
            fmt(k.added_files),
            fmt(k.added_hits),
            fmt(k.files_per_extra, 1),
            fmt(k.marginal_cost_per_hit, 2),
          ]),
          rows.indexOf(r),
        ) +
        actions(
          '<button class="primary" id="csv">' +
            tr("Tải cấu hình & kết quả CSV", "Download settings & CSV") +
            '</button><button id="reset">' +
            tr("Đặt lại", "Reset") +
            "</button>" +
            btn("#validation", tr("So sánh hai quý →", "Compare vintages →")),
        ),
    );
}
function download() {
  const { rows, selected, unused } = review(D.tests[v], limit, cost, minutes);
  const data = rows.map((r) => ({
    vintage: v,
    limit,
    unused,
    usd_per_file: cost,
    minutes,
    selected: r === selected,
    ...r,
  }));
  const blob = new Blob(
    [
      "\uFEFF" +
        [
          Object.keys(data[0]).join(","),
          ...data.map((r) => Object.values(r).join(",")),
        ].join("\r\n"),
    ],
    { type: "text/csv;charset=utf-8" },
  );
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "CreditParam-" + v + "-" + limit + ".csv";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
function validation() {
  const tests = Object.values(D.tests),
    [a, b] = tests,
    plans = tests.map((t) => review(t, limit, cost, minutes)),
    old = plans[0].rows[0],
    fresh = plans[1].rows[0];
  const compare = (l, fn) => [l, ...tests.map(fn)],
    both = (l, fn) => [l, ...plans.map(fn)];
  const audit = Object.entries(D.audit);
  return (
    title(
      "04 / " + tr("Kiểm định theo thời gian", "Temporal challenge"),
      tr("Cùng quy tắc, quý giải ngân mới", "Same rule, later vintage"),
      tr(
        "Huấn luyện trên Q2/2020, hiệu chỉnh trên Q4/2020. Tái tạo Q2/2021 trước khi chấm Q4/2021. Cố định mô hình, ngưỡng nhóm và cách xử lý nhãn.",
        "Fit on Q2 2020, adjust on Q4 2020. Reproduce Q2 2021 before scoring Q4 2021. Coefficients, band cutoffs and labels are frozen.",
      ),
    ) +
    stats(
      [
        tr("Số khoản · Q4", "Q4 loans"),
        fmt(b.updated.n),
        tr("Có nhãn", "Known outcomes"),
      ],
      [
        "D3+ · Q4",
        fmt(b.updated.events),
        pct(b.updated.events / b.updated.n, 3),
      ],
      ["O/E · Q4", fmt(b.updated.oe, 3), tr("Sau hiệu chỉnh", "Adjusted")],
      [
        tr("Bao phủ nhóm 10", "Band 10 coverage"),
        pct(fresh.coverage),
        signed((fresh.coverage - old.coverage) * 100, 2) + tr(" điểm %", " pp"),
      ],
    ) +
    grid(
      panel(
        tr("Giữ nguyên ngưỡng điểm", "Fixed score thresholds"),
        table(
          [tr("Chỉ tiêu", "Metric"), "Q2/2021", "Q4/2021"],
          [
            both(tr("Hồ sơ nhóm 10", "Band 10 files"), (r) =>
              fmt(r.rows[0].files),
            ),
            both(tr("Tỷ trọng nhóm 10", "Band 10 share"), (r) =>
              pct(r.rows[0].share),
            ),
            both(tr("Bao phủ nhóm 10", "Band 10 capture"), (r) =>
              pct(r.rows[0].coverage),
            ),
            both(tr("Tỷ lệ D3+ nhóm 10", "Band 10 precision"), (r) =>
              pct(r.rows[0].rate, 3),
            ),
            both("Lift · 10", (r) => fmt(r.rows[0].lift, 2)),
            both(tr("Bao phủ nhóm 9–10", "Band 9–10 capture"), (r) =>
              pct(r.rows[1].coverage),
            ),
            both(tr("Tỷ lệ D3+ · 9–10", "Precision · 9–10"), (r) =>
              pct(r.rows[1].rate, 3),
            ),
            both("Lift · 9–10", (r) => fmt(r.rows[1].lift, 2)),
          ],
        ),
      ),
      panel(
        tr(
          "Giới hạn " + fmt(limit) + " lượt",
          "Capacity · " + fmt(limit) + " slots",
        ),
        table(
          [tr("Chỉ tiêu", "Metric"), "Q2/2021", "Q4/2021"],
          [
            both(tr("Nhóm", "Bands"), (r) => bandLabel(r.selected.from_band)),
            both(tr("Hồ sơ", "Files"), (r) => fmt(r.selected.files)),
            both(tr("Còn dư", "Unused"), (r) => fmt(r.unused)),
            both("D3+", (r) => fmt(r.selected.hits)),
            both(tr("Bao phủ", "Capture"), (r) => pct(r.selected.coverage)),
            both(tr("Tỷ lệ D3+", "Precision"), (r) => pct(r.selected.rate, 3)),
            both("Lift", (r) => fmt(r.selected.lift, 2)),
          ],
        ) +
          cap(
            tr(
              "Quy mô và cơ cấu có thể thay đổi số nhóm vừa với cùng một giới hạn.",
              "Volume and mix can change how many bands fit a fixed budget.",
            ),
          ),
      ),
    ) +
    panel(
      tr("Chất lượng dự báo", "Forecast performance"),
      table(
        [tr("Chỉ tiêu", "Metric"), "Q2/2021", "Q4/2021"],
        [
          compare(tr("Kết quả xác định", "Known outcomes"), (t) =>
            fmt(t.updated.n),
          ),
          compare("D3+", (t) => fmt(t.updated.events)),
          compare(tr("Dự báo gốc", "Original forecast"), (t) =>
            fmt(t.original.expected, 2),
          ),
          compare(tr("Sau hiệu chỉnh", "Adjusted forecast"), (t) =>
            fmt(t.updated.expected, 2),
          ),
          compare("O/E · " + tr("gốc", "original"), (t) =>
            fmt(t.original.oe, 3),
          ),
          compare("O/E · " + tr("sau", "adjusted"), (t) =>
            fmt(t.updated.oe, 3),
          ),
          compare(tr("Giảm sai số đếm", "Count error reduction"), (t) =>
            pct(t.reduction, 1),
          ),
          compare("ROC-AUC", (t) => fmt(t.updated.auc, 4)),
          compare("KS", (t) => fmt(t.updated.ks, 4)),
          compare("Brier · " + tr("gốc", "original"), (t) =>
            fmt(t.original.brier, 7),
          ),
          compare("Brier · " + tr("sau", "adjusted"), (t) =>
            fmt(t.updated.brier, 7),
          ),
          compare("PSI", (t) => fmt(t.psi, 4)),
        ],
      ) +
        note(
          tr(
            "Giữ mô hình ở chế độ đánh giá song song. ",
            "Keep in shadow evaluation. ",
          ) +
            (b.reduction < 0
              ? tr(
                  "Hiệu chỉnh làm tăng sai số ở quý mới. ",
                  "The shift worsens count error on the new vintage. ",
                )
              : tr(
                  "Hiệu chỉnh giảm sai số đếm trong quý mới nhưng chưa đảm bảo độ chính xác từng nhóm. ",
                  "Lower aggregate error in the later vintage does not guarantee local calibration. ",
                )) +
            tr(
              "Cần thêm nhiều quý và đánh giá khả năng can thiệp trước khi triển khai.",
              "Require more vintages and an intervention study before deployment.",
            ),
          true,
        ),
    ) +
    panel(
      tr("Đối chiếu mẫu và nhãn", "Sample and label audit"),
      p(
        tr(
          "Số hồ sơ còn lại sau từng bước lọc, từ trái sang phải. Mỗi quý đều có bốn tháng báo cáo sau mốc.",
          "Counts remaining at each successive gate. All four reporting months are present after each landmark.",
        ),
      ) +
        table(
          [
            tr("Quý", "Vintage"),
            tr("Mốc", "As of"),
            tr("Tuổi 0–24", "Age 0–24"),
            "D0–D2",
            tr("Dư nợ > 0", "Balance > 0"),
            tr("Có lãi suất", "Rate known"),
            tr("Thiếu nhãn", "Unresolved"),
            tr("Đủ nhãn", "Known"),
            "D3+",
            tr("Biên D3+", "D3+ bounds"),
          ],
          audit.map(([q, r]) => [
            q,
            r.anchor,
            ...r.gates.map((n) => fmt(n)),
            fmt(r.missing),
            fmt(r.known),
            fmt(r.events),
            pct(r.events / r.eligible, 5) +
              " – " +
              pct((r.events + r.missing) / r.eligible, 5),
          ]),
        ) +
        cap(
          tr(
            "Biên tính bằng cách coi tất cả nhãn thiếu lần lượt là không có hoặc có D3+. Mã khoản không trùng giữa các tập. Không có định danh người vay. Đây là đánh giá hồi cứu trên cùng kho dữ liệu.",
            "Bounds treat every unresolved label as a non-event or an event. Loan IDs are disjoint, borrower identity is unavailable. Retrospective evaluation within one archive.",
          ),
        ) +
        actions(
          btn(
            src + "Protocol.md",
            tr("Giao thức đã khóa ↗", "Locked protocol ↗"),
          ) +
            btn(
              src + "README.md#replication",
              tr("Cách tái lập ↗", "Replication ↗"),
            ) +
            btn(
              "evidence/receipt.json",
              tr("Số liệu tổng hợp ↗", "Aggregate receipt ↗"),
            ),
        ),
    )
  );
}
function proof() {
  const files = (list) =>
    '<div class="files">' +
    list
      .map(
        ([link, text, type]) =>
          '<a href="' +
          link +
          '">' +
          text +
          "<small>" +
          type +
          " ↗</small></a>",
      )
      .join("") +
    "</div>";
  return (
    title(
      "05 / " + tr("Hồ sơ nghiên cứu", "Research record"),
      tr("Kiểm tra từng con số", "Trace the numbers"),
      tr(
        "Báo cáo dùng cấu hình mẫu 100.000 lượt. Tải cấu hình riêng tại mục Rà soát. Tài liệu kỹ thuật và bảng tính dùng tiếng Anh.",
        "Reports assume 100,000 review slots. Export custom settings in Review. Technical documents and workbook are in English.",
      ),
    ) +
    grid(
      panel(
        tr("Báo cáo và bảng tính", "Reports & checks"),
        files([
          [
            "evidence/Decision-Memo.pdf",
            tr("Khuyến nghị một trang", "Decision memo"),
            "PDF",
          ],
          [
            "evidence/Validation-Report.pdf",
            tr("Báo cáo kiểm định", "Validation report"),
            "PDF",
          ],
          [
            "evidence/CreditParam.xlsx",
            tr("Kiểm tra công thức & chi phí", "Calculation & costs"),
            "XLSX",
          ],
          [
            "evidence/bands.csv",
            tr("Nhóm điểm hai quý", "Both vintages by band"),
            "CSV",
          ],
          [
            "https://github.com/susayold/credit-risk-portfolio/tree/9462f91/creditparam",
            tr("Phiên bản đầu", "Original website"),
            "GitHub",
          ],
        ]),
      ),
      panel(
        tr("Phương pháp và mã nguồn", "Methods & code"),
        files([
          [
            src + "README.md#first-d3",
            tr("Nghiên cứu 12 tháng", "12-month study"),
            "EN",
          ],
          [src + "Reconcile.ipynb", "Notebook", "IPYNB"],
          [
            src + "README.md#four-month-model",
            tr("Nghiên cứu 4 tháng", "4-month study"),
            "EN",
          ],
          [src + "Protocol.md", tr("Giao thức", "Protocol"), "EN"],
          [src + "build.py", tr("Mã kiểm chứng", "Aggregate checks"), "PY"],
          ["evidence/receipt.json", tr("Biên nhận", "Run receipt"), "JSON"],
          [
            "https://github.com/susayold/credit-risk-portfolio/tree/main/creditparam",
            tr("Từ điển & tái lập", "Dictionary & replay"),
            "GitHub",
          ],
        ]),
      ),
    ) +
    panel(
      tr("Nguồn và phạm vi", "Scope & provenance"),
      p(
        tr(
          "Dữ liệu thế chấp Mỹ từ Mushava & Murray, Zenodo v2. Phân tích độc lập của Nguyễn Phạm Khôi Nguyên. Chỉ công khai kết quả tổng hợp.",
          "US mortgage data from Mushava & Murray, Zenodo v2. Independent analysis by Nguyễn Phạm Khôi Nguyên. Aggregate outputs only.",
        ),
      ) +
        cap(
          "Model · " +
            D.pin.slice(0, 7) +
            " / " +
            tr("Giao thức", "Protocol") +
            " · " +
            D.protocol +
            " / GitHub Actions · " +
            D.run,
        ) +
        actions(
          btn("https://zenodo.org/records/8401978", "Zenodo ↗") +
            btn(
              "https://creativecommons.org/licenses/by/4.0/",
              "CC BY 4.0 ↗",
            ) +
            btn(
              "https://susayold.github.io/credit-risk-portfolio/review.html",
              tr("Dashboard mở rộng ↗", "Extended dashboard (VI) ↗"),
            ),
        ),
    )
  );
}
function readState() {
  const query = new URLSearchParams(location.search);
  const number = (key, base, unit) => {
    const x = Number(query.get(key));
    return query.get(key)?.trim() &&
      Number.isFinite(x) &&
      x >= 0 &&
      x <= 1e9 &&
      Math.abs(x * unit - Math.round(x * unit)) < 1e-5
      ? x
      : base;
  };
  en = query.get("lang") === "en";
  v = query.get("q") === q4 ? q4 : q2;
  year = query.get("year") === "2019Q1" ? "2019Q1" : "2020Q1";
  adjusted = query.get("mode") !== "raw";
  limit = number("limit", 100000, 1);
  cost = number("cost", 2, 100);
  minutes = number("minutes", 5, 10);
}
function persist() {
  const u = new URL(location.href);
  for (const [k, x] of Object.entries({
    q: v === q2 ? null : v,
    year: year === "2020Q1" ? null : year,
    mode: adjusted ? null : "raw",
    limit: limit === 100000 ? null : limit,
    cost: cost === 2 ? null : cost,
    minutes: minutes === 5 ? null : minutes,
    lang: en ? "en" : null,
  })) {
    if (x === null) u.searchParams.delete(k);
    else u.searchParams.set(k, x);
  }
  if (location.href !== u.href) history.replaceState(null, "", u);
}
function render(focus) {
  const pages = {
      home,
      backtest,
      calibration,
      review: simulator,
      validation,
      losses: lossStudies,
      report: reportShell,
      proof,
    },
    key = location.hash.slice(1),
    k = Object.hasOwn(pages, key) ? key : "home";
  persist();
  $("footer a[href='#proof']").textContent = names().proof + " ↗";
  document.documentElement.lang = en ? "en" : "vi";
  $("#lang").textContent = en ? "VI" : "EN";
  document.title = "CreditParam · " + names()[k] + " | Nguyễn Phạm Khôi Nguyên";
  $("nav").innerHTML = Object.entries(names())
    .map(
      ([id, l]) =>
        '<a href="#' +
        id +
        '" ' +
        (k === id ? 'aria-current="page"' : "") +
        ">" +
        l +
        "</a>",
    )
    .join("");
  main.innerHTML = (k==="home"?businessCover(en):"")+pages[k]();
  if(k==="home") main.insertAdjacentHTML("beforeend",chapterLinks());
  if(k==="report") mountCreditStudy();
  if (k === "review") update();
  if (focus) $(focus)?.focus({ preventScroll: true });
}
$("#lang").onclick = () => {
  en = !en;

  render("#lang");
};
$(".skip").onclick = (e) => {
  e.preventDefault();
  main.focus();
  main.scrollIntoView();
};
main.oninput = (e) => {
  if (e.target.matches("input") && $("#limit")) update();
};
main.onchange = (e) => {
  if (e.target.id === "choose" && e.target.value) {
    $("#limit").value = e.target.value;
    update();
  }
};
main.onclick = (e) => {
  const a = e.target.closest("button");
  if (!a) return;
  const d = a.dataset;
  if(d.vintage){v=d.vintage;render('[data-vintage="'+v+'"]');return}
    if (d.year) year = d.year;
  if (d.q) v = d.q;
  if (d.mode) adjusted = d.mode === "adj";
  if (a.id === "csv") return download();
  if (a.id === "reset") {
    limit = 100000;
    cost = 2;
    minutes = 5;
    render("#limit");
    return;
  }
  if (d.add) {
    $("#limit").value = d.add;
    update();
    $("#limit").focus();
    return;
  }
  if (d.q || d.mode || d.year)
    render("[data-" + Object.keys(d)[0] + '="' + Object.values(d)[0] + '"]');
};
window.onpopstate = () => {
  readState();
  render();
  main.focus({ preventScroll: true });
  window.scrollTo(0, 0);
};
readState();
render();

function businessCover(eng){
 const band=creditStudy[3].rows.find(r=>r[0]==='B10'&&r[1]===v)
 const vintage=creditStudy[0].rows.find(r=>r[0]===v)
 const f=(n,q=0)=>n.toLocaleString(eng?'en-US':'vi-VN',{minimumFractionDigits:q,maximumFractionDigits:q})
 const share=100*band[3]/vintage[2]
 
 const tr=(a,b)=>eng?b:a,content=[
  "CreditParam   /   Thế chấp Mỹ|CreditParam   /   US mortgages",
  "Ưu tiên khoản vay nào khi nguồn lực có hạn?|Which mortgages deserve a closer look?",
  "Tôi xếp các khoản vay theo rủi ro để phân bổ lượt rà soát. Ở cả hai quý được kiểm tra, nhóm rủi ro cao nhất tập trung hơn một nửa số ca trễ ít nhất ba kỳ thanh toán.|I ranked mortgages to allocate limited review capacity. In both quarters tested, the highest risk band contained over half of all cases with three or more missed payments.",
  "Thử phân bổ lượt rà soát|Plan the review queue",
  "review",
  "Mô hình PD · Kiểm định theo thời gian · Tổn thất|PD modeling · Backtesting · Loss estimation",
  "Phân tích danh mục|Portfolio analysis",
  [
    "Phân bổ|Capacity",
    "Từ điểm số đến hàng đợi|From scores to a review queue",
    "Tôi chia danh mục thành 10 nhóm và chọn trọn từng nhóm từ rủi ro cao xuống thấp. Người quản lý có thể thay đổi số lượt và thời gian xử lý để cân đối nhân sự.|I split the portfolio into ten bands and selected whole bands from highest risk downward. Change capacity and handling time to estimate staffing needs.",
    "So sánh hai quý|Compare vintages",
    "validation"
  ],
  [
    "Hiệu chỉnh|Calibration",
    "Dự báo vẫn cao hơn thực tế|Forecasts still ran high",
    "Ở quý IV/2021, hiệu chỉnh đưa số ca dự báo từ 2.647 về 1.674. Thực tế ghi nhận 1.341 ca. Tôi giữ bản hiệu chỉnh để đối chiếu trước khi dùng cho kế hoạch nguồn lực.|Recalibration brought the Q4 2021 estimate down from 2,647 to 1,674 cases. With 1,341 observed, I would keep it as a challenger before using it to budget staffing.",
    "Xem sai lệch|Inspect calibration",
    "calibration"
  ],
  [
    "Tổn thất|Losses",
    "Khi nào cần xem lại ngân sách?|When should the budget change?",
    "Trên mẫu LendingClub riêng, tổn thất gốc thực tế sau thu hồi cao hơn dự báo 8,42 triệu USD. Tôi phân tích chênh lệch theo quy mô khoản vay.|In a separate LendingClub sample, principal loss net of collections exceeded forecasts by USD 8.42 million. I broke the gap down by loan size.",
    "Phân tích tổn thất|Trace losses",
    "losses"
  ]
]
 const get=x=>x.split('|')[eng?1:0]
 return `<section class="biz mort"><div class="cover"><div class="copy"><div class="ey">${get(content[0])}</div>
 <h2 class="title">${get(content[1])}</h2><p>${get(content[2])}</p>
 <a class="go" href="#${content[4]}">${get(content[3])} <span>→</span></a></div>
 <div class="art"><div class="k">D3+　/　2021 <span>${[q2,q4].map(q=>`<button data-vintage="${q}" aria-pressed="${v===q}">${q.slice(-2)}</button>`).join(' ')}</span></div>
 <div class="big">${f(share,1)}%</div><p>${tr('số ca trễ hạn nằm trong '+f(100*band[2]/vintage[1],2)+'% khoản vay có rủi ro cao nhất.','of delinquencies sit in the riskiest '+f(100*band[2]/vintage[1],2)+'% of loans.')}</p>
 <div class="dots" aria-hidden="true">${Array.from({length:100},(_,i)=>`<i class="${i<Math.round(share)?'on':''}"></i>`).join('')}</div>
 <div class="key"><span>${f(band[3])} ${tr('ca trong nhóm 10','events in band 10')}</span><span>${f(vintage[2]-band[3])} ${tr('ca còn lại','outside')}</span></div>
 <div class="sub">${tr('Mỗi chấm tương ứng khoảng 1% số ca D3+. Nhóm 10 gồm '+f(band[2])+' trên '+f(vintage[1])+' khoản vay.','Each dot represents about 1% of D3+ cases. Band 10 contains '+f(band[2])+' of '+f(vintage[1])+' loans.')}</div></div></div>
 <div class="by"><span>${get(content[5])}</span><a href="#report">${tr('Báo cáo Power BI','Power BI report')}　↗</a></div>
 <div class="story">${content.slice(7).map(([tag,title,p,label,link,id],i)=>`<div><span class="k">0${i+1}　/　${get(tag)}</span><h3>${get(title)}</h3><p>${get(p)}</p><a href="#${link}" ${id!=null?'data-study="'+id+'"':''}>${get(label)} →</a></div>`).join('')}</div>
 <div class="next">${get(content[6])}</div></section>`
}
