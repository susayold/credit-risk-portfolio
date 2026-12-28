# GD9 · Minimax cho từng lịch và nhãn về muộn bất thường

[Báo cáo](report.pdf) · [Chứng minh đầy đủ](THEORY.md) · [Đối chiếu và phản biện](REVIEW.md) · [4 nguồn](references.csv) · [Giao thức](protocol.md) · [Chỉ số](results/metrics.csv)

Với lịch công bố trước, định lý đề xuất cho bậc β min(T, h+Γ). Khi chưa biết lịch, bộ điều khiển dùng sự kiện nhãn đến, có cận theo C trong THEORY.md. Các nhãn quá cũ được bỏ khỏi phần học, tiền vẫn giữ nguyên đến khi có nhãn thật. Không có tuyên bố tối ưu theo Γ cho bộ điều khiển thứ hai.

## Tái lập

Giữ các thư mục 07 và 08 bên cạnh 09. Với Python 3.12 Linux, từ 09 chạy trong môi trường riêng

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Mã dùng các bảng đếm và các hàm của [GD8](../08/README.md), không cần tải khoản vay. Giao thức nội bộ được ghi trước khi so sánh, dữ liệu đã biết. Phép thử joint và bảng gap được bổ sung sau, mang tính thăm dò. report.py phục vụ dàn trang bằng ReportLab, Matplotlib và IBM Plex Sans, có phần văn bản cố định theo kết quả gốc. Không cần dựng lại PDF. Khi đổi môi trường có thể sai khác chữ số cuối. Không chạy với python -O vì mã có kiểm tra bằng assert. Các trình mô phỏng dùng thời gian bậc hai hoặc cao hơn để dễ kiểm toán, không tối ưu cho triển khai sản xuất.

## Đọc kết quả

- [Lịch](results/schedules.csv) chứa cận dưới và trên số của Γ, tổng chờ S, C (trim_oracle), số nhãn hết hạn, đỉnh số nhãn treo thật và số còn theo dõi sau khi loại. Mã geometry.py tính phủ từ lịch cho schedule. Cột W ở metrics của schedule chỉ là thống kê. Bộ adaptive trong control.py chỉ đọc lịch qua các sự kiện đến, không dùng phủ. keep tắt loại bỏ, gd8 dùng bộ điều khiển cũ, equal trộn đều, cap giới hạn một đơn vị, zero giữ nền.
- [Đầu vào](results/inputs.csv) dùng bp, [trạng thái](results/trace.csv) của ba biến thể tại β=1 theo tháng. Bảy chuyên gia được tính lại theo lịch. Tháng có trọng số bằng nhau. metrics có 7 lịch × 4 β × 7 phương pháp, mae, down và peak theo bp. down là trung bình phần tăng sai số dương so với nền. prefix là tỷ lệ cao nhất của tổng phí có dự phòng trên ngân sách đã cấp. regret so với chuyên gia cố định tốt nhất, đơn vị β. certificate là cận thô hậu nghiệm trước chặn mT, rất lớn. Ô trống khi không áp dụng.
- [Bootstrap](results/bootstrap.csv) ghi adaptive trừ đối chứng. Lấy mẫu lại chênh lệch tháng đã chạy, không huấn luyện lại, khoảng phân vị mô tả 95%, không khẳng định ý nghĩa nhân quả. SBA có 240 tháng kiểm định, LC 24 tháng không nhận được nhãn nào của chính kỳ thử. Trễ mô phỏng trên dữ liệu cũ. Xem [nguồn và giới hạn](../08/README.md).
- [LP](results/lp.csv) vét cạn 120 lịch đã cắt ở T=5, trò chơi con nhị phân. [Cặp lịch](results/pairs.csv) và [khoảng cách hai cận](results/gap.csv) đối chiếu mục 6. [Stress](results/stress.csv) gồm 64 lượt ngẫu nhiên theo hai chế độ có kiểm tra thay nhãn chưa về, 8 lượt buộc co. [Joint](results/joint.csv) kiểm tra riêng việc khóa tiền và kết thúc đợt co dưới 2 lịch × 3 mức h × 2 chuỗi nhãn. Các đường đi này là tổng hợp.
- [references.csv](references.csv) ghi URL, số trang, vị trí dùng và SHA-256 của các PDF được lưu riêng. Kho không phân phối lại bài báo hoặc hồ sơ khoản vay.
