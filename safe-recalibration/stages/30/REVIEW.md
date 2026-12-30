# GD30 · Khuyến nghị nộp JMLR ngày 30/12/2026

**Giữ mục tiêu JMLR và chốt phiên bản nghiên cứu để tác giả duyệt. Chưa gửi bản hiện tại.** Kết quả trung tâm là cận minimax ba miền ngân sách cho từng lịch phản hồi, với cùng một chính sách không biết trước T và lịch trễ. GD30 tăng độ tin cậy của một số bước chứng minh. Đánh giá tính mới kế thừa đợt đối chiếu GD29.

## Mức độ thẩm định

Mình đã dựng lại lập luận từ nguồn GD29 trên GitHub, viết chương trình độc lập không nhập mã cũ và chạy Lean 4.12.0 với Mathlib v4.12.0. Đây là ba cách kiểm tra trong cùng một quy trình nghiên cứu. Chưa có nhà nghiên cứu ngoài nhóm phản biện. Chưa tìm thấy phản ví dụ cho năm phát biểu đang xét.

| Kết quả | Số mệnh đề Lean | Đã kiểm chứng | Phần cần người đọc thẩm định |
|---|---:|---|---|
| Bổ đề 7 | 8 | Phần dư, tách chẵn lẻ và cộng dồn hữu hạn | Từ chuyển động trên đơn hình sang giả thiết vô hướng, số bước sau bão hòa |
| Bổ đề 9 | 7 | Cắt trạng thái, tổng Abel, so sánh tiền tố theo lượt nhãn về | Đổi từ thời điểm quan sát về thời điểm phát hành, cận toàn lịch |
| Định lý 2 | 5 | Đẳng thức sổ dự phòng và bình phương tại chỉ số dừng, tổn thất do cắt và tràn | Kỳ vọng có điều kiện, đối thủ ngẫu nhiên, đổi minimax, nối pha |
| Định lý 10 | 5 | Tiếp tuyến thế năng, dấu phần dư, sai số giá, hai nhánh điều chỉnh | Tính nhân quả, phát lại sổ và ghép các miền |
| Định lý 13 | 5 | Sai số căn, bước tối thiểu, tiến bộ mỗi lần chuyển, biên chứng chỉ | Độ dài số nguyên, tổng chi phí bit, đối chiếu thuật toán với mã chạy |

Cả 30 khai báo đã qua Lean ở chế độ coi cảnh báo là lỗi. Nhật ký chỉ ghi nhận propext, Classical.choice và Quot.sound. Không có sorry, admit hay tiên đề tự thêm. Những khai báo này không tương đương 30 định lý nghiên cứu mới. Chưa có chứng minh hình thức toàn bộ năm kết quả hay toàn bộ chương trình Python.

## Phát hiện quan trọng

Khi dùng Bổ đề 9 để sửa hành động trong Bổ đề 11 của Định lý 10, nếu giữ cắt cả hai phía thì giá có thể dương dù tổng đầu vào còn âm rất lớn. Ví dụ có nhãn về ngay lượt sau, mọi kết quả bằng 0, hạn mức 3. Hai lượt đầu thiếu tiền nên bỏ qua. Lượt 3–24 đề xuất 0. Lượt 25–30 đề xuất 3. Tại lượt 31 còn 13 đơn vị tiền, tổng đầu vào bằng −10. Cận bắt buộc khi giá dương là −6.

| Quy tắc | Trạng thái | Giá hữu tỉ | Kết quả |
|---|---:|---:|---|
| Cắt hai phía | 2 | 3/8 | Sai điều kiện cần cho lập luận |
| Chỉ cắt phía trên | −10 | 0 | Không kích hoạt điều kiện |

Mở rộng bằng cách bắt đầu chi ở lượt n² với n≥5 và chi trong b=⌊(n+5)/2⌋+1 lượt. Khi đó tổng 3−n²+2b giảm không giới hạn dù trạng thái hai phía bằng 1 hoặc 2. Đã kiểm tra 10 giá trị n cho cả hai quy tắc. Ví dụ này làm rõ vì sao chứng minh hiện tại cần cắt một phía. Nó không bác bỏ Bổ đề 9, Bổ đề 11 như đã viết hoặc mọi thuật toán cắt hai phía.

## Thử nghiệm độc lập

- Bổ đề 7 có 45.927 khoảng trên 2.187 đường đi, gồm 20.804 khoảng bão hòa. Cách kiểm tra dùng ngoặc căn hữu tỉ để kiểm soát hướng sai số.
- Bổ đề 9 có 20.424 so sánh tiền tố trên 3.912 đường đi, gồm đầu vào có dấu và đợt phản hồi đồng thời.
- Phần cận dưới của Định lý 2 có 16.384 bước sổ, 6.901 lần cắt nghiêm ngặt và 371 phép thử tràn riêng.
- Định lý 13 có 2.606 chứng chỉ chia pha, phủ các lịch đã cắt ở chân trời 2–6 và các giá trị k từ 1 đến min(3,T−1). Đã kiểm tra 1.428 bước tìm kiếm.
- Các kiểm tra hữu hạn đều khớp các bất đẳng thức đang được sử dụng. Dữ liệu là ví dụ toán học. Không có thí nghiệm tín dụng mới hoặc xác nhận toàn bộ bộ giải Định lý 13.

## Chốt bản thảo

Bản chính 31 trang, bản mở rộng 37 trang. Số thứ tự các kết quả được giữ từ GD29. Trang 11–12 trình bày cách tách chẵn lẻ, trang 18–19 có phản ví dụ, trang 29 mô tả phạm vi của Lean. Gói nộp riêng có mã nguồn, PDF, thư dự thảo, mẫu danh tính và danh sách rà soát. Mã Lean, kết quả và các bước tái lập có trong gói kiểm chứng cùng kho GitHub.

Cần tác giả xác nhận thông tin liên hệ, thứ tự và đóng góp, sự đồng thuận, công bố trùng lặp, tài trợ, lợi ích liên quan, xung đột với các ứng viên và việc sử dụng AI. Phần tên trong PDF hiện ghi Research preprint. Chưa được dùng thư dự thảo như thư đã xác nhận. Khuyến nghị chuyên môn là mời một nhà nghiên cứu về học trực tuyến đọc đường chứng minh minimax và mô hình bit trước khi gửi. Đó là đề xuất thẩm định thêm của mình. JMLR không yêu cầu chứng minh toàn bài bằng Lean.

[Hướng dẫn JMLR](https://www.jmlr.org/author-info.html) · [Kho GD30](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/30)
