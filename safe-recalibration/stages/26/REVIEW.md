# GD26 · Đánh giá trước khi nộp JMLR

**Ngày 30/12/2026 · Khuyến nghị giữ mục tiêu JMLR, chưa gửi bản này.** Đây là thẩm định nội bộ có hỗ trợ AI. Chưa có phản biện độc lập từ tạp chí hoặc chuyên gia bên ngoài.

## Điều gì đã thay đổi?

GD25 dùng 2T tài nguyên để theo dõi từng tiền tố. Với lựa chọn hệ số tốt nhất trong cận đó, chi phí entropy của các tài nguyên vẫn làm xuất hiện thừa số √log T khi h = √T. Kết quả này chỉ giới hạn cách chứng minh cũ. Nó không phải cận dưới về regret của Algorithm 3.

Mệnh đề 20, trang 32–33, thay cả họ tiền tố bằng một tài nguyên và một tọa độ dư. Ở mỗi sự kiện, tính trọng số theo lịch sử như Algorithm 3, dùng đạo hàm của thế năng để định giá số dư mới rồi nạp chênh lệch vào chi phí. Bước sửa theo Bổ đề 11 vẫn cần thiết. Giá trị của kết quả là nối hai mô hình bằng một phép biến đổi trực tuyến cụ thể.

Đặt k = ⌊log₂ K⌋, ρ = max(√T,h)/√k, bᵢ là khoảng cách giữa hai chỉ số sự kiện phát hành và nhận nhãn i. Cận cho h > 0, 2 ≤ m ≤ 3 là

**O(𝒢₁ + (√T + h)√k + Σᵢ min(2,12bᵢ/ρ)).**

Khi h = √T và Σᵢ bᵢ = O(T), thu được O(√(T log K)), bao gồm trường hợp nhận nhãn ở lượt kế tiếp. Lịch có thể ẩn và có đợt nhãn về trễ bất thường. Thuật toán này cần T. Nếu mọi nhãn trễ cỡ √T, K cố định, riêng cận dịch chuyển đã có thể tuyến tính. Bộ điều khiển entropy sửa đổi ở Mục 11.2 vẫn đáng giữ vì không cần T và có cách kiểm soát dịch chuyển khác.

## Phản ví dụ và thẩm định

| Câu hỏi | Kết quả |
|---|---|
| Có thể dùng luôn đề xuất thô? | Không. Với T = 4, h = 2, hai cột tư vấn (0,2,0,0), (1,1,0,0), nhãn bằng 0 về ở lượt kế tiếp, chi phí hai lượt đầu là 2,009410 và 2,007823 theo hai cách mã hóa. Cả hai có Y cuối kỳ âm. |
| Có thể bỏ hạng đổi trọng số khi nhận nhãn? | Bất đẳng thức trung gian sai ngay với một lượt. Trong thử nghiệm có 728 đường chạy làm hỏng so sánh này. Xem AUDIT.md, mục 2. Chưa có cận dưới cho toàn bộ hạng dịch chuyển. |
| Chi phí mới có hợp lệ trước khi áp dụng ổn định? | Dùng quy nạp theo sự kiện, chỉ áp dụng ổn định cho phần đã hợp lệ. Biến thiên tài khoản mới tối đa 13,5, nên chi phí thuộc [5/64,59/64]. |
| Có lỗi dấu khi biến đổi chi phí? | Đại lượng Z có thể âm. Phải đặt khối lượng ε/2 lên tài nguyên khi đánh giá thế năng. Lập luận thay hệ số trước Z trực tiếp là sai. |
| Có rò rỉ nhãn cuối kỳ? | Các nhãn chưa về chỉ được xử lý sau khi khóa toàn bộ hành động. Đã thử hai lịch sử giống nhau trước thời điểm lộ nhãn và dựng lại phương trình tối ưu từ mọi tài nguyên. |

Đã kiểm tra 1.566 đường chạy của hai phép mã hóa, 12.736 sự kiện và 58.944 cặp tài nguyên–tiền tố. Sai số lớn nhất khi dựng lại điều kiện tối ưu của trọng số khoảng 2,5 × 10⁻¹⁵. Kiểm tra riêng 2.016 quyết định entropy. Sau khi thấy sai số vô hướng báo cáo bằng 0 trong bảng chính, bổ sung 576 quyết định ngoài mẫu đo tốc độ với tư vấn 0,0,3 lặp lại và nhãn bằng 0. Cả ba bộ điều khiển đều tạo giá nằm giữa 0 và 1 và giảm hành động. Những kiểm tra này không thay thế chứng minh.

## Benchmark ghép cặp

Dữ liệu tổng hợp, K = 4, m = 3, h = √T, sáu seed dùng lại giữa các lịch, bốn lịch cho mỗi T. Mỗi ô là regret trung bình so với chuyên gia cố định tốt nhất và trung vị tổng thời gian cập nhật tính bằng ms trên 24 đường chạy. Regret thấp hơn tốt hơn. Không đo việc khởi tạo và kiểm toán sau khi kết thúc.

| Thuật toán | T = 16 | T = 64 | T = 144 | T = 256 |
|---|---:|---:|---:|---:|
| Hữu tỉ GD25, biết T | 1,778 / 6,7 | 1,516 / 82,7 | 3,401 / 492,9 | 3,311 / 1.564,8 |
| Algorithm 3, tiền tố | 1,930 / 5,2 | 0,964 / 52,9 | 3,414 / 254,5 | 3,190 / 801,2 |
| Algorithm 3, một tài nguyên | 1,933 / 2,2 | 0,974 / 10,6 | 3,427 / 27,4 | 3,212 / 55,8 |
| Entropy sửa đổi, không biết T | 1,821 / 2,0 | 2,307 / 13,1 | 4,184 / 42,4 | 5,084 / 101,3 |
| Hữu tỉ GD25, không biết T | 1,782 / 8,7 | 2,068 / 497,8 | Chưa đo | Chưa đo |

* Không ghi nhận vi phạm ở 48.000 quyết định đã thực thi trong 432 lượt chạy. Chạy lại cho cùng mã băm của từng chuỗi hành động và khớp các trường ngoài thời gian. Các đề xuất thô trong bảng chính cũng không vượt ngân sách. Phản ví dụ trên dùng chuỗi riêng.
* Trên 96 cặp, trung vị tỷ số thời gian tiền tố/một tài nguyên là 6,65. Bản mới có regret thấp hơn ở 20 cặp và cao hơn ở 76 cặp, chênh trung bình +0,01225. Cận tốt hơn không bảo đảm regret trên mẫu nhỏ hơn.
* So với bản hữu tỉ biết T, entropy có regret thấp hơn ở 37/96 cặp, chênh trung bình +0,848. So đúng hai bản không biết T ở T = 16,64, entropy thắng 22/48 cặp, chênh trung bình +0,139 và trung vị tỷ số thời gian hữu tỉ/entropy là 4,70.
* Với T = 256 và lịch trễ ẩn ngẫu nhiên 1–16 lượt, regret trung bình của một tài nguyên, hữu tỉ biết T và entropy lần lượt là 3,194, 5,045 và 6,927. Khi nhận nhãn ở lượt kế tiếp, thứ tự đổi thành 3,168, 2,464 và 2,707. Mỗi nhóm chỉ có sáu đường chạy.
* Các bộ giải entropy dùng số thực binary64 và làm tròn để thực thi. Sổ chi phí kiểm tra bằng phân số. Chênh lệch tốc độ có cả ảnh hưởng kiểu số, cách lưu trạng thái và tải máy. Không có kết luận thống kê về dữ liệu tín dụng hay độ phức tạp bit của các bộ giải mới.

## Nhận xét như một phản biện

**Tính mới.** Phần giá trị nhất vẫn là chiến lược chung theo lịch trễ ẩn, cận minimax đồng thời theo ngân sách, số chuyên gia và lịch, cùng cách thực hiện hữu tỉ. Mệnh đề 20 giảm sức thuyết phục của bất kỳ tuyên bố rằng framework pacing không thể đạt tốc độ mục tiêu ở h = √T. Nên dùng nó để nói rõ phần nào quy giản được. Ứng viên đóng góp riêng là cách dùng giá dự đoán và số dư sau sự kiện để nén ràng buộc tiền tố. So sánh tập trung với Braverman v1 chưa đủ để xác nhận ưu tiên học thuật trên toàn bộ tài liệu.

**Độ tin cậy.** Tôi chưa tìm thấy phản ví dụ cho phát biểu GD25 có đủ các điều kiện hoặc cho Mệnh đề 20. Cần người có chuyên môn đọc độc lập ba chỗ liên quan trực tiếp đến kết luận chính gồm phép loại tiên nghiệm ở Mục 3, ghép pha và trả chi phí dịch chuyển ở Mục 8, cùng quy nạp và phép đánh giá thế năng với Z âm ở Mục 13. GD26 không tái chứng minh toàn bộ các phần kế thừa.

**Quyết định.** Bản thảo 35 trang đủ để chuyển cho chuyên gia đọc trước. Tôi chưa khuyến nghị gửi thẳng JMLR. Nên đặt kết quả minimax và ý nghĩa của việc giữ tiền cho nhãn chưa về ở trung tâm, giới hạn tuyên bố về entropy, xác minh mức trùng với các bản công khai, hoàn thiện tác giả, đồng thuận, tài trợ, xung đột lợi ích, công bố AI và kiểm tra danh sách đề cử trước khi gửi. Thẩm định bên ngoài là khuyến nghị kiểm soát chất lượng của nghiên cứu này. Chưa nộp bài hay liên hệ ai.

## Nguồn và đối chiếu

- [Braverman và cộng sự, bản v1](https://arxiv.org/abs/2610.11074v1), đặc biệt Điều kiện 2.1, (8)–(10), (13), Bổ đề 4.1, 4.3 và Algorithm 3. PDF đã có trong bộ tài liệu riêng.
- [JMLR Information for Authors](https://www.jmlr.org/author-info.html), phạm vi, tiêu chí nội dung, bản công khai và thủ tục gửi bài.
- [Mã và số liệu GD26](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/26), gồm AUDIT.md, measurements/runs.csv, measurements/summary.csv và results/paired.csv.
