const creditStudy=[
 {
  "title": "Does recalibration hold up?",
  "scope": "MORTGAGES   /   FOUR-MONTH D3+",
  "src": "temporal",
  "dims": [
   "Vintage"
  ],
  "metrics": [
   "Loans",
   "Events",
   "Original",
   "Adjusted",
   "Raw OE",
   "Adjusted OE",
   "AUC",
   "PSI"
  ],
  "rows": [
   [
    "2021Q2",
    956195,
    1538,
    2817.7886656929245,
    1745.7841387335104,
    0.5458180802291941,
    0.8809794784340717,
    0.7995957110436682,
    0.07098324696670466
   ],
   [
    "2021Q4",
    857015,
    1341,
    2646.5010547776246,
    1674.423585499771,
    0.5067067695209067,
    0.8008726176654969,
    0.797266861688565,
    0.06691486194887239
   ]
  ],
  "charts": [
   [
    "Event counts by vintage",
    1,
    2,
    3
   ],
   [
    "Observed / expected",
    4,
    5
   ]
  ],
  "headline": "Keep the adjustment as a challenger. Both vintages still show excess predicted events.",
  "vi": "Giữ mô hình hiệu chỉnh để đối chiếu. Trong 2021Q4, dự báo giảm từ 2.647 xuống 1.674 sự kiện nhưng thực tế chỉ có 1.341.",
  "action": "So sánh hai kỳ theo O/E và kiểm tra lại sai lệch ở từng nhóm điểm trước khi áp dụng.",
  "id": "01",
  "layout": "wide",
  "filter": "Vintage",
  "options": [
   "2021Q2",
   "2021Q4"
  ],
  "default": "All",
  "cards": [
   1,
   2,
   3
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/temporal.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "#,0.00",
   "0.000",
   "0.000",
   "0.0000",
   "0.0000"
  ],
  "group": "Vintage",
  "dax": {
   "Validation Loans": "SUM('Validation'[Input Validation Loans])",
   "Validation Events": "SUM('Validation'[Input Validation Events])",
   "Validation Original": "SUM('Validation'[Input Validation Original])",
   "Validation Adjusted": "SUM('Validation'[Input Validation Adjusted])",
   "Validation Raw OE": "DIVIDE(SUM('Validation'[Input Validation Events]), SUM('Validation'[Input Validation Original]))",
   "Validation Adjusted OE": "DIVIDE(SUM('Validation'[Input Validation Events]), SUM('Validation'[Input Validation Adjusted]))",
   "Validation AUC": "SELECTEDVALUE('Validation'[Input Validation AUC])",
   "Validation PSI": "SELECTEDVALUE('Validation'[Input Validation PSI])"
  }
 },
 {
  "title": "When the mortgage cycle turned",
  "scope": "MORTGAGES   /   FIRST D3 WITHIN 12 MONTHS",
  "src": "historical_results",
  "dims": [
   "Cohort"
  ],
  "metrics": [
   "Loans",
   "Observed",
   "Expected",
   "OE",
   "AUC",
   "Payoffs",
   "Brier"
  ],
  "rows": [
   [
    "2015Q1",
    355950,
    374,
    815.3014652237711,
    0.45872602460900813,
    0.7112562651979062,
    16244,
    0.0010510422277665707
   ],
   [
    "2017Q1",
    287336,
    1520,
    1073.2608880685439,
    1.4162446585894082,
    0.5804380921641895,
    18959,
    0.005260641127514573
   ],
   [
    "2019Q1",
    280613,
    776,
    1585.409790681901,
    0.4894633580294937,
    0.6246290329954673,
    59360,
    0.0027687317751641538
   ],
   [
    "2020Q1",
    517496,
    16197,
    866.7208561656153,
    18.68767768166529,
    0.5388943744651714,
    124271,
    0.0311653207100105
   ]
  ],
  "charts": [
   [
    "First D3 events",
    1,
    2
   ],
   [
    "Observed / expected",
    3
   ]
  ],
  "headline": "2020Q1 recorded 16,197 D3 events against 867 expected. Reassess calibration across cycles.",
  "vi": "Tỷ số thực tế trên dự báo tăng từ 0,489 ở 2019Q1 lên 18,69 ở 2020Q1. D3 là chậm ít nhất ba kỳ thanh toán.",
  "action": "Theo dõi riêng khoản tất toán và các trường hợp rời mẫu. Không ghép nhãn D3 với FM12.",
  "id": "02",
  "layout": "rail",
  "filter": "Cohort",
  "options": [
   "2015Q1",
   "2017Q1",
   "2019Q1",
   "2020Q1"
  ],
  "default": "All",
  "cards": [
   1,
   2,
   3
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/historical_results.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "0.000",
   "0.0000",
   "#,0",
   "0.000000"
  ],
  "group": "Cohort",
  "dax": {
   "Historical Loans": "SUM('Historical'[Input Historical Loans])",
   "Historical Observed": "SUM('Historical'[Input Historical Observed])",
   "Historical Expected": "SUM('Historical'[Input Historical Expected])",
   "Historical OE": "DIVIDE(SUM('Historical'[Input Historical Observed]), SUM('Historical'[Input Historical Expected]))",
   "Historical AUC": "SELECTEDVALUE('Historical'[Input Historical AUC])",
   "Historical Payoffs": "SUM('Historical'[Input Historical Payoffs])",
   "Historical Brier": "SELECTEDVALUE('Historical'[Input Historical Brier])"
  }
 },
 {
  "title": "Ranking versus calibration",
  "scope": "FM12   /   PUBLISHER DEFAULT FLAG",
  "src": "fm12_result",
  "dims": [
   "Sample"
  ],
  "metrics": [
   "Loans",
   "Observed",
   "Expected",
   "OE",
   "AUC",
   "Bad rate",
   "Brier",
   "Constant Brier"
  ],
  "rows": [
   [
    "OOS test",
    232515,
    596,
    597.2476037605483,
    0.997911077829877,
    0.7262598423408126,
    0.0025632754876029505,
    0.0025514544699757457,
    0.002556705137097633
   ],
   [
    "OOT test",
    352788,
    926,
    1037.261044873402,
    0.8927357337641255,
    0.7414562917749035,
    0.0026248058323979275,
    0.002612949971398284,
    0.0026179207255153823
   ]
  ],
  "charts": [
   [
    "Default count",
    1,
    2
   ],
   [
    "Brier score vs constant forecast",
    6,
    7
   ]
  ],
  "headline": "Later AUC reached 0.7415 while the model predicted 1,037 defaults against 926 observed.",
  "vi": "Khả năng xếp hạng tốt hơn ở tập kiểm định theo thời gian, nhưng O/E giảm từ 0,998 xuống 0,893.",
  "action": "Đối chiếu AUC và Brier với mô hình hằng số. FM12 chỉ dùng nhóm có điểm ban đầu dưới 730.",
  "id": "03",
  "layout": "wide",
  "filter": "Sample",
  "options": [
   "OOS test",
   "OOT test"
  ],
  "default": "All",
  "cards": [
   0,
   1,
   2
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/fm12_result.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "0.000",
   "0.0000",
   "0.00%",
   "0.000000",
   "0.000000"
  ],
  "group": "Sample",
  "dax": {
   "Benchmark Loans": "SUM('Benchmark'[Input Benchmark Loans])",
   "Benchmark Observed": "SUM('Benchmark'[Input Benchmark Observed])",
   "Benchmark Expected": "SUM('Benchmark'[Input Benchmark Expected])",
   "Benchmark OE": "DIVIDE(SUM('Benchmark'[Input Benchmark Observed]), SUM('Benchmark'[Input Benchmark Expected]))",
   "Benchmark AUC": "SELECTEDVALUE('Benchmark'[Input Benchmark AUC])",
   "Benchmark Bad rate": "DIVIDE(SUM('Benchmark'[Input Benchmark Observed]), SUM('Benchmark'[Input Benchmark Loans]))",
   "Benchmark Brier": "SELECTEDVALUE('Benchmark'[Input Benchmark Brier])",
   "Benchmark Constant Brier": "SELECTEDVALUE('Benchmark'[Input Benchmark Constant Brier])"
  }
 },
 {
  "title": "Where the forecast misses",
  "scope": "MORTGAGES   /   FOUR-MONTH D3+ BY SCORE BAND",
  "src": "temporal",
  "dims": [
   "Band",
   "Vintage"
  ],
  "metrics": [
   "Loans",
   "Events",
   "Adjusted",
   "Original",
   "Adjusted OE",
   "Event rate"
  ],
  "rows": [
   [
    "B01",
    "2021Q2",
    179012,
    104,
    90.68192926503116,
    172.44348234780313,
    1.1468657630347148,
    0.0005809666391079928
   ],
   [
    "B02",
    "2021Q2",
    100452,
    63,
    63.97662902031949,
    121.64638456080932,
    0.9847345970665428,
    0.0006271652132361725
   ],
   [
    "B03",
    "2021Q2",
    90599,
    56,
    64.5364512635283,
    122.70251759620493,
    0.8677266707977087,
    0.000618108367642027
   ],
   [
    "B04",
    "2021Q2",
    88928,
    54,
    69.80321814031281,
    132.70748089201925,
    0.7736033013757839,
    0.0006072328175602735
   ],
   [
    "B05",
    "2021Q2",
    87142,
    77,
    75.07626097587624,
    142.72254404682104,
    1.0256237990427082,
    0.0008836152486745772
   ],
   [
    "B06",
    "2021Q2",
    86676,
    54,
    82.06373057587628,
    155.99395320638516,
    0.6580251667948668,
    0.0006230098297106465
   ],
   [
    "B07",
    "2021Q2",
    87970,
    53,
    92.38515308526874,
    175.59739682044307,
    0.5736852538533176,
    0.0006024781175400705
   ],
   [
    "B08",
    "2021Q2",
    84840,
    73,
    100.60942741999153,
    191.20582845139012,
    0.7255781279349035,
    0.0008604431871758604
   ],
   [
    "B09",
    "2021Q2",
    81940,
    73,
    114.93440368073914,
    218.3867609279608,
    0.6351448971082402,
    0.0008908957773980961
   ],
   [
    "B10",
    "2021Q2",
    68636,
    931,
    991.716935306567,
    1384.3823168430877,
    0.938775941859057,
    0.013564310274491521
   ],
   [
    "B01",
    "2021Q4",
    159508,
    90,
    80.88962608728953,
    153.8220471972993,
    1.1126272224682965,
    0.0005642350226947864
   ],
   [
    "B02",
    "2021Q4",
    89970,
    56,
    57.303566052899846,
    108.95809280200632,
    0.9772515718882755,
    0.0006224296987884851
   ],
   [
    "B03",
    "2021Q4",
    81472,
    45,
    58.03637580312535,
    110.34398644092522,
    0.7753757772995997,
    0.0005523369992144541
   ],
   [
    "B04",
    "2021Q4",
    79962,
    55,
    62.752239266249376,
    119.30242036103473,
    0.8764627468773241,
    0.0006878267176909032
   ],
   [
    "B05",
    "2021Q4",
    78128,
    49,
    67.32384035709741,
    127.98490671565938,
    0.7278253845902943,
    0.0006271759164448085
   ],
   [
    "B06",
    "2021Q4",
    76590,
    58,
    72.51756088922302,
    137.84775013290485,
    0.7998062715953743,
    0.0007572790181485834
   ],
   [
    "B07",
    "2021Q4",
    75386,
    47,
    79.13104595629464,
    150.40525057147937,
    0.5939514564986145,
    0.0006234579364868809
   ],
   [
    "B08",
    "2021Q4",
    73895,
    73,
    87.69433260676641,
    166.66086817964538,
    0.8324369184419494,
    0.0009878882197712972
   ],
   [
    "B09",
    "2021Q4",
    74842,
    77,
    105.11583254345838,
    199.73017563012567,
    0.7325252356077343,
    0.0010288340771224713
   ],
   [
    "B10",
    "2021Q4",
    67262,
    791,
    1003.6591659373672,
    1371.445556746544,
    0.7881161522211036,
    0.011759983348696143
   ]
  ],
  "charts": [
   [
    "Observed and adjusted events",
    1,
    2
   ],
   [
    "Observed / adjusted by band",
    4
   ]
  ],
  "headline": "The lowest band exceeded its forecast in both vintages. Test band calibration before another across-the-board adjustment.",
  "vi": "Ở 2021Q2, nhóm điểm cao nhất tập trung 931 trong 1.538 sự kiện. Nhóm thấp nhất lại bị dự báo thiếu.",
  "action": "Chọn từng kỳ và từng nhóm để kiểm tra độ dốc hiệu chỉnh. Tỷ lệ được tính lại theo tổng số khoản.",
  "id": "04",
  "layout": "rail",
  "filter": "Vintage",
  "options": [
   "2021Q2",
   "2021Q4"
  ],
  "default": "2021Q4",
  "cards": [
   0,
   1,
   4
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/temporal.json",
  "formats": [
   "#,0",
   "#,0",
   "#,0.00",
   "#,0.00",
   "0.000",
   "0.00%"
  ],
  "group": "Band | Vintage",
  "dax": {
   "Calibration Loans": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(SUM('Calibration'[Input Calibration Loans]), 'Calibration'[Vintage] = chosen)",
   "Calibration Events": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(SUM('Calibration'[Input Calibration Events]), 'Calibration'[Vintage] = chosen)",
   "Calibration Adjusted": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(SUM('Calibration'[Input Calibration Adjusted]), 'Calibration'[Vintage] = chosen)",
   "Calibration Original": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(SUM('Calibration'[Input Calibration Original]), 'Calibration'[Vintage] = chosen)",
   "Calibration Adjusted OE": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(DIVIDE(SUM('Calibration'[Input Calibration Events]), SUM('Calibration'[Input Calibration Adjusted])), 'Calibration'[Vintage] = chosen)",
   "Calibration Event rate": "VAR chosen = SELECTEDVALUE('Calibration'[Vintage], \"2021Q4\") RETURN CALCULATE(DIVIDE(SUM('Calibration'[Input Calibration Events]), SUM('Calibration'[Input Calibration Loans])), 'Calibration'[Vintage] = chosen)"
  }
 },
 {
  "title": "Delinquency migration",
  "scope": "MORTGAGES   /   COMMON LOAN AGES 01–11",
  "src": "portfolio",
  "dims": [
   "Age",
   "Vintage"
  ],
  "metrics": [
   "D0 roll",
   "D1 roll",
   "Cure rate",
   "D3 share",
   "Net flow",
   "Missing"
  ],
  "rows": [
   [
    "M01",
    "2020Q2",
    0.005806330162122401,
    0.29476938933264624,
    0.6408692337018681,
    0.0,
    293,
    262
   ],
   [
    "M02",
    "2020Q2",
    0.0040262933610243044,
    0.3072193922360794,
    0.5035007984277116,
    5.934064985564038e-05,
    -400,
    276
   ],
   [
    "M03",
    "2020Q2",
    0.0032938040432400543,
    0.3065326633165829,
    0.370360724052611,
    0.0017843329714831739,
    171,
    360
   ],
   [
    "M04",
    "2020Q2",
    0.0030870010055055004,
    0.31272829446473727,
    0.3005563462284901,
    0.0030478416127024343,
    480,
    332
   ],
   [
    "M05",
    "2020Q2",
    0.00291716327632924,
    0.308775082359988,
    0.263138370223816,
    0.0038875733689611278,
    486,
    376
   ],
   [
    "M06",
    "2020Q2",
    0.0035100586756077116,
    0.29519019176359634,
    0.24777183600713013,
    0.004619482144206808,
    997,
    356
   ],
   [
    "M07",
    "2020Q2",
    0.0028132514649919457,
    0.2310212998361551,
    0.28678466717341733,
    0.005179767378206172,
    -231,
    439
   ],
   [
    "M08",
    "2020Q2",
    0.0022743995453593756,
    0.23826714801444043,
    0.25894085281980744,
    0.005571020745983951,
    -358,
    335
   ],
   [
    "M09",
    "2020Q2",
    0.0022078434157774473,
    0.23158323158323157,
    0.23503434739941118,
    0.005871826146418587,
    -113,
    381
   ],
   [
    "M10",
    "2020Q2",
    0.0020471443086763673,
    0.20518453427065025,
    0.23085743406803413,
    0.006038456016673515,
    -174,
    332
   ],
   [
    "M11",
    "2020Q2",
    0.002524847809551429,
    0.20833333333333334,
    0.22735156771180787,
    0.006075488766897532,
    281,
    346
   ],
   [
    "M01",
    "2020Q4",
    0.004550423386188433,
    0.20367068694284216,
    0.7242281527995814,
    0.0,
    -1163,
    312
   ],
   [
    "M02",
    "2020Q4",
    0.0030969686197963773,
    0.17692672891280267,
    0.6808894230769231,
    9.375835035307831e-06,
    -1727,
    354
   ],
   [
    "M03",
    "2020Q4",
    0.0022407610879921474,
    0.17915381225209343,
    0.5886960528336661,
    0.0006393031361066205,
    -984,
    361
   ],
   [
    "M04",
    "2020Q4",
    0.0020673477371967995,
    0.20095980803839233,
    0.4702633032590683,
    0.0009597569662883402,
    67,
    313
   ],
   [
    "M05",
    "2020Q4",
    0.002200658849503484,
    0.21175706398181227,
    0.4101186063750927,
    0.0012594935809258185,
    562,
    414
   ],
   [
    "M06",
    "2020Q4",
    0.002257706170530741,
    0.17483159828536435,
    0.41814461118690316,
    0.0015050106034837972,
    373,
    275
   ],
   [
    "M07",
    "2020Q4",
    0.002357992084632797,
    0.17620884010679325,
    0.39686939507581936,
    0.001696171052388647,
    489,
    335
   ],
   [
    "M08",
    "2020Q4",
    0.0023215875842768096,
    0.17618913594145794,
    0.3804247460757156,
    0.001839693579080056,
    375,
    319
   ],
   [
    "M09",
    "2020Q4",
    0.0023249441666762954,
    0.1769338959212377,
    0.35994043186895014,
    0.002005159407300159,
    400,
    296
   ],
   [
    "M10",
    "2020Q4",
    0.002406126812320438,
    0.1646641179683233,
    0.35924549871391825,
    0.0021712812967572765,
    367,
    234
   ],
   [
    "M11",
    "2020Q4",
    0.0025819278563579866,
    0.13253652058432935,
    0.3686973338858958,
    0.0023236330607317767,
    388,
    265
   ],
   [
    "M01",
    "2021Q2",
    0.0043486157927195,
    0.1425866313198258,
    0.7747304709665217,
    0.0,
    22,
    226
   ],
   [
    "M02",
    "2021Q2",
    0.0033904913225431513,
    0.1708185053380783,
    0.6712901387041611,
    5.211579713196345e-06,
    -298,
    211
   ],
   [
    "M03",
    "2021Q2",
    0.003249489515679311,
    0.16522911051212938,
    0.5687436159346272,
    0.000395248260751222,
    316,
    225
   ],
   [
    "M04",
    "2021Q2",
    0.003319058154068742,
    0.16433566433566432,
    0.522120444357825,
    0.0007823644372945901,
    473,
    213
   ],
   [
    "M05",
    "2021Q2",
    0.0034240220223255994,
    0.16143151390319257,
    0.48927662668120686,
    0.0009815032497140358,
    537,
    268
   ],
   [
    "M06",
    "2021Q2",
    0.004289168485470963,
    0.1685171477917592,
    0.46802766998481526,
    0.0012417513371684454,
    1235,
    212
   ],
   [
    "M07",
    "2021Q2",
    0.003418832953403013,
    0.1319796954314721,
    0.49943374858437145,
    0.0014574900520945525,
    -362,
    181
   ],
   [
    "M08",
    "2021Q2",
    0.0035723759452772016,
    0.1435655253837072,
    0.44682793245093566,
    0.0016882392118383997,
    349,
    185
   ],
   [
    "M09",
    "2021Q2",
    0.0032850806328022036,
    0.12915129151291513,
    0.44923932124049154,
    0.00190794906340997,
    -70,
    114
   ],
   [
    "M10",
    "2021Q2",
    0.0033235364101841,
    0.13584812623274162,
    0.40533653125468444,
    0.0020887123143260512,
    313,
    57
   ],
   [
    "M11",
    "2021Q2",
    0.0037126571891148616,
    0.14330143540669857,
    0.38829169087739684,
    0.002213139290210683,
    675,
    37
   ]
  ],
  "charts": [
   [
    "Current to worse",
    0
   ],
   [
    "Cure to current",
    2
   ]
  ],
  "headline": "Pooled D0 roll rose from 0.259% in 2020Q4 to 0.358% in 2021Q2. Compare like-for-like loan ages.",
  "vi": "Tỷ lệ chuyển từ trả đúng hạn sang quá hạn tăng ở thế hệ 2021Q2. Một khoản vay có thể xuất hiện ở nhiều tháng.",
  "action": "So sánh 11 tháng tuổi chung. Chọn một thế hệ để đọc tỷ lệ theo tháng, kiểm tra số quan sát thiếu.",
  "id": "05",
  "layout": "trend",
  "filter": "Vintage",
  "options": [
   "2020Q2",
   "2020Q4",
   "2021Q2"
  ],
  "default": "2021Q2",
  "cards": [
   4,
   5
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/portfolio.json",
  "formats": [
   "0.00%",
   "0.00%",
   "0.00%",
   "0.00%",
   "#,0",
   "#,0"
  ],
  "group": "Age | Vintage",
  "dax": {
   "Migration D0 roll": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Migration'[Input Migration D0 roll]), 'Migration'[Vintage] = chosen)",
   "Migration D1 roll": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Migration'[Input Migration D1 roll]), 'Migration'[Vintage] = chosen)",
   "Migration Cure rate": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Migration'[Input Migration Cure rate]), 'Migration'[Vintage] = chosen)",
   "Migration D3 share": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Migration'[Input Migration D3 share]), 'Migration'[Vintage] = chosen)",
   "Migration Net flow": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SUM('Migration'[Input Migration Net flow]), 'Migration'[Vintage] = chosen)",
   "Migration Missing": "VAR chosen = SELECTEDVALUE('Migration'[Vintage], \"2021Q2\") RETURN CALCULATE(SUM('Migration'[Input Migration Missing]), 'Migration'[Vintage] = chosen)"
  }
 },
 {
  "title": "Mortgage loss under stress",
  "scope": "AGE-SIX BALANCES   /   HYPOTHETICAL MACRO PATHS",
  "src": "challenge",
  "dims": [
   "Scenario",
   "Vintage"
  ],
  "metrics": [
   "Loss USD m",
   "LGD",
   "Odds factor",
   "Job shock pp",
   "House price pct"
  ],
  "rows": [
   [
    "1 upside",
    "2020Q2",
    949.9933983325643,
    0.32499999999999996,
    0.83,
    -1,
    0.05
   ],
   [
    "2 central",
    "2020Q2",
    1220.906338032179,
    0.35,
    1.0,
    0,
    0.0
   ],
   [
    "3 recession",
    "2020Q2",
    2335.9307108215457,
    0.425,
    1.5099999999999998,
    3,
    -0.15
   ],
   [
    "1 upside",
    "2020Q4",
    542.4810545217565,
    0.32499999999999996,
    0.83,
    -1,
    0.05
   ],
   [
    "2 central",
    "2020Q4",
    735.9906432015717,
    0.35,
    1.0,
    0,
    0.0
   ],
   [
    "3 recession",
    "2020Q4",
    1608.0860383344416,
    0.425,
    1.5099999999999998,
    3,
    -0.15
   ],
   [
    "1 upside",
    "2021Q2",
    413.69926818557786,
    0.32499999999999996,
    0.83,
    -1,
    0.05
   ],
   [
    "2 central",
    "2021Q2",
    580.5082521248135,
    0.35,
    1.0,
    0,
    0.0
   ],
   [
    "3 recession",
    "2021Q2",
    1345.2803942487283,
    0.425,
    1.5099999999999998,
    3,
    -0.15
   ]
  ],
  "charts": [
   [
    "Illustrative loss · USD m",
    0
   ],
   [
    "Loss given default",
    1
   ]
  ],
  "headline": "2021Q2 loss rises from USD 581m to USD 1,345m in recession. The macro coefficients are assumed.",
  "vi": "Mô phỏng suy thoái đồng thời tăng xác suất chuyển nhóm xấu và LGD. Giá trị tổn thất phụ thuộc giả định.",
  "action": "Kiểm tra cú sốc thất nghiệp và giá nhà. Không sử dụng mô phỏng hồi cứu này để ghi nhận dự phòng.",
  "id": "06",
  "layout": "wide",
  "filter": "Vintage",
  "options": [
   "2020Q2",
   "2020Q4",
   "2021Q2"
  ],
  "default": "2021Q2",
  "cards": [
   0,
   1,
   2
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/challenge.json",
  "formats": [
   "#,0.00",
   "0.00%",
   "0.000",
   "#,0",
   "0.00%"
  ],
  "group": "Scenario | Vintage",
  "dax": {
   "Stress Loss USD m": "VAR chosen = SELECTEDVALUE('Stress'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Stress'[Input Stress Loss USD m]), 'Stress'[Vintage] = chosen)",
   "Stress LGD": "VAR chosen = SELECTEDVALUE('Stress'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Stress'[Input Stress LGD]), 'Stress'[Vintage] = chosen)",
   "Stress Odds factor": "VAR chosen = SELECTEDVALUE('Stress'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Stress'[Input Stress Odds factor]), 'Stress'[Vintage] = chosen)",
   "Stress Job shock pp": "VAR chosen = SELECTEDVALUE('Stress'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Stress'[Input Stress Job shock pp]), 'Stress'[Vintage] = chosen)",
   "Stress House price pct": "VAR chosen = SELECTEDVALUE('Stress'[Vintage], \"2021Q2\") RETURN CALCULATE(SELECTEDVALUE('Stress'[Input Stress House price pct]), 'Stress'[Vintage] = chosen)",
   "Central Stress Loss USD m": "CALCULATE([Stress Loss USD m], 'Stress'[Scenario] = \"2 central\")",
   "Central Stress LGD": "CALCULATE([Stress LGD], 'Stress'[Scenario] = \"2 central\")",
   "Central Stress Odds factor": "CALCULATE([Stress Odds factor], 'Stress'[Scenario] = \"2 central\")"
  }
 },
 {
  "title": "How much loss can we observe?",
  "scope": "D3   /   24-MONTH LOSS COVERAGE",
  "src": "sensitivity",
  "dims": [
   "Cohort"
  ],
  "metrics": [
   "Count coverage",
   "Balance coverage",
   "Unmatched USD m",
   "USD m per pp",
   "Loss at 10 pct",
   "OE"
  ],
  "rows": [
   [
    "2015Q1",
    0.21052631578947367,
    0.16022371420916703,
    55.419071869999996,
    0.55419072,
    0.1272813949403827,
    0.45872602460900813
   ],
   [
    "2017Q1",
    0.08801624915368991,
    0.08593400172718685,
    288.60765509,
    2.88607655,
    0.0981893777470082,
    1.4162446585894082
   ],
   [
    "2019Q1",
    0.04896907216494845,
    0.04426168656048322,
    161.97769289,
    1.61977693,
    0.09700561074628618,
    0.4894633580294937
   ],
   [
    "2020Q1",
    0.002989784901586247,
    0.0025480004273781337,
    3758.84320779,
    37.58843208,
    0.09990063224238319,
    18.68767768166529
   ]
  ],
  "charts": [
   [
    "Coverage by count and balance",
    0,
    1
   ],
   [
    "Sensitivity · USD m per percentage point",
    3
   ]
  ],
  "headline": "Only 36 of 12,041 eligible 2020Q1 balances reconcile. Each assumed loss point changes the total by USD 37.59m.",
  "vi": "Dữ liệu đối soát chỉ bao phủ khoảng 0,25% dư nợ đủ điều kiện của 2020Q1.",
  "action": "Kiểm tra độ nhạy trên phần chưa khớp. Không suy ra LGD trọn đời từ số dư đã đối soát.",
  "id": "07",
  "layout": "rail",
  "filter": "Cohort",
  "options": [
   "2015Q1",
   "2017Q1",
   "2019Q1",
   "2020Q1"
  ],
  "default": "All",
  "cards": [
   2,
   3,
   1
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/sensitivity.json",
  "formats": [
   "0.00%",
   "0.00%",
   "#,0.00",
   "#,0.00",
   "0.00%",
   "0.000"
  ],
  "group": "Cohort",
  "dax": {
   "Coverage Count coverage": "SELECTEDVALUE('Coverage'[Input Coverage Count coverage])",
   "Coverage Balance coverage": "SELECTEDVALUE('Coverage'[Input Coverage Balance coverage])",
   "Coverage Unmatched USD m": "SUM('Coverage'[Input Coverage Unmatched USD m])",
   "Coverage USD m per pp": "SUM('Coverage'[Input Coverage USD m per pp])",
   "Coverage Loss at 10 pct": "SELECTEDVALUE('Coverage'[Input Coverage Loss at 10 pct])",
   "Coverage OE": "SELECTEDVALUE('Coverage'[Input Coverage OE])",
   "Latest coverage": "VAR lastQ = MAX('Coverage'[Cohort]) RETURN CALCULATE([Coverage Balance coverage], 'Coverage'[Cohort] = lastQ)"
  }
 },
 {
  "title": "Lifetime loss by loan size",
  "scope": "LENDINGCLUB   /   2014 VINTAGE   /   36-MONTH TERM",
  "src": "lc_input",
  "dims": [
   "Amount band"
  ],
  "metrics": [
   "Loans",
   "Charged off",
   "Fit PD",
   "Unpaid ratio",
   "Net severity",
   "Forecast USD m",
   "Observed USD m",
   "Loss OE"
  ],
  "rows": [
   [
    "01 ≤5k",
    25217,
    3519,
    0.1343502493399824,
    0.6006836331876863,
    0.8958788809374769,
    6.806564293389865,
    6.928693696499956,
    1.0179428854038295
   ],
   [
    "02 ≤10k",
    57871,
    8496,
    0.1333073474956149,
    0.5802448287179266,
    0.900032749873638,
    32.235311437736755,
    34.489161162299915,
    1.06991865826755
   ],
   [
    "03 ≤15k",
    33752,
    4621,
    0.12761048689138577,
    0.5729255256259903,
    0.8978637807084354,
    28.730261986004358,
    30.061982940300464,
    1.0463525517081897
   ],
   [
    "04 ≤20k",
    21891,
    2867,
    0.1184203973905682,
    0.5684569979235868,
    0.8927830848012097,
    23.84068541341991,
    25.65593383360988,
    1.0761407815552217
   ],
   [
    "05 >20k",
    23839,
    2812,
    0.11011139674378749,
    0.5814440411832907,
    0.8808397512796671,
    36.91090398104251,
    39.80651861849932,
    1.0784487597200003
   ]
  ],
  "charts": [
   [
    "Loss · USD m",
    5,
    6
   ],
   [
    "Observed / forecast",
    7
   ]
  ],
  "headline": "2014 net loss was USD 136.94m vs USD 128.52m forecast. Review the loan-size mix.",
  "vi": "Dùng 2012–2013 làm mẫu ước lượng. Tổn thất của năm 2014 cao hơn dự báo khoảng 6,55%.",
  "action": "Kiểm tra sai lệch theo 5 dải khoản vay. Dư nợ chưa thu hồi là biến đại diện cho EAD.",
  "id": "08",
  "layout": "trend",
  "filter": "Amount band",
  "options": [
   "01 ≤5k",
   "02 ≤10k",
   "03 ≤15k",
   "04 ≤20k",
   "05 >20k"
  ],
  "default": "All",
  "cards": [
   5,
   6,
   7
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/lc_input.json",
  "formats": [
   "#,0",
   "#,0",
   "0.00%",
   "0.00%",
   "0.00%",
   "#,0.00",
   "#,0.00",
   "0.000"
  ],
  "group": "Amount band",
  "dax": {
   "Lifetime Loans": "SUM('Lifetime'[Input Lifetime Loans])",
   "Lifetime Charged off": "SUM('Lifetime'[Input Lifetime Charged off])",
   "Lifetime Fit PD": "SELECTEDVALUE('Lifetime'[Input Lifetime Fit PD])",
   "Lifetime Unpaid ratio": "SELECTEDVALUE('Lifetime'[Input Lifetime Unpaid ratio])",
   "Lifetime Net severity": "SELECTEDVALUE('Lifetime'[Input Lifetime Net severity])",
   "Lifetime Forecast USD m": "SUM('Lifetime'[Input Lifetime Forecast USD m])",
   "Lifetime Observed USD m": "SUM('Lifetime'[Input Lifetime Observed USD m])",
   "Lifetime Loss OE": "DIVIDE(SUM('Lifetime'[Input Lifetime Observed USD m]), SUM('Lifetime'[Input Lifetime Forecast USD m]))"
  }
 },
 {
  "title": "Collections between snapshots",
  "scope": "BONDORA   /   AGE AT FIRST OBSERVATION",
  "src": "v5_input",
  "dims": [
   "Default age"
  ],
  "metrics": [
   "Accounts",
   "EAD EUR m",
   "Start EUR m",
   "End EUR m",
   "Gain EUR m",
   "Improved",
   "Cost records",
   "Cost coverage"
  ],
  "rows": [
   [
    "01 <12m",
    18027,
    43.918784689999995,
    2.04746099,
    12.74936776,
    10.701906769999999,
    12568,
    7207,
    0.399789205081267
   ],
   [
    "02 12–24m",
    20766,
    54.93430834,
    6.07315054,
    15.074930279999998,
    9.001779739999998,
    12241,
    11785,
    0.5675142059135124
   ],
   [
    "03 24–36m",
    10308,
    24.813946459999997,
    4.780119389999999,
    8.31028484,
    3.53016545,
    6575,
    8853,
    0.8588474970896391
   ],
   [
    "04 36m+",
    22078,
    47.897273814600005,
    15.0696540046,
    18.347251624600002,
    3.277597620000001,
    8030,
    22078,
    1.0
   ]
  ],
  "charts": [
   [
    "Principal recovered · EUR m",
    2,
    3
   ],
   [
    "Servicing cost coverage",
    7
   ]
  ],
  "headline": "Principal recoveries grew by EUR 26.51m. Collection dates and costs remain incomplete.",
  "vi": "71.179 khoản có thể so sánh giữa hai lần quan sát. Chỉ có 49.923 khoản đủ dữ liệu biến động chi phí.",
  "action": "Phân tích theo tuổi nợ và độ bao phủ chi phí. Không coi khoản tăng thu hồi là LGD ròng cuối cùng.",
  "id": "09",
  "layout": "wide",
  "filter": "Default age",
  "options": [
   "01 <12m",
   "02 12–24m",
   "03 24–36m",
   "04 36m+"
  ],
  "default": "All",
  "cards": [
   0,
   4,
   7
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/v5_input.json",
  "formats": [
   "#,0",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0.00",
   "#,0",
   "#,0",
   "0.00%"
  ],
  "group": "Default age",
  "dax": {
   "Collections Accounts": "SUM('Collections'[Input Collections Accounts])",
   "Collections EAD EUR m": "SUM('Collections'[Input Collections EAD EUR m])",
   "Collections Start EUR m": "SUM('Collections'[Input Collections Start EUR m])",
   "Collections End EUR m": "SUM('Collections'[Input Collections End EUR m])",
   "Collections Gain EUR m": "SUM('Collections'[Input Collections Gain EUR m])",
   "Collections Improved": "SUM('Collections'[Input Collections Improved])",
   "Collections Cost records": "SUM('Collections'[Input Collections Cost records])",
   "Collections Cost coverage": "DIVIDE(SUM('Collections'[Input Collections Cost records]), SUM('Collections'[Input Collections Accounts]))"
  }
 },
 {
  "title": "Remaining term and discounting",
  "scope": "BONDORA   /   CONTRACTUAL MATURITY",
  "src": "v5_results",
  "dims": [
   "Opening status",
   "Discount"
  ],
  "metrics": [
   "Loans",
   "PD 12m",
   "PD term",
   "Open cases",
   "Loss 12m EUR m",
   "Loss term EUR m",
   "After maturity"
  ],
  "rows": [
   [
    "current",
    "04%",
    23990,
    0.06844518549395581,
    0.11829929137140476,
    10060,
    2.102097665839582,
    3.3412689665757322,
    2123
   ],
   [
    "current",
    "08%",
    23990,
    0.06844518549395581,
    0.11829929137140476,
    10060,
    2.056365141952037,
    3.2241904367460603,
    2123
   ],
   [
    "current",
    "12%",
    23990,
    0.06844518549395581,
    0.11829929137140476,
    10060,
    2.0134348812080454,
    3.1166469188077706,
    2123
   ],
   [
    "overdue",
    "04%",
    3097,
    0.3852114949951566,
    0.43590571520826604,
    633,
    1.4122606519622767,
    1.5861369571103745,
    334
   ],
   [
    "overdue",
    "08%",
    3097,
    0.3852114949951566,
    0.43590571520826604,
    633,
    1.3951623397808899,
    1.5590932420841548,
    334
   ],
   [
    "overdue",
    "12%",
    3097,
    0.3852114949951566,
    0.43590571520826604,
    633,
    1.378997213804347,
    1.533922809111996,
    334
   ]
  ],
  "charts": [
   [
    "Observed default share",
    1,
    2
   ],
   [
    "Discounted loss proxy · EUR m",
    4,
    5
   ]
  ],
  "headline": "Default by original maturity reached 43.59% for overdue loans vs 11.83% for current loans.",
  "vi": "Tỷ lệ vỡ nợ có khác biệt lớn theo tình trạng đầu kỳ. Thiếu ngày đóng khoản vay hạn chế khả năng suy rộng.",
  "action": "Đổi tỷ lệ chiết khấu 4%, 8%, 12% để so sánh tổn thất 12 tháng và đến đáo hạn. Không cộng các kịch bản.",
  "id": "10",
  "layout": "rail",
  "filter": "Discount",
  "options": [
   "04%",
   "08%",
   "12%"
  ],
  "default": "08%",
  "cards": [
   0,
   4,
   5
  ],
  "source": "https://github.com/susayold/credit-risk-parameter-modeling/blob/34312e2/v5_results.json",
  "formats": [
   "#,0",
   "0.00%",
   "0.00%",
   "#,0",
   "#,0.00",
   "#,0.00",
   "#,0.00"
  ],
  "group": "Opening status | Discount",
  "dax": {
   "Maturity Loans": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SUM('Maturity'[Input Maturity Loans]), 'Maturity'[Discount] = chosen)",
   "Maturity PD 12m": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SELECTEDVALUE('Maturity'[Input Maturity PD 12m]), 'Maturity'[Discount] = chosen)",
   "Maturity PD term": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SELECTEDVALUE('Maturity'[Input Maturity PD term]), 'Maturity'[Discount] = chosen)",
   "Maturity Open cases": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SUM('Maturity'[Input Maturity Open cases]), 'Maturity'[Discount] = chosen)",
   "Maturity Loss 12m EUR m": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SUM('Maturity'[Input Maturity Loss 12m EUR m]), 'Maturity'[Discount] = chosen)",
   "Maturity Loss term EUR m": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SUM('Maturity'[Input Maturity Loss term EUR m]), 'Maturity'[Discount] = chosen)",
   "Maturity After maturity": "VAR chosen = SELECTEDVALUE('Maturity'[Discount], \"08%\") RETURN CALCULATE(SUM('Maturity'[Input Maturity After maturity]), 'Maturity'[Discount] = chosen)"
  }
 }
]