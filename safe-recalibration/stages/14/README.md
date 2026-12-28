# GD14 · Anytime Learning with Hidden Feedback Schedules

[English manuscript](manuscript.pdf) · [LaTeX](manuscript.tex) · [Phản biện tiếng Việt](REVIEW.md) · [Giao thức](protocol.md) · [Nguồn](references.csv)

Bản nghiên cứu ngày 29/12/2026, chưa bình duyệt. Định lý 1 phân biệt hai miền hành động tại m=2. Mệnh đề 6 cho phép quy giản khi chia giai đoạn theo độ phức tạp. Mệnh đề 12 và Định lý 13 cho cận dưới giải tích của giá lịch ẩn. Không có dữ liệu tài chính mới.

## Tái lập

Dùng Linux và Python 3.12. Giữ các giai đoạn cạnh nhau và bật assert. Từ thư mục này chạy

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Để kiểm tra toàn bộ thử nghiệm cũ, chạy thêm bash ../13/reproduce.sh. Để biên dịch bản thảo bằng pdfLaTeX dùng bash build.sh trong bản sao riêng. Thời điểm biên dịch làm thay đổi mã băm PDF. Khác biệt giữa các nền tảng có thể ảnh hưởng những chữ số cuối trong tệp số thực.

| Tệp | Nội dung |
|---|---|
| small_cap.py | SmallCap(K,m) cho 1 ≤ m ≤ 2. update(x,releases) dùng chỉ số từ 0, mỗi sự kiện gồm chỉ số phát hành và nhãn vừa về. Miền m > 2 dùng Stream(K,m,h) ở ../13/anytime.py. |
| stress.py | Thay phần tương lai chưa quan sát, kiểm tra số lượt nghỉ và ngân sách của bộ so sánh 0. Kiểm tra sổ một chiều và bình phương có trọng số ở thuật toán GD13. |
| stopping.py | Dùng phân số để kẹp nghiệm và hằng số. Đếm đường đi dừng bằng số nguyên. Cột floor_times_1e9 làm tròn xuống, cột ratio để đọc nhanh. |
| independently.py | Dựng lịch sử quan sát từ đầu cho bảy cấu hình khối có lượt lấp đuôi và kiểm tra đẳng thức phần dư theo từng tọa độ. |
| checks.py | Duyệt cấu hình hữu hạn của sổ, lịch khối, hệ số giá và tham số giai đoạn. separation.csv tính các cận giải tích trên họ lịch ví dụ. |

Thư viện tham khảo riêng có 12 PDF của 11 công trình, gồm hai phiên bản bài Harvey và cộng sự. Nguồn và mã băm lưu ở references.csv. Nhật ký và kết quả cũ được giữ nguyên ở từng giai đoạn. Không dựa vào kiểm thử hữu hạn để khẳng định định lý đã qua thẩm định ngoài nhóm.
