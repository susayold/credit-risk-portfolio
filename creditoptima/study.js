const creditStudy=[
 {
  "name": "Matrix",
  "title": "Should we replace unchanged limits?",
  "vn": "Có nên thay chính sách giữ nguyên hạn mức?",
  "scope": "MATRIX V2   /   42,102 ELIGIBLE   /   SIMULATED VND PER ACCOUNT",
  "src": "prospective_result.json",
  "dims": [
   "Scenario"
  ],
  "metrics": [
   "Shortfall",
   "Net vs KEEP",
   "Lower 95",
   "Upper 95",
   "Event rate",
   "Distress rate"
  ],
  "rows": [
   [
    "Base",
    33121.379803,
    -33121.379803,
    -60295.27846,
    -6027.250091,
    0.058467,
    0.108633
   ],
   [
    "Stress",
    68465.460313,
    -68465.460313,
    -105532.330475,
    -33367.043631,
    0.101351,
    0.197999
   ]
  ],
  "charts": [
   [
    "Value lost versus KEEP",
    0
   ],
   [
    "Optimizer outcomes",
    4,
    5
   ]
  ],
  "cards": [
   1,
   2,
   3
  ],
  "vi": "Giữ nguyên hạn mức. Phương án tối ưu làm giảm giá trị bình quân 33.121 đồng ở kịch bản cơ sở và 68.465 đồng khi chịu áp lực. Cả hai khoảng tin cậy 95% đều nằm dưới 0.",
  "headline": "Both 95% intervals are below zero. Keep limits unchanged in this simulation.",
  "action": "Kết quả dựa trên 300 lô mô phỏng và 2.000 lần lấy mẫu lại theo lô. Không ngoại suy sang lợi nhuận thực tế.",
  "anchor": "Stress",
  "ratios": {},
  "id": "01",
  "layout": "wide",
  "filter": "Scenario",
  "options": [
   "Base",
   "Stress"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/prospective_result.json",
  "formats": [
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "0.00%",
   "0.00%"
  ],
  "dax": {
   "Matrix Shortfall": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Shortfall]), 'Matrix'[Scenario] = pick)",
   "Matrix Net vs KEEP": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Net vs KEEP]), 'Matrix'[Scenario] = pick)",
   "Matrix Lower 95": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Lower 95]), 'Matrix'[Scenario] = pick)",
   "Matrix Upper 95": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Upper 95]), 'Matrix'[Scenario] = pick)",
   "Matrix Event rate": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Event rate]), 'Matrix'[Scenario] = pick)",
   "Matrix Distress rate": "VAR pick = SELECTEDVALUE('Matrix'[Scenario], \"Stress\") RETURN CALCULATE(MAX('Matrix'[Input Matrix Distress rate]), 'Matrix'[Scenario] = pick)"
  }
 },
 {
  "name": "Bridge",
  "title": "Why does the optimizer lose?",
  "vn": "Lãi tăng có bù đủ tổn thất?",
  "scope": "MATRIX V2   /   OPTIMIZER MINUS CHAMPION   /   SIMULATED VND",
  "src": "prospective_result.json",
  "dims": [
   "Scenario"
  ],
  "metrics": [
   "Interest gain",
   "Extra cost",
   "Extra loss",
   "Net vs rule",
   "Lower 95",
   "Upper 95"
  ],
  "rows": [
   [
    "Base",
    5801.09,
    3187.74,
    19796.22,
    -17182.87032,
    -44061.786917,
    10264.305402
   ],
   [
    "Stress",
    5776.08,
    1445.61,
    26867.25,
    -22536.788846,
    -60672.638232,
    13536.409809
   ]
  ],
  "charts": [
   [
    "Incremental interest and losses",
    0,
    2
   ],
   [
    "Additional cost",
    1
   ]
  ],
  "cards": [
   0,
   2,
   3
  ],
  "vi": "So với quy tắc đối chứng, phần lãi tăng 5.801 đồng ở kịch bản cơ sở không đủ bù chi phí tăng 3.188 đồng và tổn thất tăng 19.796 đồng.",
  "headline": "Neither interval clears the required 10,000 VND lower bound against the champion.",
  "action": "Hai khoảng đều chứa 0. Chưa chứng minh được lợi ích cần thiết để thay quy tắc.",
  "anchor": "Base",
  "ratios": {},
  "id": "02",
  "layout": "rail",
  "filter": "Scenario",
  "options": [
   "Base",
   "Stress"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/prospective_result.json",
  "formats": [
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00"
  ],
  "dax": {
   "Bridge Interest gain": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Interest gain]), 'Bridge'[Scenario] = pick)",
   "Bridge Extra cost": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Extra cost]), 'Bridge'[Scenario] = pick)",
   "Bridge Extra loss": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Extra loss]), 'Bridge'[Scenario] = pick)",
   "Bridge Net vs rule": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Net vs rule]), 'Bridge'[Scenario] = pick)",
   "Bridge Lower 95": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Lower 95]), 'Bridge'[Scenario] = pick)",
   "Bridge Upper 95": "VAR pick = SELECTEDVALUE('Bridge'[Scenario], \"Base\") RETURN CALCULATE(MAX('Bridge'[Input Bridge Upper 95]), 'Bridge'[Scenario] = pick)"
  }
 },
 {
  "name": "Pilot",
  "title": "Original limit experiment",
  "vn": "Thử nghiệm hạn mức ban đầu",
  "scope": "V1   /   42,028 ELIGIBLE   /   SIMULATED VND PER ACCOUNT",
  "src": "evidence/policy_report.csv",
  "dims": [
   "Comparison"
  ],
  "metrics": [
   "Shortfall",
   "Net value",
   "Lower 95",
   "Upper 95",
   "CI width"
  ],
  "rows": [
   [
    "S1 Rule",
    11731.142183,
    -11731.142183,
    -36445.849529,
    13427.200024,
    49873.049553
   ],
   [
    "S1 Keep",
    11226.975583,
    -11226.975583,
    -33933.298282,
    10844.87793,
    44778.176212000006
   ],
   [
    "S2 Rule",
    31684.030263,
    -31684.030263,
    -67743.658251,
    4858.24546,
    72601.903711
   ],
   [
    "S2 Keep",
    69061.415696,
    -69061.415696,
    -100157.682825,
    -37051.184814,
    63106.498010999996
   ]
  ],
  "charts": [
   [
    "Estimated shortfall by comparator",
    0
   ],
   [
    "Width of 95% interval",
    4
   ]
  ],
  "cards": [
   1,
   2,
   3
  ],
  "vi": "Ở S1, chênh lệch so với quy tắc là −11.731 đồng và khoảng tin cậy chứa 0. Ở S2, phương án tối ưu kém giữ nguyên hạn mức 69.061 đồng.",
  "headline": "The original stress result fails against KEEP. The second experiment used a different population.",
  "action": "S1 là cơ sở, S2 là bất lợi. Đọc riêng kết quả từng thử nghiệm vì mẫu và quy tắc đối chứng đã thay đổi.",
  "anchor": "S2 Keep",
  "ratios": {},
  "id": "03",
  "layout": "wide",
  "filter": "Comparison",
  "options": [
   "S1 Rule",
   "S1 Keep",
   "S2 Rule",
   "S2 Keep"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/evidence/policy_report.csv",
  "formats": [
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00"
  ],
  "dax": {
   "Pilot Shortfall": "VAR pick = SELECTEDVALUE('Pilot'[Comparison], \"S2 Keep\") RETURN CALCULATE(MAX('Pilot'[Input Pilot Shortfall]), 'Pilot'[Comparison] = pick)",
   "Pilot Net value": "VAR pick = SELECTEDVALUE('Pilot'[Comparison], \"S2 Keep\") RETURN CALCULATE(MAX('Pilot'[Input Pilot Net value]), 'Pilot'[Comparison] = pick)",
   "Pilot Lower 95": "VAR pick = SELECTEDVALUE('Pilot'[Comparison], \"S2 Keep\") RETURN CALCULATE(MAX('Pilot'[Input Pilot Lower 95]), 'Pilot'[Comparison] = pick)",
   "Pilot Upper 95": "VAR pick = SELECTEDVALUE('Pilot'[Comparison], \"S2 Keep\") RETURN CALCULATE(MAX('Pilot'[Input Pilot Upper 95]), 'Pilot'[Comparison] = pick)",
   "Pilot CI width": "VAR pick = SELECTEDVALUE('Pilot'[Comparison], \"S2 Keep\") RETURN CALCULATE(MAX('Pilot'[Input Pilot CI width]), 'Pilot'[Comparison] = pick)"
  }
 },
 {
  "name": "History",
  "title": "Does payment history help?",
  "vn": "Lịch sử thanh toán có ích đến đâu?",
  "scope": "UCI   /   6,086 HOLDOUT ACCOUNTS   /   1,401 EVENTS",
  "src": "evidence/benchmark.csv",
  "dims": [
   "Pipeline"
  ],
  "metrics": [
   "AUC",
   "Brier",
   "Log loss",
   "Avg precision",
   "Observed to expected"
  ],
  "rows": [
   [
    "Logit Now",
    0.7084514262948329,
    0.1516450333174836,
    0.4824120924805901,
    0.5051971601688824,
    1.075510403447289
   ],
   [
    "Logit 6m",
    0.721006035481593,
    0.1493398791616115,
    0.4778638832417645,
    0.5227956284584904,
    1.0782507794046816
   ],
   [
    "Boost Now",
    0.75359329401091,
    0.1437780697426532,
    0.4540050762000622,
    0.5300734907714625,
    1.074072192070046
   ],
   [
    "Boost 6m",
    0.7735160965219994,
    0.1392717807246042,
    0.4423043200256029,
    0.5651741585608817,
    1.0580327990028826
   ]
  ],
  "charts": [
   [
    "Ranking quality",
    0,
    3
   ],
   [
    "Probability error",
    1,
    2
   ]
  ],
  "cards": [
   0,
   1,
   4
  ],
  "vi": "Với boosting, sáu tháng lịch sử nâng AUC từ 0,7536 lên 0,7735. Tỷ lệ quan sát trên dự báo 1,058 cho thấy mô hình vẫn dự báo thấp.",
  "headline": "Six months of history improve ranking. Predictive gains alone cannot justify a limit increase.",
  "action": "Đo tác động của chính sách bằng thử nghiệm riêng. Mẫu này chỉ cho biết rủi ro của chủ thẻ hiện hữu.",
  "anchor": "Boost 6m",
  "ratios": {},
  "id": "04",
  "layout": "wide",
  "filter": "Pipeline",
  "options": [
   "Logit Now",
   "Logit 6m",
   "Boost Now",
   "Boost 6m"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/evidence/benchmark.csv",
  "formats": [
   "0.0000",
   "0.0000",
   "0.0000",
   "0.0000",
   "0.0000"
  ],
  "dax": {
   "History AUC": "VAR pick = SELECTEDVALUE('History'[Pipeline], \"Boost 6m\") RETURN CALCULATE(MAX('History'[Input History AUC]), 'History'[Pipeline] = pick)",
   "History Brier": "VAR pick = SELECTEDVALUE('History'[Pipeline], \"Boost 6m\") RETURN CALCULATE(MAX('History'[Input History Brier]), 'History'[Pipeline] = pick)",
   "History Log loss": "VAR pick = SELECTEDVALUE('History'[Pipeline], \"Boost 6m\") RETURN CALCULATE(MAX('History'[Input History Log loss]), 'History'[Pipeline] = pick)",
   "History Avg precision": "VAR pick = SELECTEDVALUE('History'[Pipeline], \"Boost 6m\") RETURN CALCULATE(MAX('History'[Input History Avg precision]), 'History'[Pipeline] = pick)",
   "History Observed to expected": "VAR pick = SELECTEDVALUE('History'[Pipeline], \"Boost 6m\") RETURN CALCULATE(MAX('History'[Input History Observed to expected]), 'History'[Pipeline] = pick)"
  }
 },
 {
  "name": "Bands",
  "title": "Where does the score miss?",
  "vn": "Nhóm nào có rủi ro cao hơn dự báo?",
  "scope": "UCI   /   WOE SCORECARD   /   VALIDATION FOLD",
  "src": "measures.json",
  "dims": [
   "PD band"
  ],
  "metrics": [
   "Accounts",
   "Events",
   "Expected",
   "Actual rate",
   "Mean PD"
  ],
  "rows": [
   [
    "01 to 12%",
    2181,
    162,
    204.21338538996199,
    0.07427785419532325,
    0.09363291397980834
   ],
   [
    "02 to 20%",
    2251,
    387,
    338.32152481323317,
    0.17192358951577077,
    0.15029832288459935
   ],
   [
    "03 to 35%",
    642,
    198,
    176.029454651704,
    0.308411214953271,
    0.2741891817004735
   ],
   [
    "04 to 100%",
    943,
    558,
    555.634460658629,
    0.591728525980912,
    0.58922000069844
   ]
  ],
  "charts": [
   [
    "Realized default and predicted risk",
    3,
    4
   ],
   [
    "Accounts per band",
    0
   ]
  ],
  "cards": [
   0,
   3,
   4
  ],
  "vi": "Trong nhóm PD trên 12% đến 20%, có 387 trường hợp vỡ nợ so với khoảng 338 dự báo. Đây là nhóm cần xem lại trước khi dùng ngưỡng 16%.",
  "headline": "The second band has about 49 more defaults than predicted. Review calibration near the cutoff.",
  "action": "Theo dõi tỷ lệ thực tế theo từng nhóm trên lứa tài khoản mới đã đủ kỳ quan sát.",
  "anchor": null,
  "ratios": {
   "3": [
    1,
    0
   ],
   "4": [
    2,
    0
   ]
  },
  "id": "05",
  "layout": "trend",
  "filter": "PD band",
  "options": [
   "01 to 12%",
   "02 to 20%",
   "03 to 35%",
   "04 to 100%"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/measures.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "0.00%",
   "0.00%"
  ],
  "dax": {
   "Bands Accounts": "SUM('Bands'[Input Bands Accounts])",
   "Bands Events": "SUM('Bands'[Input Bands Events])",
   "Bands Expected": "SUM('Bands'[Input Bands Expected])",
   "Bands Actual rate": "DIVIDE(SUM('Bands'[Input Bands Events]), SUM('Bands'[Input Bands Accounts]))",
   "Bands Mean PD": "DIVIDE(SUM('Bands'[Input Bands Expected]), SUM('Bands'[Input Bands Accounts]))"
  }
 },
 {
  "name": "Cutoff",
  "title": "How fragile is the 16% cutoff?",
  "vn": "Ngưỡng 16% chịu được tổn thất đến đâu?",
  "scope": "UCI   /   PRICE SLOPE 0.8   /   SIMULATED UNITS",
  "src": "measures.json",
  "dims": [
   "Loss severity"
  ],
  "metrics": [
   "Selected",
   "Defaults",
   "Net units",
   "Loss units",
   "Event rate"
  ],
  "rows": [
   [
    "35%",
    3709,
    408,
    164.9049807103165,
    142.79999999999998,
    0.11000269614451334
   ],
   [
    "55%",
    3709,
    408,
    83.30498071031644,
    224.4,
    0.11000269614451334
   ],
   [
    "75%",
    3709,
    408,
    1.7049807103164731,
    306.0,
    0.11000269614451334
   ]
  ],
  "charts": [
   [
    "Simulated net units",
    2
   ],
   [
    "Cost of defaults",
    3
   ]
  ],
  "cards": [
   0,
   1,
   2
  ],
  "vi": "Với 3.709 tài khoản được chọn, giá trị mô phỏng giảm từ 83,30 xuống 1,70 đơn vị khi LGD tăng từ 55% lên 75%.",
  "headline": "At 75% LGD, four extra defaults in place of good payments would erase the remaining margin.",
  "action": "Chưa đủ cơ sở áp dụng ngưỡng này vào phê duyệt hồ sơ mới. Mẫu gồm chủ thẻ hiện hữu.",
  "anchor": "55%",
  "ratios": {},
  "id": "06",
  "layout": "rail",
  "filter": "Loss severity",
  "options": [
   "35%",
   "55%",
   "75%"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/measures.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "#,0.00",
   "0.00%"
  ],
  "dax": {
   "Cutoff Selected": "VAR pick = SELECTEDVALUE('Cutoff'[Loss severity], \"55%\") RETURN CALCULATE(MAX('Cutoff'[Input Cutoff Selected]), 'Cutoff'[Loss severity] = pick)",
   "Cutoff Defaults": "VAR pick = SELECTEDVALUE('Cutoff'[Loss severity], \"55%\") RETURN CALCULATE(MAX('Cutoff'[Input Cutoff Defaults]), 'Cutoff'[Loss severity] = pick)",
   "Cutoff Net units": "VAR pick = SELECTEDVALUE('Cutoff'[Loss severity], \"55%\") RETURN CALCULATE(MAX('Cutoff'[Input Cutoff Net units]), 'Cutoff'[Loss severity] = pick)",
   "Cutoff Loss units": "VAR pick = SELECTEDVALUE('Cutoff'[Loss severity], \"55%\") RETURN CALCULATE(MAX('Cutoff'[Input Cutoff Loss units]), 'Cutoff'[Loss severity] = pick)",
   "Cutoff Event rate": "VAR pick = SELECTEDVALUE('Cutoff'[Loss severity], \"55%\") RETURN CALCULATE(MAX('Cutoff'[Input Cutoff Event rate]), 'Cutoff'[Loss severity] = pick)"
  }
 },
 {
  "name": "Selection",
  "title": "What is missing from booked loans?",
  "vn": "Mẫu đã giải ngân bỏ sót điều gì?",
  "scope": "LENDINGCLUB   /   2012–14   /   USD AMOUNT BANDS",
  "src": "lc_input.json",
  "dims": [
   "Amount band"
  ],
  "metrics": [
   "Resolved",
   "Bad",
   "Reject records",
   "Issued",
   "Bad rate"
  ],
  "rows": [
   [
    "01 to 5k",
    46500,
    6443,
    1130610,
    46514,
    0.13855913978494624
   ],
   [
    "02 to 10k",
    114437,
    16855,
    651717,
    115094,
    0.1472862797871318
   ],
   [
    "03 to 15k",
    92008,
    16363,
    347805,
    95729,
    0.17784323102338928
   ],
   [
    "04 to 20k",
    70528,
    13517,
    285669,
    73521,
    0.1916543784029038
   ],
   [
    "05 over 20k",
    87801,
    17652,
    616116,
    92952,
    0.20104554617828954
   ]
  ],
  "charts": [
   [
    "Issued and rejection records",
    3,
    2
   ],
   [
    "Event rate on resolved loans",
    4
   ]
  ],
  "cards": [
   0,
   2,
   4
  ],
  "vi": "Trong phép thử che kết quả có chủ đích trên khoản vay 36 tháng năm 2014, tỷ lệ suy ra là 7,96% trong khi nhóm bị che thực tế đạt 27,38%.",
  "headline": "A separate masking test shows selection bias. Actual outcomes for rejected applications remain unknown.",
  "action": "Không dùng số bản ghi từ chối để suy ra tỷ lệ duyệt. Phép thử che dữ liệu chỉ minh họa sai lệch chọn mẫu.",
  "anchor": null,
  "ratios": {
   "4": [
    1,
    0
   ]
  },
  "id": "07",
  "layout": "wide",
  "filter": "Amount band",
  "options": [
   "01 to 5k",
   "02 to 10k",
   "03 to 15k",
   "04 to 20k",
   "05 over 20k"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/lc_input.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0",
   "#,0",
   "0.00%"
  ],
  "dax": {
   "Selection Resolved": "SUM('Selection'[Input Selection Resolved])",
   "Selection Bad": "SUM('Selection'[Input Selection Bad])",
   "Selection Reject records": "SUM('Selection'[Input Selection Reject records])",
   "Selection Issued": "SUM('Selection'[Input Selection Issued])",
   "Selection Bad rate": "DIVIDE(SUM('Selection'[Input Selection Bad]), SUM('Selection'[Input Selection Resolved]))"
  }
 },
 {
  "name": "Pricing",
  "title": "Do higher rates offset credit losses?",
  "vn": "Lãi suất cao có bù được rủi ro?",
  "scope": "LENDINGCLUB   /   2014   /   NOMINAL CASH FLOWS",
  "src": "lc_input.json",
  "dims": [
   "APR band"
  ],
  "metrics": [
   "Loans",
   "Events",
   "Mean rate",
   "Event rate",
   "Cash surplus"
  ],
  "rows": [
   [
    "01 to 8%",
    25274,
    1146,
    0.07023468782147663,
    0.045343040278547124,
    0.07365923668786457
   ],
   [
    "02 to 12%",
    49907,
    4763,
    0.10229981565712226,
    0.09543751377562266,
    0.09060086946077654
   ],
   [
    "03 to 16%",
    61530,
    10116,
    0.13867705184462864,
    0.1644076060458313,
    0.09395958390690787
   ],
   [
    "04 to 20%",
    20038,
    4661,
    0.17702767741291547,
    0.23260804471504143,
    0.08532622819999859
   ],
   [
    "05 over 20%",
    5821,
    1629,
    0.22406229170245662,
    0.27984882322624977,
    0.08874571255136864
   ]
  ],
  "charts": [
   [
    "Rate and events",
    2,
    3
   ],
   [
    "Cash surplus over funding",
    4
   ]
  ],
  "cards": [
   2,
   3,
   4
  ],
  "vi": "Nhóm lãi suất cao nhất có tỷ lệ sự kiện 27,98%. Thặng dư tiền mặt chỉ đạt 8,87%, thấp hơn 9,40% của nhóm giữa.",
  "headline": "The highest rate band trails the middle band on cash surplus. Borrower mix varies across bands.",
  "action": "Thặng dư chưa trừ chi phí vốn, vận hành và giá trị thời gian của tiền. Không kết luận tăng giá làm tăng vỡ nợ.",
  "anchor": "05 over 20%",
  "ratios": {},
  "id": "08",
  "layout": "trend",
  "filter": "APR band",
  "options": [
   "01 to 8%",
   "02 to 12%",
   "03 to 16%",
   "04 to 20%",
   "05 over 20%"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/lc_input.json",
  "formats": [
   "#,0",
   "#,0",
   "0.00%",
   "0.00%",
   "0.00%"
  ],
  "dax": {
   "Pricing Loans": "VAR pick = SELECTEDVALUE('Pricing'[APR band], \"05 over 20%\") RETURN CALCULATE(MAX('Pricing'[Input Pricing Loans]), 'Pricing'[APR band] = pick)",
   "Pricing Events": "VAR pick = SELECTEDVALUE('Pricing'[APR band], \"05 over 20%\") RETURN CALCULATE(MAX('Pricing'[Input Pricing Events]), 'Pricing'[APR band] = pick)",
   "Pricing Mean rate": "VAR pick = SELECTEDVALUE('Pricing'[APR band], \"05 over 20%\") RETURN CALCULATE(MAX('Pricing'[Input Pricing Mean rate]), 'Pricing'[APR band] = pick)",
   "Pricing Event rate": "VAR pick = SELECTEDVALUE('Pricing'[APR band], \"05 over 20%\") RETURN CALCULATE(MAX('Pricing'[Input Pricing Event rate]), 'Pricing'[APR band] = pick)",
   "Pricing Cash surplus": "VAR pick = SELECTEDVALUE('Pricing'[APR band], \"05 over 20%\") RETURN CALCULATE(MAX('Pricing'[Input Pricing Cash surplus]), 'Pricing'[APR band] = pick)"
  }
 },
 {
  "name": "Offers",
  "title": "Who accepted the offer?",
  "vn": "Khách hàng phản hồi hay bên cho vay chấp nhận?",
  "scope": "BPI 2017   /   7,885 DUTCH OFFERS   /   76 MATCHED CELLS",
  "src": "offer_results.json",
  "dims": [
   "Cost group"
  ],
  "metrics": [
   "Implied yield",
   "Returned",
   "Accepted"
  ],
  "rows": [
   [
    "Lower",
    0.04689317187379092,
    0.5772785296187983,
    0.42038078483373886
   ],
   [
    "Higher",
    0.05105979413637326,
    0.5674467439316473,
    0.38677240139729163
   ]
  ],
  "charts": [
   [
    "Returned and accepted events",
    1,
    2
   ],
   [
    "Implied annual yield",
    0
   ]
  ],
  "cards": [
   0,
   1,
   2
  ],
  "vi": "Nhóm chi phí cao hơn có tỷ lệ chấp nhận thấp hơn 3,36 điểm phần trăm. Mức giảm phản hồi 0,98 điểm chưa rõ ràng vì khoảng 95% từ −3,22 đến +1,25 điểm.",
  "headline": "Acceptance falls by 3.36 percentage points. The return-rate interval includes zero.",
  "action": "Tách sự kiện khách gửi lại hồ sơ khỏi quyết định của bên cho vay. Cả hai đều chưa xác nhận giải ngân.",
  "anchor": "Higher",
  "ratios": {},
  "id": "09",
  "layout": "rail",
  "filter": "Cost group",
  "options": [
   "Lower",
   "Higher"
  ],
  "default": "All",
  "source": "https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/offer_results.json",
  "formats": [
   "0.00%",
   "0.00%",
   "0.00%"
  ],
  "dax": {
   "Offers Implied yield": "VAR pick = SELECTEDVALUE('Offers'[Cost group], \"Higher\") RETURN CALCULATE(MAX('Offers'[Input Offers Implied yield]), 'Offers'[Cost group] = pick)",
   "Offers Returned": "VAR pick = SELECTEDVALUE('Offers'[Cost group], \"Higher\") RETURN CALCULATE(MAX('Offers'[Input Offers Returned]), 'Offers'[Cost group] = pick)",
   "Offers Accepted": "VAR pick = SELECTEDVALUE('Offers'[Cost group], \"Higher\") RETURN CALCULATE(MAX('Offers'[Input Offers Accepted]), 'Offers'[Cost group] = pick)"
  }
 }
]