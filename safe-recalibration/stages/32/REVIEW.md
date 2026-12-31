# GD32 · Bài đã đủ nộp JMLR chưa?

**Ngày 01/01/2027. Giữ mục tiêu JMLR, gửi bản 32 trang cho chuyên gia đọc trước khi nộp.** Kết quả đủ đáng quan tâm để thẩm định ngoài nhóm. Chưa có phản biện của chuyên gia bên ngoài. Đánh giá này dựa vào lập luận thay thế, mã kiểm thử viết mới, kiểm tra Lean và đối chiếu trực tiếp bốn công trình. Các bước đó do cùng một trợ lý thực hiện.

## Tiến bộ đáng kể nhất

Bản GD31 dùng phép tính tương quan của các biến Gaussian. Bản GD32 giữ chứng minh đó và thêm đường chứng minh hữu hạn bằng các dấu độc lập ±1. Mỗi mảnh có khối lượng a nhận biên độ √a. Chuyên gia tốt nhất nhìn lại có thể được chặn dưới bằng một lựa chọn phân số chung cho mỗi nhóm. Lấy cặp dấu đối nhau và dùng mômen bậc bốn cho cận kỳ vọng ít nhất 3√(ks)/1280 trên phần giao có khối lượng s. Sau khi cộng, cận thông tin đạt ít nhất 3Γₖ/(1280√2). Hằng số yếu hơn cách Gaussian. Giá trị của cách này là kiểm tra lại cùng bậc tăng bằng công cụ khác.

## Đã kiểm chứng đến đâu?

| Tệp mới | Lean | Phần kiểm tra | Phần còn trên giấy |
|---|---:|---|---|
| Information.lean | 6 | Bất đẳng thức ghép dấu, mômen, chọn đầu vào cố định và gộp hai đối thủ | Dựng không gian xác suất, tính độc lập với lịch sử và ánh xạ về regret |
| Spending.lean | 3 | Cộng dồn kỳ vọng phía người học, cắt số dư và tổn thất cả cửa sổ | Điều kiện không tương quan từ cơ chế giá và tổng chi phí mọi cửa sổ |
| Phases.lean | 5 | Tính đơn điệu khi phát lại sổ, giới hạn chiều dài pha, cộng regret và ngân sách | Tính nhân quả của bộ giải mỗi pha và phép nối thêm các lượt 0 |
| Width.lean | 10 | Mẫu số chung của số dư, hỗn hợp, kỷ lục, tổng tiền và cận tử số | Toàn bộ chi phí tính toán bit và tương ứng với mã chạy |

Cả 24 mệnh đề mới và 61 mệnh đề trước đã qua Lean 4.12.0 với Mathlib v4.12.0. Không dùng sorry, admit hoặc tiên đề tự thêm. Tổng 85 gồm cả các phép tính phụ. Chưa có chứng chỉ hình thức cho toàn văn Định lý 2, 10 hoặc 13.

Cận ghép pha là 36C(Γₖ+U) nếu từng bộ giải cục bộ thỏa bảo đảm với hằng số C và chứng chỉ ước lượng Γₖ đúng trong hệ số ba. Đây là hệ quả có điều kiện. Người học chỉ sử dụng thu nhập của pha mới. Số dư tối đa ở đầu pha dành cho chuyên gia so sánh.

## Kiểm thử độc lập với mã dự đoán cũ

- Đã duyệt 1.544 trường hợp gán dấu trên 50 cặp lịch và cách chia nhóm, kiểm tra tính cân bằng của 417 nhóm lịch sử. Thêm 506 phép kiểm tra tương quan bằng phân phối nhị thức chính xác.
- Đã duyệt 768 quỹ đạo chi tiêu với 24 lịch ngắn, 14.832 tiền tố trong thử nghiệm ghép pha và 840 lượt cập nhật sổ hữu tỉ. Không phát hiện vi phạm trong phạm vi này.
- Hai phép kiểm tra đối chứng chỉ ra vì sao không thể coi người học như có vốn đầu pha và vì sao không được biết trước biến động giá rồi vẫn giả sử kỳ vọng biến động bằng 0.

Đây là bài thử toán học có chủ đích, không đo hiệu quả cho vay hay kiểm chứng mọi chiến lược. Bộ thử về giá có một lần đổi giá. Phép thử ghép pha dùng những trường hợp biết trước giá trị của đại lượng thông tin và một số chứng chỉ giả lập.

## Tính mới và khả năng nộp

Đóng góp đáng bảo vệ là Định lý 2, 10 và 13 đi cùng nhau. Một quy tắc nhân quả đạt đúng bậc minimax trên từng lịch trễ với ba miền ngân sách, không cần biết T và có biến thể hữu tỉ. Đại lượng thông tin khi biết lịch, ý tưởng nhiễu dùng chung và một số đặc điểm của giá tài nguyên đã có tiền lệ. Trường hợp k=1 không có miền trung gian. Nên dùng ví dụ k>1 để giải thích phần tăng thêm.

Chưa thấy một kết quả bao hàm trọn bộ phát biểu trong bốn bài đã đối chiếu. Phép kết hợp mạnh hơn giữa học trên đồ thị, kiểm soát chi tiêu và điều chỉnh theo độ trễ vẫn là phản biện hợp lý. Xem NOVELTY.md để biết chính xác giới hạn từng phép quy giản. Kiểm tra này không xác nhận quyền ưu tiên tuyệt đối.

## Điều kiện để đổi khuyến nghị

1. Một chuyên gia đọc lại Mục 6–7, đặc biệt là hai cách lấy kỳ vọng có điều kiện và các cửa sổ bị bỏ qua. Khi chặn người học chỉ được cố định giá đến hiện tại. Khi tính hụt do cắt của chuyên gia mới được cố định cả đường giá.
2. Kiểm tra Mục 8–9 bằng cách lần theo một pha có nhiều khoản hoàn đến cùng lúc, từ trọng số lúc phát hành qua bộ giải và mọi phép rút gọn phân số. Cần phân biệt có biểu diễn ngắn với việc mã thực sự duy trì biểu diễn đó.
3. Tác giả tự xác nhận chứng minh, công bố chồng lấn, đồng thuận, tài trợ, hỗ trợ AI, xung đột và danh sách đề cử. Bản lưu dùng tên tạm và thư còn trường trống.

Đây là khuyến nghị nội bộ. Không cần đợi hình thức hóa toàn bộ bằng Lean mới cân nhắc nộp. Chưa nộp bài và chưa liên hệ chuyên gia.

[Hồ sơ công khai](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/32) · [Hướng dẫn JMLR](https://www.jmlr.org/author-info.html)
