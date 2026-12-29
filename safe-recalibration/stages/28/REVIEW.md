# GD28 · Thẩm định bản thảo trước khi gửi JMLR

**30/12/2026 · Khuyến nghị giữ mục tiêu JMLR, chuyển sang vòng đọc độc lập trước khi gửi.** Ba nhận xét dưới đây là ba góc nhìn mô phỏng trong cùng một lần thẩm định nội bộ có hỗ trợ AI. Chưa có người phản biện bên ngoài, chưa gửi bài cho tạp chí.

## 1. Kết quả cần giữ

**Mệnh đề 21, trang 31.** Phản ví dụ theo lô vẫn cho regret tăng tuyến tính. Đổi thứ tự công bố nhãn trong cùng lô không thay đổi kết quả khi cả lô có cùng nhãn và cùng trọng số lúc phát hành. Đã thử 36 tổ hợp gồm bốn độ dài, ba mức sức chứa và ba thứ tự. Chỉ có khẳng định khoảng cách sự kiện của từng nhãn đúng bằng độ dài lô là cần công bố theo thứ tự chỉ số. Không suy rộng sang lô có nhiều giá trị nhãn.

**Định lý 22, trang 32–33.** Chưa tìm thấy phản ví dụ khi giữ đúng hai mốc. Trọng số cho sự kiện công bố được tính trước khi thấy nhãn. Nhãn vừa công bố vẫn phải góp vào chuyển động cuối cùng của đoạn đóng. Đã chạy lại toàn bộ quy trình GD27, gồm 2.420 đường kiểm tra và 308 lượt benchmark cũ. Không cộng các lượt này vào kết quả GD28.

**Định lý 23, trang 33–34.** Với đầu vào hữu tỉ, h > 0, m = 2 + ε trong [2,3] và k = ⌊log₂ K⌋, tồn tại biến thể theo sự kiện không cần biết T hay lịch trễ, thỏa ngân sách chính xác và có cận

**Regret = O(𝒢_k + ε min(h,T) √k).**

Chi phí bit tổng cộng là đa thức theo T, K và độ dài bit lớn nhất của từng số đầu vào. T được tính theo số lượt. Với h ≤ √T, cận đạt O(𝒢_k). Thuật toán dùng giá tuyến tính có chặn, hàm điều chuẩn có đạo hàm tuyến tính từng đoạn và lưới nhị phân lồng nhau. Đây là một quy tắc khác với phiên bản entropy số thực của Định lý 22, nên hai chuỗi hành động không nhất thiết trùng.

Điểm có ích về tính toán là mỗi nhãn đang chờ chỉ đổi mức độ rộng hoặc bão hòa O(log T) lần. Có thể dùng hàng đợi ưu tiên thay cho việc quét lại mọi nhãn để cập nhật các mức này. Phần tính gradient vẫn có thể phải duyệt tất cả các nhóm khác nhau. Không có cận O(log T) cho toàn bộ lượt cập nhật.

## 2. Bằng chứng tính toán

- Kiểm tra riêng 422 đường đi, 3.678 sự kiện, 371 trường hợp tìm trọng số, 5.796 phép kiểm tra độ rộng, 1.350 trạng thái hàng đợi và 5.043 cặp đối số của thế năng. Dựng lại gradient bằng phân số từ lịch sử và đối chiếu lại thứ tự sự kiện. Một số phép thử chia sẻ dữ liệu hoặc mã với chương trình chính.
- Thử thêm 432 quyết định trên các chuỗi buộc điều chỉnh tiền. Gặp 219 giá nằm giữa 0 và 1 và 62 trường hợp giảm hành động với giá dương. Sổ chi phí khớp phép tính lại.
- Bảng chính có 126 lượt chạy với 10.752 quyết định. Đã chạy lại và khớp mọi mã băm hành động cùng các trường ngoài thời gian. Không ghi nhận vi phạm ngân sách. Bản quét và bản hàng đợi khớp trên cả 42 đường vào.
- Sau khi xem bảng chính, bổ sung bản cộng dồn số nguyên. Trên 18 cặp riêng, 3.584 quyết định của hai bên, mọi chuỗi hành động và số vòng lặp đều khớp. Đây là đo bổ sung trên một phần đầu vào cũ.

### Kết quả trên 36 đường chung

Số trước dấu / là regret trung bình, số sau là trung vị tổng thời gian cập nhật bằng mili giây. Mỗi hàng dùng ba seed và bốn lịch trễ. K = 4, h = √T, m = 3.

| T | GD27 số thực | GD28 quét | GD28 hàng đợi |
|---:|---:|---:|---:|
| 16 | 0,020 / 3,29 | 0,644 / 26,53 | 0,644 / 26,93 |
| 64 | 2,551 / 26,10 | 3,067 / 417,23 | 3,067 / 389,63 |
| 144 | 1,146 / 94,46 | 0,687 / 1.723,01 | 0,687 / 1.724,61 |

GD28 cho regret thấp hơn ở 17/36 cặp và cao hơn ở 19/36. Kết quả tại T = 144 thuận lợi cho GD28 nhưng thời gian xử lý vẫn khoảng 18 lần GD27 nếu lấy tỷ số hai trung vị. Đầu vào tổng hợp dùng lại seed, không cho phép kết luận thống kê về danh mục tín dụng.

### Nhãn chờ lâu và tối ưu

Toàn bảng chính có 232.213 lượt xét nhãn khi quét so với 28.684 lượt đọc nhóm từ hàng đợi. Số hạng hiệu chỉnh gradient giảm ít hơn nhiều, từ 1.753.660 xuống 1.713.864. Vì vậy số lượt đọc nhóm giảm mạnh không dẫn tới mức tăng tốc tương ứng.

Ở T = 256 với nhãn trễ 128 lượt, lần đo chính cho 13,57 giây với bản quét, 11,75 giây với hàng đợi và 0,60 giây với GD27. Ở lần đo ghép cặp bổ sung trên chính chuỗi này, hàng đợi mất 12,80 giây và bản cộng số nguyên mất 7,87 giây. Trung vị tỷ số thời gian hàng đợi / bản số nguyên của 18 cặp là 1,28. Không so chéo thời gian giữa hai lần đo để tuyên bố tăng tốc. Số bit theo dõi lớn nhất ở các biến trạng thái đã chọn trong bảng chính là 44, chưa tính tích mẫu số tạm trong bộ giải.

## 3. Ba phản biện mô phỏng

### A. Người đọc chuyên về chứng minh

Đóng góp mới có thể kiểm tra bằng chuỗi bất đẳng thức cụ thể. Thế năng giảm theo tham số độ rộng khi giữ nguyên đối số. Tích lũy sai số năng lượng của mỗi nhãn sinh ở thời điểm a là O(a⁻⁵). Khi xét căn bậc hai, tổng sai số tương ứng vẫn hội tụ. Phép làm tròn nghiệm chỉ phân bổ đơn vị lưới trên tập tọa độ dương, nên mất mát bậc nhất triệt tiêu. Phải giữ riêng chi phí tính toán theo bit và số phép toán số thực.

Cần một chuyên gia khác kiểm tra lại phép chuyển từ tiên nghiệm hữu hạn sang một chính sách chung ở Mục 3, chi phí ghép pha, các dấu khi cắt giá một phía ở Bổ đề 11 và bước suy ra cận trên tổng số vòng lặp ở Định lý 23. Tài liệu AUDIT.md ghi các điểm phụ thuộc cho cả 23 kết quả. GD28 không chứng minh lại từng dòng của mọi kết quả cũ.

### B. Người đọc chuyên về novelty

Bài của Gatmiry–Schneider đã xử lý cấu trúc đồ thị biết trước. Li–Li cho công thức mô phỏng và phân tích chiều quan sát. Ryabchenko và cộng sự tách dịch chuyển do độ trễ. Braverman và cộng sự phân tích phân bổ ngân sách theo nhịp. Việc có một thuật toán phân số, một hàng đợi hay một phản ví dụ cho bước học cố định xét riêng khó đủ làm đóng góp chính.

Nên tập trung tuyên bố vào chính sách chung cho nhiều lịch trễ ẩn, sổ đặt trước bắt buộc và cận minimax đồng thời theo cấu trúc lịch và ba miền ngân sách. Định lý 23 làm rõ cách thực thi phương pháp theo sự kiện. Định lý 13 đã có chính sách hữu tỉ cho bài toán tổng quát và Định lý 10 đã có cận mạnh hơn trong một số miền. Không tuyên bố đây là thuật toán hữu tỉ đầu tiên hoặc một cận minimax mới. Tra cứu có trọng tâm chưa loại trừ được mọi công trình trùng.

### C. Người đọc chuyên về hệ thống và tái lập

Điểm mạnh là có bảng dữ liệu thô, đối chiếu chính xác giữa các bộ giải và các trường hợp thất bại về tốc độ. Điểm yếu là số seed nhỏ, đầu vào tổng hợp, chưa có so sánh tải thực và chưa đo cực đại bộ nhớ của biến tạm. Tác giả cần giữ nội dung thực nghiệm ở vai trò kiểm tra thuật toán. Mọi tuyên bố về ứng dụng tài chính sẽ cần bằng chứng khác.

## 4. Quyết định

Bản thảo 35 trang, 22 mục tài liệu tham khảo, 23 kết quả toán học được đánh số. Đã rút phần chia pha phụ của GD27 để dành chỗ cho chứng minh mới. Phiên bản đó vẫn còn trong kho. Nên dừng mở rộng định lý ở thời điểm này, chuyển sang đọc độc lập và kiểm tra ưu tiên học thuật. JMLR yêu cầu các khai báo trong thư gửi bài và danh sách đề cử phù hợp. Việc tìm chuyên gia đọc trước là khuyến nghị chất lượng của nghiên cứu. Chưa có dữ liệu để xác nhận tác giả, đồng thuận, tài trợ, xung đột, vai trò AI và các bản công bố trùng lặp. Hồ sơ ZIP vẫn là bản làm việc.

## Đối chiếu

- [Gatmiry–Schneider](https://proceedings.mlr.press/v247/gatmiry24b.html) và [Li–Li](https://arxiv.org/abs/2612.33697v1).
- [Ryabchenko và cộng sự](https://arxiv.org/abs/2602.02634v2) và [Braverman và cộng sự](https://arxiv.org/abs/2610.11074v1).
- [Hướng dẫn tác giả JMLR](https://www.jmlr.org/author-info.html) và [kho GD28](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/28).
