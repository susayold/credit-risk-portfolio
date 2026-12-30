# GD31 · Đánh giá trước khi nộp JMLR

**Giữ mục tiêu JMLR. Khuyến nghị sửa lớn trước khi nộp.** Bản 31 trang đủ để gửi chuyên gia đọc. Đây là phản biện mô phỏng của trợ lý đã tham gia sửa bài. Chưa có nhận xét độc lập từ chuyên gia bên ngoài hay quyết định của tạp chí.

## Đóng góp đáng bảo vệ

Khi lịch nhãn bị ẩn và có thể phụ thuộc kết quả, mỗi hành động chưa biết kết quả phải giữ chỗ toàn bộ trong ngân sách. Một chính sách duy nhất cần theo kịp chuyên gia có mức tích lũy bị chặn, trên từng lịch và tại mọi thời điểm. Với m = 2 + ε, 0 ≤ ε ≤ 1 và k = ⌊log₂ K⌋, Định lý 2 đưa ra mức regret theo cấp độ

Γₖ(d) + min{ε²T, εh√k, ε^(3/2)√(hT)}.

Định lý 10 xây dựng chính sách và Định lý 13 xử lý đầu vào hữu tỉ. Phần có giá trị nhất là đạt đồng thời ba miền với cùng một chính sách nhân quả. Trường hợp biết lịch cho phép dùng phép xóa khoảng và đối ngẫu đã có để khống chế riêng Γₖ. Các ví dụ về Braverman chỉ giới hạn những phép mã hóa được xét. GD31 dùng lại đối chiếu tài liệu GD29–30. Chưa xác lập quyền ưu tiên tuyệt đối.

## Mức kiểm chứng

| Phần | Số mệnh đề | Lean đã kiểm tra | Giới hạn |
|---|---:|---|---|
| Xác suất | 12 | Trung bình theo lịch sử, phép chiếu, điều kiện dừng, tính thích nghi và cận cực đại | Cần chứng minh mô hình dự báo thực sự thỏa các phương trình và cận trôi |
| Minimax | 5 | Tách tập lồi, bỏ phân phối tiên nghiệm trên tập hữu hạn, mở rộng compact | Nhận cận kỳ vọng theo từng phân phối làm giả thiết. Cận dưới và nối pha còn trên giấy |
| Chi phí bit | 14 | Độ dài tử và mẫu, tổng hai tầng, làm tròn căn, lưới và số bước chuyển | Tổng thời gian bit cùng sự tương ứng với mã Python chưa được hình thức hóa |
| GD30 | 30 | Bất đẳng thức và đẳng thức thành phần cho Bổ đề 7, 9 và Định lý 2, 10, 13 | Các phép ghép vẫn cần đọc chứng minh |

Lean 4.12.0 và Mathlib v4.12.0 đã kiểm tra 61 mệnh đề, gồm 31 mệnh đề mới. Nhật ký chỉ ghi nhận propext, Classical.choice và Quot.sound. Không có sorry, admit hay tiên đề tự thêm. Số mệnh đề bao gồm các bước phụ rất nhỏ, không thể đổi thành tỷ lệ hoàn thành của bài.

Kết quả mới hữu ích nhất là atomMax. Từ trung bình có điều kiện trên các nhóm lịch sử ngày càng chi tiết và phương trình cập nhật, Lean suy ra tính thích nghi và cận (E Mₙ)² ≤ 8h Σ E cᵢ. Mₙ là cực đại của tổng nhiễu đã dừng, tính cả mốc 0. cᵢ ở đây là cận trên không âm của độ trôi. Thế năng mới giúp hai hạng bình phương nhiễu triệt tiêu.

## Kiểm thử và thử phá

- 108 cấu hình hữu hạn, 24.192 bước, 2.772 nhóm lịch sử, 4.256 nhiễu khác 0 và 540 lần kiểm tra cận theo tiền tố. Có lịch trễ phụ thuộc kết quả, dung lượng 0 và ngưỡng dừng 0. Các cấu hình dùng chung quỹ đạo.
- 756 trường hợp căn nguyên và 264 lần kiểm tra độ dài số nguyên trong tổng phân số chưa rút gọn. Đây là bài thử riêng cho các bước chứng minh.
- Nếu nhìn trước nhiễu ±1 rồi chỉ giữ phần dương, kỳ vọng tăng từ 0 lên 1/2. Nếu chỉ cho hai vector tổn thất (−1,1) và (1,−1), mọi phân phối có một lựa chọn tốt nhưng không có lựa chọn đơn lẻ tốt cho cả hai tọa độ. Hai phản ví dụ xác định vì sao cần điều kiện dừng dự đoán được và tính lồi.

## Phản biện mô phỏng

1. **Xác suất và minimax.** Bản sửa làm rõ thông tin trước lúc quyết định, thời điểm vượt ngưỡng và cách dùng chung hành động trên lịch sử trùng nhau. Rủi ro lớn nhất là đổi điều kiện trong chứng minh cận dưới. Khi chặn lợi ích người học phải giữ kỳ vọng biến động giá bằng 0. Khi tính hao hụt của chuyên gia mới được cố định đường giá.
2. **Thuật toán và tính mới.** Đã tách bước nhảy số dư ở Bổ đề 6. Cần kiểm tra độc lập Bổ đề 7, 9 và 11, nhất là việc dùng trọng số tại lúc phát hành khi hoàn tiền theo lô. Bài sẽ yếu đi nếu mô tả riêng đại lượng khoảng trễ như đóng góp mới.
3. **Tính toán và thực nghiệm.** Phải lần theo mẫu số qua một pha có nhiều lần hoàn tiền và khởi động lại. Một phép nhân lặp với toàn bộ sổ cũ có thể phá lập luận đa thức. Thực nghiệm GD28 là mô phỏng, chưa có cơ sở suy ra hiệu quả triển khai tín dụng.

Báo cáo tiếng Anh REFEREE.md rà 11 mục, đủ các kết quả đánh số 1–17. AUDIT.md nêu giả thiết chính xác và ranh giới từng chứng minh Lean. Không tìm thấy phản ví dụ đánh đổ phát biểu chính trong phạm vi kiểm tra này.

## Quyết định

Ưu tiên tiếp theo là một vòng đọc độc lập tập trung vào cận dưới, phép ghép pha và chi phí bit. Không cần đợi hình thức hóa toàn bộ để cân nhắc nộp. Sau khi xử lý các ý kiến kỹ thuật, tác giả cần duyệt trách nhiệm học thuật, tên và email, sự đồng thuận, trùng lặp bản trước, hỗ trợ AI, tài trợ, xung đột và danh sách đề cử. Hồ sơ riêng vẫn ở trạng thái HOLD. Chưa gửi bài.

- [Kho GD31](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/31)
- [Hướng dẫn tác giả JMLR](https://www.jmlr.org/author-info.html)
