# GD8 · Kiểm định ngoài mẫu và độ trễ thay đổi

[Báo cáo](report.pdf) · [Chứng minh](THEORY.md) · [Phản biện](REVIEW.md) · [Tài liệu](references.csv) · [Giao thức](protocol.md) · [Kết quả](results/metrics.csv)

Từ thư mục này, giữ thư mục anh em 07 để kiểm tra chéo. Chạy Python 3.12 trên Linux, cài `python -m pip install -r requirements.txt`, sau đó `bash reproduce.sh` và `sha256sum -c SHA256SUMS`. Tệp kết quả được tính lại tại chỗ. report.py phục vụ dàn trang với ReportLab, Matplotlib và IBM Plex Sans, có văn bản tĩnh theo lần chạy đã lưu. Không cần dựng PDF để chạy số. Các mã băm kiểm tra từng byte, có thể khác khi đổi phiên bản hoặc nền tảng.

## Nguồn và giới hạn

- [SBA](https://data.sba.gov/dataset/7a-504-foia) 7(a), snapshot 30/09/2026, ba tệp FY2000 trở đi. 1.324.221 dòng có giải ngân trong 2000–2024, gồm cả khởi tạo. 1.073.636 dòng trong 240 tháng kiểm định. Đích là có ghi nhận charge-off từ ngày giải ngân đến hết tháng t+12. Không có ngày ghi nhận được tính là không quan sát thấy sự kiện. Mỗi tháng có trọng số như nhau. GrossApproval là giá trị trên snapshot, có khả năng đã cập nhật sau ngày phê duyệt. Không cam kết trạng thái dữ liệu đúng như tại thời điểm phát hành.
- [LendingClub qua CodeSignal](https://huggingface.co/datasets/codesignal/lending-club-loan-accepted) bản tải tương ứng metadata c435da047e81f2875a23827c1548f5083a33d178. Kỳ hạn 36 tháng, 2008–2014, 337.393 dòng gồm khởi tạo, kiểm định 262.992 dòng. Tách nhóm A, B, C, còn lại. Nhãn có chuỗi trạng thái kết thúc bằng Charged Off. Trễ 43–48 là giả định phát lại. Ngày trả nhãn thật không xác định. Chỉ kiểm tra tình huống thiếu phản hồi, không xác nhận khả năng học trong kỳ. Tệp nguồn có 33 dòng thiếu tháng, không xem là khoản vay kiểm định.
- data/audit.csv ghi SHA-256 và số dòng. Chạy lại từ tệp gốc nếu có quyền sử dụng nguồn bằng `bash fetch.sh /path/outside/repo` trong bản sao riêng và so mã băm trước khi dùng. Tải hơn 2 GB. Chỉ bảng đếm được đưa vào Git. Dùng data/SBA.csv và data/LC.csv để tái lập ngoại tuyến.
- Phân tích thăm dò. Giao thức nội bộ lưu trước tổng hợp biến đích, không phải đăng ký bên ngoài. Không có điều chỉnh đa kiểm định. Tất cả lịch trễ được mô phỏng. Dùng cùng mã bảy chính sách về ý tưởng GD7, cập nhật lại cho nhãn đến theo thứ tự bất kỳ. split dùng 13 sổ xen kẽ và chặn thêm bằng sổ chung, ogd dùng gradient trên bước đã thực hiện. Các chi tiết phụ này là lựa chọn triển khai. Hàm simulate trong variable.py sử dụng lại phương trình tối ưu GD7, tính lại toàn bộ sổ mỗi lượt để dễ kiểm toán, thời gian bậc hai theo T.

## Bảng kết quả

- metrics.csv gồm 20 cấu hình × 8 phương pháp. MAE, down và peak theo bp. prefix là tỷ lệ cao nhất của tổng hại đã trả cộng bước đang chờ trên ngân sách. S là tổng số nhãn trễ tính từ đầu kỳ kiểm định. reg, bound theo đơn vị β, bound là biểu thức chưa chặn ở mT. Không dùng bound cho clip. Trường trống là chỉ tiêu không áp dụng.
- early dùng điều kiện Q, block dùng đợt 48 tháng, clip chỉ chặn theo tiền sẵn có, fifo trì hoãn thông tin đến khi các nhãn trước cùng đã về ở bộ điều khiển, giữ nguyên dòng đề xuất. zero, cap, greedy và equal lần lượt là nền, trần β, dự phòng tham lam có trần sổ, và trung bình bảy chuyên gia.
- bootstrap.csv là phương pháp early trừ đối chứng trên SBA lịch variable, β=1. actions.csv gồm trạng thái bộ điều khiển early, bước và số dư tính theo β. forecasts.csv có dự báo đầu vào và kết quả thực theo bp. causality.csv kiểm tra thay đổi một tháng nhãn tại bốn vị trí cho từng chuỗi. 
- minimax_lp.csv là trò chơi con nhị phân, gd7.csv thử mã GD7, stress.csv là thử nghiệm GD8 trên chuỗi giả lập. Q và mức tăng hàm thế được kiểm tra hậu nghiệm. Assertions trong mã là một phần của phép kiểm tra.
