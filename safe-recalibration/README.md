# Safe online recalibration under delayed credit labels

**Nghiên cứu hiệu chỉnh rủi ro tín dụng khi nhãn về trễ** · Bản nghiên cứu đang thẩm định · 01/01/2027

[Bản thảo GD33](stages/33/manuscript.pdf) · [LaTeX](stages/33/manuscript.tex) · [Phản biện](stages/33/REVIEW.md) · [Kết quả](stages/33/results) · [Lịch sử cập nhật](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration)

**Cảnh báo GD18.** Mã GD17 dùng số thực binary64 đã vượt ngân sách ở lượt 44 trên một chuỗi hợp lệ. [Tái hiện lỗi](stages/18/results/witness.csv) · [Thuật toán tăng tốc](stages/19/fast.py) · [Benchmark](stages/19/measurements/summary.csv)

GD33 chứng minh cận dưới thông tin bằng Lean và thử quy giản đồng thời. Tổng cộng 122 mệnh đề thành phần. [Phạm vi](stages/33/AUDIT.md) · [Thẩm định tính mới](stages/33/NOVELTY.md) · [Kiểm thử](stages/33/results/tests.json). Chưa có phản biện ngoài, chưa nộp.

## Theo dõi các giai đoạn

Các commit 01–07 nhập lại hồ sơ nghiên cứu đã hoàn thành. Thời gian commit thể hiện thời điểm đưa lên GitHub. Các ghi chú về tình trạng GitHub bên trong báo cáo cũ mô tả thời điểm chạy ban đầu. Hồ sơ ban đầu 00 được bổ sung khi đồng bộ GD8. Các tệp trong thư mục này độc lập với trang portfolio ở nhánh main.

| Giai đoạn | Mục tiêu và kết quả chính | Xem lại | Commit nhập hồ sơ |
|---|---|---|---|
| [00](stages/00) | Kiểm tra chuyển nhóm, đặt câu hỏi và thẩm định CP-LV | [Đề xuất](stages/00/Nghien_cuu_hieu_chinh_rui_ro_tin_dung.pdf) | Nhập cùng GD8 |
| [01](stages/01) | M1–M3, kiểm tra đóng góp của D1/D2 | [PDF](stages/01/report.pdf) · [Chỉ số](stages/01/results/metrics.csv) | [9001b3f8](https://github.com/susayold/credit-risk-portfolio/commit/9001b3f833b60916548eb75a39059a0bb51e5fcb) |
| [02](stages/02) | M4–M5, kiểm soát chuyển giao gây hại | [PDF](stages/02/report.pdf) · [So sánh](stages/02/out/contrasts.csv) | [258a97bd](https://github.com/susayold/credit-risk-portfolio/commit/258a97bd9c6daaa69ac65c6a321021227b8e2f35) |
| [03](stages/03) | M6, tái dựng CP-LV và kiểm tra Freddie Mac | [PDF](stages/03/report.pdf) · [Kết quả](stages/03/out/summary.csv) | [0f4ce179](https://github.com/susayold/credit-risk-portfolio/commit/0f4ce179f124f76d74be4c9a29422ed8bba69739) |
| [04](stages/04) | Điều kiện xảy ra hại và biên sai số–an toàn | [PDF](stages/04/report.pdf) · [Biên](stages/04/out/curves.csv) | [db879969](https://github.com/susayold/credit-risk-portfolio/commit/db87996935740f9270e38e716295ec0d0b3529b1) |
| [05](stages/05) | Sổ dự phòng, regret và Bondora | [PDF](stages/05/report.pdf) · [Kết quả](stages/05/out/summary.csv) | [0b8c74eb](https://github.com/susayold/credit-risk-portfolio/commit/0b8c74eb7ce1ffc243a80ff939a68d229e75df7e) |
| [06](stages/06) | Phản ví dụ trộn trọng số và tách tác dụng co | [PDF](stages/06/report.pdf) · [Bóc tách](stages/06/results/ablation.csv) | [b4fb53d0](https://github.com/susayold/credit-risk-portfolio/commit/b4fb53d072a68888109dd0bc4a5724ff78a1fca5) |
| [07](stages/07) | Cận minimax trễ cố định và co có dừng sớm | [PDF](stages/07/report.pdf) · [Chứng minh](stages/07/PROOF.md) | [087b7b57](https://github.com/susayold/credit-risk-portfolio/commit/087b7b57bb5e88a22114abe6c30c359843ad9af0) |
| [08](stages/08) | Trễ thay đổi, kiểm định SBA và LendingClub | [PDF](stages/08/report.pdf) · [Giao thức](stages/08/protocol.md) | [Lịch sử GD8](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/08) |
| [09](stages/09) | Minimax từng lịch, nhãn bất thường và sổ chung | [PDF](stages/09/report.pdf) · [Chứng minh](stages/09/THEORY.md) | [Lịch sử GD9](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/09) |
| [10](stages/10) | Lịch ẩn, chứng chỉ 7/6, SBA 504 và CFPB | [PDF](stages/10/report.pdf) · [Chứng minh](stages/10/THEORY.md) · [Phản biện](stages/10/REVIEW.md) | [Lịch sử GD10](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/10) |
| [11](stages/11) | Cận theo K, giá lịch ẩn và bản thảo tiếng Anh | [PDF](stages/11/manuscript.pdf) · [LaTeX](stages/11/manuscript.tex) · [Kiểm tra](stages/11/results/prices.csv) | [Lịch sử GD11](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/11) |
| [12](stages/12) | Thuật toán theo K, siết cận P∞ và phản biện giả lập | [PDF](stages/12/manuscript.pdf) · [Mã](stages/12/efficient.py) · [Kết quả](stages/12/results) | [Lịch sử GD12](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/12) |
| [13](stages/13) | Bỏ T, kiểm chứng độc lập bằng mã và biên mới cho P∞ | [PDF](stages/13/manuscript.pdf) · [Mã](stages/13/anytime.py) · [Kiểm tra](stages/13/REVIEW.md) | [Lịch sử GD13](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/13) |
| [14](stages/14) | Ngưỡng m = 2, quy giản và cận giải tích của P∞ | [PDF](stages/14/manuscript.pdf) · [Mã](stages/14/small_cap.py) · [Phản biện](stages/14/REVIEW.md) | [Lịch sử GD14](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/14) |
| [15](stages/15) | Ngưỡng dịch chuyển, martingale và giá ẩn lịch | [PDF](stages/15/manuscript.pdf) · [Mã](stages/15/near.py) · [Phản biện](stages/15/REVIEW.md) | [Lịch sử GD15](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/15) |
| [16](stages/16) | Minimax khi h nhỏ, kiểm toán GD15 và phản ví dụ cho ngưỡng tuổi | [PDF](stages/16/manuscript.pdf) · [Mã](stages/16/posterior.py) · [Phản biện](stages/16/REVIEW.md) | [Lịch sử GD16](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/16) |
| [17](stages/17) | Thuật toán đa thức ba miền và giới hạn quy giản pacing | [PDF](stages/17/manuscript.pdf) · [Mã](stages/17/joint.py) · [Phản biện](stages/17/REVIEW.md) | [2da1d72a](https://github.com/susayold/credit-risk-portfolio/commit/2da1d72ace47d4044dfea58a6e3c19e88579e75b) |
| [18](stages/18) | Lỗi số học GD17, cận bit, benchmark và quy giản nhiều tài nguyên | [PDF](stages/18/manuscript.pdf) · [Mã](stages/18/rational.py) · [Phản biện](stages/18/REVIEW.md) | [a8175ac2](https://github.com/susayold/credit-risk-portfolio/commit/a8175ac2b07123f90f29a6064a46b8220715a6a9) |
| [19](stages/19) | Tăng tốc số hữu tỉ, giá sửa đề xuất và kiểm tra chéo minimax | [PDF](stages/19/manuscript.pdf) · [Mã](stages/19/fast.py) · [Phản biện](stages/19/REVIEW.md) | [e742abcf](https://github.com/susayold/credit-risk-portfolio/commit/e742abcfbb646f6440dadcca056791c6c42fffb5) |
| [20](stages/20) | Kiểm tra Định lý 15 và Mệnh đề 16, quy về hai nhãn và rà soát trích dẫn | [PDF](stages/20/manuscript.pdf) · [Chứng nhận](stages/20/results) · [Ghi chú](stages/20/review_ranges.tsv) | [Lịch sử GD20](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/20) |
| [21](stages/21) | Quy giản một bit, kiểm tra Bellman và rà soát tính mới | [Bản thảo](stages/21/manuscript.pdf) · [Phản biện](stages/21/REVIEW.md) · [Kiểm tra](stages/21/AUDIT.md) | [Lịch sử GD21](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/21) |
| [22](stages/22) | Kiểm tra Bổ đề 7, 9 và Định lý 10, thêm Mệnh đề 17 | [Bản thảo](stages/22/manuscript.pdf) · [Phản biện](stages/22/REVIEW.md) · [Kiểm tra](stages/22/AUDIT.md) | [Lịch sử GD22](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/22) |
| [23](stages/23) | Mở rộng Mệnh đề 17, thẩm định chi phí bit và benchmark | [Bản thảo](stages/23/manuscript.pdf) · [Phản biện](stages/23/REVIEW.md) · [Kiểm tra](stages/23/AUDIT.md) | [Lịch sử GD23](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/23) |
| [24](stages/24) | Giảm số bit, kiểm tra chứng minh và quy giản một phần | [Bản thảo](stages/24/manuscript.pdf) · [Phản biện](stages/24/REVIEW.md) · [Kiểm tra](stages/24/AUDIT.md) | [Lịch sử GD24](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/24) |
| [25](stages/25) | Kiểm tra lưới, quy giản theo sự kiện và đánh giá toàn bài | [Bản thảo](stages/25/manuscript.pdf) · [Phản biện](stages/25/REVIEW.md) · [Kiểm tra](stages/25/AUDIT.md) | [Lịch sử GD25](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/25) |
| [26](stages/26) | Mệnh đề 20, kiểm tra quy giản và benchmark entropy | [Bản thảo](stages/26/manuscript.pdf) · [Phản biện](stages/26/REVIEW.md) · [Kiểm tra](stages/26/AUDIT.md) | [Lịch sử GD26](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/26) |
| [27](stages/27) | Mệnh đề 21, Định lý 22 và benchmark theo sự kiện | [Bản thảo](stages/27/manuscript.pdf) · [Phản biện](stages/27/REVIEW.md) · [Kiểm tra](stages/27/AUDIT.md) | [Lịch sử GD27](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/27) |
| [28](stages/28) | Định lý 23, bộ giải hữu tỉ và đối chiếu ba góc phản biện | [Bản thảo](stages/28/manuscript.pdf) · [Phản biện](stages/28/REVIEW.md) · [Kiểm tra](stages/28/AUDIT.md) | [Lịch sử GD28](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/28) |
| [29](stages/29) | Thử phá bộ giải, rà soát cận minimax và rút gọn bản thảo | [Bản thảo](stages/29/manuscript.pdf) · [Phản biện](stages/29/REVIEW.md) · [Kết quả](stages/29/results/checks.json) | [Lịch sử GD29](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/29) |
| [30](stages/30) | Kiểm chứng Lean và tái dựng chứng minh | [Bản thảo](stages/30/manuscript.pdf) · [Thẩm định](stages/30/REVIEW.md) · [Kiểm chứng](stages/30/lean/Audit.lean) | [Lịch sử GD30](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/30) |
| [31](stages/31) | Kiểm chứng xác suất, minimax, bit và phản biện mô phỏng | [Bản thảo](stages/31/manuscript.pdf) · [Thẩm định](stages/31/REVIEW.md) · [Kiểm chứng](stages/31/lean) | [Lịch sử GD31](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/31) |
| [32](stages/32) | Cận dưới bằng dấu ngẫu nhiên, ghép pha và độ dài bit | [Bản thảo](stages/32/manuscript.pdf) · [Thẩm định](stages/32/REVIEW.md) · [Lean](stages/32/lean) | [Lịch sử GD32](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/32) |
| [33](stages/33) | Chứng minh Rademacher, quy giản và kiểm tra bit | [Bản thảo](stages/33/manuscript.pdf) · [Thẩm định](stages/33/REVIEW.md) · [Lean](stages/33/lean) | [Lịch sử GD33](https://github.com/susayold/credit-risk-portfolio/commits/research/safe-recalibration/safe-recalibration/stages/33) |

## Tái lập

Dùng Linux và Python 3.12. Chạy các giai đoạn cũ trong môi trường riêng theo README từng thư mục. Lệnh dưới đây chỉ cần mạng để tải mã và cài gói, sau đó kiểm tra GD20 tới GD33 từ mã và kết quả đã lưu.

```bash
git clone --single-branch --branch research/safe-recalibration https://github.com/susayold/credit-risk-portfolio.git
cd credit-risk-portfolio/safe-recalibration
python verify.py
python -m venv .venv
source .venv/bin/activate
python -m pip install -r stages/20/requirements.txt
bash stages/20/reproduce.sh
bash stages/21/reproduce.sh
bash stages/22/reproduce.sh
bash stages/23/reproduce.sh
bash stages/24/reproduce.sh
bash stages/25/reproduce.sh
bash stages/26/reproduce.sh
bash stages/27/reproduce.sh
bash stages/28/reproduce.sh
bash stages/29/reproduce.sh
bash stages/30/reproduce.sh
bash stages/31/reproduce.sh
bash stages/32/reproduce.sh
bash stages/33/reproduce.sh
# Để chạy lại Lean, xem stages/33/README.md
python verify.py
```

Mã băm kiểm tra từng byte. Sai khác nền tảng tính số có thể thay đổi chữ số cuối. Giao thức và kết quả gốc được lưu theo giai đoạn. Khi mở giai đoạn mới, ghi giả thiết và giao thức, khóa nguồn và mã băm, lưu mã, bảng kết quả, sai lệch so với kế hoạch, báo cáo và cập nhật chỉ mục bằng một commit riêng. Không đưa hồ sơ khoản vay, thông tin xác thực hoặc tệp tải tạm vào kho.

## Phạm vi sử dụng

[MIT](LICENSE) áp dụng cho phần mã nguồn gốc của nghiên cứu trong thư mục này. Không cấp lại quyền đối với dữ liệu, bài báo của bên thứ ba hay nội dung khác của portfolio. Xem nguồn, điều kiện sử dụng và các hạn chế ở README từng giai đoạn. Kho chứa các báo cáo do dự án lập, bảng tổng hợp và liên kết tài liệu tham khảo. Không dùng kết quả thử nghiệm làm chính sách phê duyệt khoản vay.
