# GD11 · The Price of Hidden Feedback Schedules

[Bản thảo tiếng Anh](manuscript.pdf) · [LaTeX](manuscript.tex) · [Phản biện tiếng Việt](REVIEW.md) · [Giao thức](protocol.md) · [Danh mục PDF](references.csv) · [Chứng chỉ](results/prices.csv)

Bản thảo nghiên cứu ngày 29/12/2026, chưa bình duyệt. Với k = floor(log₂ K), b = min(h,T), bài đề xuất bậc minimax đồng thời cho mỗi lịch d bằng tổng hai thành phần dưới đây, chặn ở T và nhân đơn vị ngân sách β.

- Thành phần thông tin là cực đại trên phân phối p của tổng min(1, √(k p(Iᵢ))) theo các khoảng chờ Iᵢ.
- Thành phần số dư là min(b√k, √(bT)).

Chiều dưới áp dụng với m≥10, chiều trên m≥1. Chính sách ở định lý mới tồn tại theo từng chân trời, có thể phải dùng bảng lịch sử rất lớn. Không đồng nhất nó với thuật toán thực thi GD10. Trò chơi nhị phân cho P₄=7/6, P₅=8/7, P₆=46/39, P₇=52/45. Dãy hội tụ tới supremum, ít nhất 46/39, chưa có giá trị giới hạn chính xác.

## Tái lập

Giữ thư mục 10 bên cạnh 11. Dùng Linux Python 3.12. Các lệnh sau chạy từ thư mục 11. Không dùng tùy chọn -O vì chứng chỉ được kiểm tra bằng assert.

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Riêng hai lệnh `python prices.py 7` và `python independent.py` chỉ cần thư viện chuẩn. Cả hai dùng tệp đã lưu. Muốn tìm nghiệm mới, chạy `python prices.py 7 --build` trong bản sao riêng. Bộ giải có thể chọn chứng chỉ khác. Tệp số thực có thể khác chữ số cuối tùy môi trường. Kiểm tra bằng phân số không dùng ngưỡng sai số.

Để biên dịch bản thảo, chạy `bash build.sh` với TeX Live có pdflatex hoặc tải manuscript.tex lên Overleaf. Tệp tự chứa tài liệu tham khảo. Bản PDF biên dịch lại có thể khác mã băm do metadata. Dùng bản sao riêng để giữ nguyên kho kiểm toán.

## Bằng chứng và mã nguồn

- [prices.py](prices.py) dùng đối xứng dấu để giảm quy mô LP. Dữ liệu price1.json.gz đến price7.json.gz trong [results](results) chứa phương án hành động và trọng số đối ngẫu dạng phân số cho mọi lịch và bài toán chung.
- [independent.py](independent.py) kiểm tra lại các chứng chỉ bằng trò chơi gốc và số nguyên. [prices.csv](results/prices.csv) đếm cả hai hướng dấu. Bảng 1 trong bài đếm một nửa theo đối xứng.
- [audit.py](audit.py) gọi lựa chọn hướng GD10 rồi tính lại phần dư và các hệ số từ đầu. [audit.csv](results/audit.csv) là kiểm thử hữu hạn. [replay.csv](results/replay.csv) tính lại chênh lệch GD10 trừ GD9 tại β=1 từ chỉ số đã lưu. Không phải chạy thực nghiệm tài chính mới.
- [posterior.py](posterior.py) thử 30 cấu hình hậu nghiệm biết phân phối, mỗi cấu hình 128 đường đi tổng hợp. [posterior.csv](results/posterior.csv) báo cáo theo kỳ vọng trên từng cây. Các trường motion, local và transform là tổng biến thiên qua khoảng, tổng căn thông tin có chặn và cực đại tuyệt đối của biến đổi martingale. skips là số lượt nghỉ trung bình. Có cấu hình gần như nghỉ toàn bộ.
- [scales.py](scales.py) kiểm tra biểu thức ở các họ lịch đặc biệt. [scales.csv](results/scales.csv) dùng k theo bit. [weighted_search.py](weighted_search.py) là tìm kiếm thăm dò bằng số thực cho trọng số khác nhau, không dùng để xác nhận giá trị chính xác.
- Không phân phối lại PDF của bên thứ ba trên GitHub. Tệp [references.csv](references.csv) cung cấp URL, trang dùng và SHA-256.
