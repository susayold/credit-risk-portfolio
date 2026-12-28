# GD10 · Học an toàn khi không biết lịch trả nhãn

[Báo cáo](report.pdf) · [Chứng minh](THEORY.md) · [Phản biện](REVIEW.md) · [Giao thức](protocol.md) · [Nguồn](references.csv) · [Kết quả](results/metrics.csv)

Cận đề xuất dùng chung một chiến lược cho mọi lịch, cố định số chuyên gia và giới hạn bước. Chứng chỉ 7/6 là một kết quả riêng của trò chơi nhị phân. Nghiên cứu chưa bình duyệt. Đối chiếu chính trên SBA 504 chưa cho cải thiện so với GD9.

## Tái lập

Giữ các thư mục 08, 09 bên cạnh 10. Dùng Linux Python 3.12 trong môi trường riêng. Từ thư mục 10 chạy

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Không tắt assert. Chạy lại có thể thay đổi các chữ số cuối nếu đổi môi trường. Chứng chỉ có sẵn được kiểm tra bằng phân số với `python rational.py`. Dùng `python rational.py --build` trong bản sao riêng để dựng lại. Nghiệm LP có thể không duy nhất. report.py là bản dàn trang cố định dùng ReportLab, Matplotlib và IBM Plex Sans. Không cần dựng PDF khi kiểm tra kết quả.

## Nguồn dữ liệu

- [SBA FOIA 504](https://data.sba.gov/dataset/7a-504-foia) tính theo ngày giải ngân và ngày charge-off trên snapshot 30/09/2026. Đây là chương trình khác 7(a), cùng cơ quan và có thể trùng môi trường kinh tế. 169.342 hồ sơ kể cả khởi tạo. Tỷ lệ chặn 3 sự kiện khác tỷ lệ đầy đủ. Mốc 36 là hết tháng t+36, khi chưa đủ sự kiện dùng được từ t+37. Ngày sự kiện có thể đi trước ngày nhập liệu. Không suy ra ngày công bố hoặc thời điểm người cho vay biết nhãn từ hồ sơ hồi cứu.
- [CFPB](https://www.consumerfinance.gov/data-research/consumer-complaints/) lọc Mortgage theo ngày nhận 2018–19. Đếm ngày UTC đến lần chuyển thứ ⌈n/2⌉ trong nhóm cùng ngày, chặn 30, nhân 24 để biểu diễn theo giờ lịch. Đây là thời gian xử lý hành chính, không phải số giờ thực trôi qua, thời gian phản hồi của công ty hoặc ngày xuất bản công khai. Chỉ có hồ sơ đã công bố. Phát lại giả định nội bộ biết thành phần nhóm và các sự kiện chuyển khi xảy ra. Có thể có sai lệch chọn mẫu.
- Bảng [panels.csv](data/panels.csv) ghi ngày nhóm, số hồ sơ, giá trị đích và số lượt từ phát hành tới đầu lượt đầu tiên được phép dùng. [sources.csv](data/sources.csv) có mã băm tệp gốc và kiểm tra ngày. Muốn tự tải, chạy `bash fetch.sh /absolute/path/outside/git` trong bản sao. API động có thể đổi dữ liệu hoặc thứ tự dòng. Không đưa hồ sơ riêng lẻ vào Git.
- Hai mẫu mới so với GD9, giao thức nội bộ đã ghi trước tính điểm. Chưa có xác minh độc lập. Cả ba bảng phân tích đều dùng trọng số đều theo kỳ. Hai bảng SBA cùng nguồn, không cộng số quan sát.

## Bản đồ mã và kết quả

- correction.py triển khai phương trình nhân quả cho từng tọa độ. controller.py giữ nguyên hàm thế và quy tắc co GD9. Mảng d chỉ dùng tạo hàng đợi và kiểm toán. Các hàm GD8 tính lại sổ theo nhãn đã về. run.py dùng 7 chính sách như GD9, bước đề xuất thô giới hạn 25 đơn vị rồi từng chuyên gia chặn theo sổ, mỗi bước cuối ≤13.
- [metrics](results/metrics.csv) có 3 bảng × 4 mức β × 7 phương pháp. zero là nền, cap là trần β, equal trộn đều, gd8 dùng GD8, adaptive là GD9, keep là GD9 tắt loại bỏ. mae, down (hại dương trung bình), peak theo bp ở SBA và giờ lịch ở CFPB. regret cộng toàn kỳ chia β. prefix là tỷ lệ lớn nhất giữa tổng chi đã quyết toán cộng dự phòng và tổng ngân sách đã cấp. certificate là cận thô chưa chặn. Ô trống khi không áp dụng. [trace](results/trace.csv) ghi trạng thái ở β=1.
- [panels](results/panels.csv) ghi Γ hậu nghiệm theo GD9, đỉnh hàng đợi và số nhóm còn treo sau kỳ. reorder đếm số lượt có ngày nhãn về sớm hơn ít nhất một lượt cũ, kể cả sau kỳ. [bootstrap](results/bootstrap.csv) là GD10 trừ đối chứng trên chuỗi chênh lệch đã chạy, không tái huấn luyện. Khối tròn 12,36 kỳ, khoảng phân vị mô tả 95%.
- [lp](results/lp.csv) giải LP lịch ẩn T=1…5 bằng số thực. [exact4](results/exact4.json) cho chứng chỉ phân số. [causal](results/causal.csv) thay nhãn và lịch trả còn ẩn ở 9 điểm. [stress](results/stress.csv) có 48 lần thử ngẫu nhiên và 12 tình huống ép co. [gap](results/gap.csv) dùng vector ba chiều trên họ khối GD9. Kiểm tra bất đẳng thức trước hoàn bình phương ở mọi tiền tố dữ liệu thật, khi chuỗi vector dài 4.096 chỉ kiểm tra tại cuối kỳ.
