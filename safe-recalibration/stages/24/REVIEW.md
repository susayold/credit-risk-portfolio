# GD24 — Đánh giá trước khi nộp JMLR

Ngày 29/12/2026. Bản thảo 35 trang, 19 kết quả đánh số, 22 tài liệu trích dẫn. Đây là thẩm định nội bộ có hỗ trợ AI. Mã kiểm chứng được viết riêng, chưa có đánh giá từ nhà nghiên cứu độc lập hay JMLR.

**Quyết định đề xuất.** Có cơ sở nhắm JMLR và chuyển sang vòng đọc chuyên môn. Chưa nên nộp bản hiện tại. Đóng góp chính vẫn là cận minimax cho từng lịch phản hồi cùng chính sách chung không cần biết trước lịch và thời hạn. GD24 làm rõ phần có thể quy giản về nghiên cứu trước và chi phí thực sự của việc giảm độ dài bit.

## 1. Thử bác bỏ Định lý 18

Không tìm được phản ví dụ trong đúng điều kiện của định lý. Với m = 3, K = 6, T = 4n, h = √T, phản hồi ở lượt kế và họ nguồn đã dựng, regret minimax có bậc Θ(√T + (1 − λ)T). Điều kiện giới hạn quyền tăng chỉ cần áp dụng khi đề xuất không quá 1/4.

Điểm mới của GD24 là một phân phối đầu vào duy nhất cho mọi λ và mọi bộ sửa. Chọn thí nghiệm lệch với xác suất 1/64, còn lại dùng dấu công bằng. Cận dưới cho kỳ vọng đạt √n/20 + (1 − λ)n/1000. Phân phối chung không kéo theo một chuỗi tất định duy nhất. Khi λ = 1, với từng chuỗi cố định, luôn có một bộ sửa theo đúng cột chuyên gia thắng trên chuỗi đó và vẫn khả thi trên mọi chuỗi. Do đó không thể đảo thứ tự lượng từ.

Kiểm tra bằng cách cập nhật trọng số nhân ở 48 chữ số thập phân trên 1.320 lịch sử ngắn và 24 lịch sử dài. Tổng cộng 6.720 phép so sánh, 11 trường hợp có thời gian chờ dương, 4.929 lần chuyên gia chạm biên dưới. Kiểm tra riêng 200 độ dài bước đi ngẫu nhiên bằng xác suất nhị thức chính xác. Chứng minh toán học và phạm vi lượng từ nằm tại Mục 11.1 cùng AUDIT.md.

## 2. Bổ đề 7, 9 và Định lý 10, 13

| Kết quả | Cách kiểm tra lại | Kết luận có điều kiện |
|---|---|---|
| Bổ đề 7 | Tính lại phần dư theo tọa độ, kiểm tra 8.748 bộ số hữu tỉ và phân tích hai nhóm chẵn lẻ | Chưa thấy lỗi. Cần giữ cả bước neo và độ trễ hai lượt khi tính năng lượng |
| Bổ đề 9 | Dựng lại truy hồi vô hướng trên 120 lịch trễ và 32 chuỗi dấu cho mỗi lịch | 3.840 đường đi, 23.040 phép kiểm tra tiền tố, 52 lần cắt trạng thái đều phù hợp |
| Định lý 10 | Đối chiếu cập nhật số dư, thời điểm ghi gain, hệ số chuyển động, điều kiện dừng và cách nối các pha | Chưa tìm được lỗi trong ba miền đã nêu |
| Định lý 13 | Tính lại gradient từ lịch sử, phân tích phụ thuộc mẫu số, dùng hai cận riêng để kiểm tra chứng nhận khởi động lại | 2.619 chứng nhận đạt cả hai cận, 1.208 trường hợp cần lặp |

Phép kiểm tra quỹ đạo dùng 720 quyết định của mỗi phiên bản, 200 lượt nhận nhiều nhãn tính chung. Chương trình đọc trọng số sinh ra rồi tính lại các đại lượng cần kiểm tra, không tự sinh độc lập toàn bộ chính sách. Các kiểm tra hữu hạn không thay được việc đọc chứng minh của chuyên gia.

## 3. Phép quy giản về Braverman

Đã đối chiếu Algorithm 3, công thức (5), (8), (9), (13) và Theorem 4.6 trong Optimally Pacing Budget Spending and Learning, bản arXiv 2610.11074v1 đã lưu.

**Một thất bại thực sự của cách chuyển trực tiếp.** Hai chuyên gia lần lượt đề xuất (0,2,0,0) và (1,1,0,0), kết quả đều bằng 0, h = 2. Với hai hệ số điều chuẩn đều bằng 1, thuật toán gán trọng số khoảng 0,5571 cho chuyên gia đầu ở lượt hai. Phí gốc cộng dồn khi thực hiện hành động trung bình đạt 2,0571, vượt 2. Chi phí mã hóa vẫn chỉ khoảng 1,0036 trên ngân sách toàn kỳ 2. Chứng minh dấu đúng cho mọi hệ số dương thỏa điều kiện đã nêu. Không có vi phạm định lý của Braverman trong không gian mã hóa.

**Một quy giản thành công có điều kiện.** Giữ bộ điều khiển ảo rồi dùng Bổ đề 11 sửa hành động, thu được O(min{T, √((1 + εh)T log K)}). Đạt đúng bậc nếu εh bị chặn và nhãn về ngay lượt kế. Lựa chọn tham số này dùng T. Với K cố định, ε = 1, h = √T, cách phân tích này chỉ cho T^(3/4), trong khi mục tiêu của bài là √T. Khoảng cách giữa hai cận không chứng minh mọi cách quy giản khác đều bất khả thi.

## 4. Định lý 19 và benchmark

Mỗi pha dài N dùng S là lũy thừa hai nhỏ nhất không dưới 16√N. Làm tròn xuống lời khuyên và hành động. Dùng ngưỡng trên cho các chuyên gia và ngưỡng dưới cho phí người học. Trong 8.112 phép thử, nếu dùng ngưỡng trên cho cả hai phía thì 3.432 trường hợp ghi thiếu phí. Bản GD24 vượt qua toàn bộ kiểm tra đúng hướng.

Phần tăng thêm trong cận chứng minh tối đa 7N/S mỗi pha. Đây là cận cộng vào phân tích regret, không phải bảo đảm về chênh lệch thực nghiệm giữa hai thuật toán. Số mức đầu ra mỗi pha có bậc √N, độ dài hành động và sổ ngân sách là O(log N) bit. Với bảng giá trị ấn định trước độc lập với lời khuyên, muốn đạt regret O(√N) cần ít nhất bậc √N mức. Cận dưới là lập luận bao phủ đơn giản. Không áp dụng cho bảng mã thích nghi theo lời khuyên. Các phép tính nội bộ vẫn có thể cần nhiều bit hơn.

| Cấu hình | GD22 → GD24, ms | Tỉ số thời gian cặp | Bit | Regret |
|---|---:|---:|---:|---:|
| Miền giữa, 128 | 101,82 → 92,72 | 0,868 | 173 → 9 | 18,03 → 18,12 |
| Miền giữa, 256 | 244,84 → 211,47 | 0,862 | 188 → 9 | 32,81 → 33,00 |
| Miền giữa, 1024 | 1273,78 → 1015,89 | 0,775 | 218 → 10 | 96,67 → 97,01 |
| Không biết trước T, 128 | 5113,12 → 5220,55 | 1,016 | 177 → 11 | 22,24 → 22,27 |
| Nhãn theo lô, 128 | 160,41 → 168,69 | 1,058 | 165 → 9 | −4,45 → −4,41 |

Đo 14 cấu hình × 6 hạt giống × 2 chính sách trong tiến trình riêng, chạy luân phiên thứ tự. Giữ nguyên đầu vào và kiểm tra đủ 84 mã băm đầu ra GD22 so với GD23. Thời gian là tổng các bước cập nhật, loại khởi tạo và kiểm toán. Bảng dùng trung vị theo phiên bản và trung vị tỉ số từng cặp. Bit là giá trị cực đại của độ dài tử hoặc mẫu hành động trong mỗi lần chạy, rồi lấy trung vị. Không đồng nhất với bộ nhớ tiến trình.

Không có vi phạm ngân sách trong 27.648 quyết định. GD24 nhanh hơn 49/84 cặp, regret cao hơn 80/84 cặp. Chênh lệch regret từng cặp nằm trong khoảng −0,0163 tới +0,3884. Cả sáu cặp miền giữa T = 1024 nhanh hơn, tỉ số từ 0,688 đến 0,972. Sáu mẫu mỗi cấu hình chưa đủ để suy rộng tốc độ. Đây là dữ liệu tổng hợp.

Kiểm tra bổ sung với 42 cấu hình mẫu số bất quy tắc và 1.152 quyết định GD24 cho thấy số bit hành động giảm ở cả 42 cấu hình. Ví dụ T = 48, K = 4, tham số 61 bit ở miền giữa, hành động từ 15.036 xuống 8 bit, sổ ngân sách từ 179.428 xuống 11 bit và trạng thái vô hướng từ 150.076 xuống 13 bit. Đây là một cấu hình gây phình mẫu số, không phải mức giảm trung bình.

## 5. Ý kiến phản biện mô phỏng

- Về tính mới, phép quy giản thành công ở miền hẹp buộc bài tránh tuyên bố ưu thế trước mọi thuật toán pacing. Giá trị tập trung ở sự kết hợp giữa lịch ẩn, nhiều miền ngân sách và chính sách khả thi ở mọi tiền tố. Chưa có bằng chứng về quyền ưu tiên tuyệt đối.
- Về chứng minh, nên nhờ chuyên gia đọc độc lập đoạn hấp thụ năng lượng trễ, cách ghép pha, bước cuối dùng giá dương trong Bổ đề 11 và phần chuyển giữa hai ngưỡng trong Định lý 19. Ưu tiên kiểm tra độ đúng trước khi thêm kết quả phụ.
- Về trình bày, cân nhắc để phần sửa đề xuất thành phụ lục hoặc công trình riêng nếu người đọc đánh giá trọng tâm bị phân tán. Bản này giữ toàn bộ để thẩm định.
- Về hồ sơ, cần danh tính thật, địa chỉ và email tác giả liên hệ, xác nhận đóng góp và đồng thuận, khai báo trùng lặp, tài trợ, hỗ trợ AI và xung đột, lựa chọn 3–5 biên tập viên cùng 3–5 phản biện sau khi lọc xung đột. Đây là bản dự thảo. Chưa gửi ai. Đối chiếu https://www.jmlr.org/author-info.html trước khi nộp.

Không có cơ sở định lượng xác suất nhận bài. Việc đọc ngoài là khuyến nghị chất lượng của dự án.
