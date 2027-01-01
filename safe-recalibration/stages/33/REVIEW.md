# GD33 · Khuyến nghị trước khi gửi JMLR

**01/01/2027 — Giữ mục tiêu JMLR. Bản 33 trang đã sẵn sàng để chuyên gia đọc. Mình chưa khuyến nghị gửi tạp chí ngay.** Bài chưa được nộp. Đây là rà soát nội bộ bằng toán học, Lean và kiểm thử. Chưa có đánh giá của người phản biện bên ngoài.

## Bước tiến có ý nghĩa nhất

GD32 còn yêu cầu cung cấp mômen và tính đối xứng tại bước áp dụng. GD33 đã nối các bước từ không gian dấu độc lập, chia khối lượng theo mốc thời gian, chọn nhóm, kiểm tra thông tin đã lộ đến chọn luồng nhãn và chuyên gia nhị phân. Định lý scheduleLower cho phép người học biết toàn bộ lịch nhưng chỉ dùng nhãn đã đến. Định lý randomizedLower lấy trung bình theo phân phối hữu hạn của hạt giống trước khi chọn một luồng nhãn chung.

Kết quả cho mọi phân phối khối lượng tương ứng với cận thông tin 3Γₖ/(1280√2) khi chọn phân phối tối ưu. Các bước quy về mô hình bài báo gồm lấy cực đại, lặp cột để đủ K chuyên gia, kiểm tra mỗi hành động tối đa một đơn vị và mở rộng sang hạt giống tổng quát bằng tính tuyến tính. Những bước này còn trình bày trên giấy. Cận dưới lưu trữ và toàn bộ Định lý 2 vẫn chưa được chứng nhận bằng máy.

| Kiểm tra GD33 | Kết quả |
|---|---|
| Chuỗi Rademacher | 33 mệnh đề mới qua Lean |
| Chi phí và tìm kiếm | 4 mệnh đề mới qua Lean |
| Phụ thuộc GD32 | Biên dịch lại 6 mệnh đề, không đếm trùng |
| Toàn dự án | 122 mệnh đề thành phần khác nhau, 43 được biên dịch trong GD33 |

## Thử quy giản và tính mới

Kết hợp đối ngẫu của Gatmiry–Schneider, điều khiển chi tiêu của Braverman và cận độ trễ của Ryabchenko cùng cộng sự dẫn đến một câu hỏi về cách tính dịch chuyển của trọng số. Mệnh đề 18 mới cho thấy nếu cộng tất cả bước dịch chuyển trong từng khoảng còn chờ rồi trả một đơn vị cho mỗi lần xóa theo lịch, tiêu chuẩn này có thể lớn hơn đại lượng thông tin một hệ số tăng ít nhất theo √n. Mệnh đề xét cùng một chính sách dự đoán và tính regret trên toàn bộ chuỗi.

Phương pháp delayed OCO gốc sử dụng khoảng cách giữa hai đầu mút. Kết quả mới không loại trừ cách ghép tinh hơn giữ đúng khoảng cách này. Chưa có chứng minh khẳng định mọi quy giản đều thất bại. Giá trị chính vẫn là một chính sách chung đạt cận ba miền trên từng lịch trễ. Xem NOVELTY.md để đối chiếu từng giả thiết và phạm vi kết luận.

## Chi phí bit

Đã chạy 602 lần giải phần khởi động lại bằng phân số chính xác, có 216 bước cập nhật. Kiểm tra thêm 504 lượt ghi sổ và 167.980 cấu hình số lần xóa theo nhóm. Không phát hiện vi phạm trong các phép thử đã định nghĩa. Độ rộng lớn nhất của một hành động là 5.526 bit, của biến kỷ lục là 1.643 bit và của tổng tích lũy là 109.173 bit. Bộ thử đưa trực tiếp trọng số lưới và giá vô hướng vào công thức để gây áp lực lên độ dài số nguyên. Đây không phải phép đo toàn bộ thuật toán.

Bản thảo nêu cận bảo thủ O((2+T+K+L)^43) trong mô hình RAM tính chi phí bit. Lean kiểm tra việc tổng hợp khi đã có cận số lần gọi, số phép toán và độ dài toán hạng. Chưa kiểm chứng mã máy, từng hàm của bộ giải hay chứng minh tương đương giữa Python và thuật toán. Số mũ lớn chỉ cho thấy mức độ lỏng của phép đếm.

## Quyết định

So với GD32, rủi ro ở cận dưới thông tin đã giảm rõ. Việc đáng làm nhất trước khi nộp là kiểm tra độc lập cận dưới ngân sách ở Mục 6–7, các hệ số và thời điểm hoàn tiền ở Mục 8, cùng giả thiết về chi phí trong Mục 9. Một người am hiểu delayed OCO nên thử ghép lại ba kết quả mà vẫn giữ khoảng cách hai đầu mút. Đây là khuyến nghị khoa học, không phải yêu cầu phải hình thức hóa toàn bộ bằng Lean.

Hồ sơ JMLR còn dùng tên tạm, cần tác giả xác nhận tên, email, trách nhiệm học thuật, trùng lặp, đồng thuận, hỗ trợ AI, tài trợ, xung đột và đề cử. Chưa gửi bài hoặc liên hệ người khác.

[Kho GD33](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/33) · [Hướng dẫn phản biện](https://www.jmlr.org/reviewer-guide.html)
