# GD12 · Learning with Hidden Feedback Schedules

[English manuscript](manuscript.pdf) · [LaTeX](manuscript.tex) · [Phản biện](REVIEW.md) · [Giao thức](protocol.md) · [Nguồn](references.csv)

Ngày 29/12/2026. Bản thảo đang thẩm định. Mục 3–4 thay bảng minimax của GD11 bằng thuật toán dùng lịch sử đến hiện tại, cho chân trời đã biết. Cận khớp theo K khi m cố định từ 10 trở lên trong mô hình số thực. Khoảng giá lịch ẩn 21848/18311 ≤ P∞ ≤ π√2 thuộc trò chơi hai bit. Chưa có kết luận về giá chính xác ở T=8 hoặc giới hạn.

## Tái lập

Giữ các giai đoạn 08–11 cạnh thư mục này. Dùng Python 3.12, Linux, không tắt assert. Các lệnh sau chạy từ thư mục 12.

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Bản PDF đã biên dịch. Chạy bash build.sh nếu cần biên dịch lại với pdfLaTeX. Thời điểm biên dịch làm thay đổi mã băm PDF. Bản dựng số có thể khác chữ số cuối giữa các nền tảng.

| Tệp | Vai trò |
|---|---|
| efficient.py | Causal.issue nhận bước hiện tại và các nhãn vừa về. simulate tạo sự kiện, sau đó kiểm tra phí và các bất đẳng thức trên toàn bộ đường chạy. |
| audit.py | Chạy dữ liệu tổng hợp và ba bảng GD10. comparison.csv lưu các mốc cũ và GD12. prefix là mức dùng ngân sách cao nhất kể cả dự phòng. trace.csv.gz lưu từng lượt của GD12. stress.csv có các kiểm tra nhân quả. |
| robustness.py | Đối chiếu GD10, GD10 nghỉ 26 lượt và trần từng kỳ, lấy mẫu theo khối. hostile.csv chỉ kiểm tra bộ giữ tiền. |
| identities.py | Dựng lại trạng thái từ đầu và kiểm tra bất đẳng thức chuyển động trên 64 phân phối. Xem lag.csv và laws.csv. |
| price_search.py | python price_search.py kiểm tra chứng chỉ. python price_search.py 8 tìm lại tập con trong bản sao riêng. Bộ giải có thể chọn hỗ trợ khác. audit.py gọi thêm bộ kiểm tra thứ hai. |

Giao thức nội bộ được lưu trước khi tính. Bổ sung sau khi xem kết quả gồm đối chứng nghỉ 26 kỳ, bootstrap ghép cặp, phép thử giữ tiền riêng và kiểm tra lại các đại lượng trung gian. Bảng GD10 được dùng lại, không tải thêm hồ sơ cá nhân. Mười PDF nguồn kế thừa được giữ trong thư viện riêng. Chi tiết nguồn dữ liệu tại [GD10](../10/README.md). Kết quả có tính nghiên cứu.
