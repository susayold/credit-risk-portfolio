# GD23 — Có nên nộp JMLR ngay?

**Khuyến nghị ngày 29/12/2026.** Giữ JMLR làm mục tiêu. Gửi bản 35 trang cho chuyên gia đọc trước. Chưa nộp bản hiện tại. Đây là tự phản biện có hỗ trợ AI, chưa có báo cáo phản biện từ JMLR hoặc chuyên gia độc lập.

## Bài đã đi tới đâu?

| Giai đoạn | Điều đã làm | Giới hạn cần nhớ |
|---|---|---|
| 1–5 | Từ hiệu chỉnh rủi ro tín dụng, kiểm tra chuyển giao bất lợi và dự phòng khi nhãn về trễ | Kết quả ứng dụng trước đây không xác nhận hiệu quả kinh tế của thuật toán mới |
| 6–11 | Chuyển trọng tâm sang minimax theo lịch trễ, số chuyên gia và chi phí khi không biết lịch | Bản thảo hiện xét quan sát đầy đủ sau khi phản hồi được công bố |
| 12–17 | Xây dựng chính sách không cần biết trước thời hạn, phân tích ngưỡng 2 và ba miền ngân sách | Bảo đảm áp dụng cho ngân sách cộng dồn ở mọi thời điểm theo mô hình đã định |
| 18–21 | Phát hiện lỗi số thực ở lượt 44 trong mã GD17, triển khai số hữu tỉ, kiểm tra bài toán sửa đề xuất bằng nhị phân | Bài toán sửa đề xuất và bài toán so với chuyên gia có mục tiêu khác nhau |
| 22 | Hàm thế năng hữu tỉ và Mệnh đề 17 về bộ sửa giữ nguyên số 0 | Chưa thể kết luận về mọi bộ điều tiết chi tiêu |
| 23 | Định lý 18 với đề xuất dương, kiểm tra số bit và benchmark cặp | Kết quả mới có điều kiện, không có lợi thế tốc độ phổ quát |

## Phản biện Mệnh đề 17

Chưa tìm được phản ví dụ trong đúng giả thiết. Đã thử cho bộ sửa thấy mọi trọng số, dùng ngẫu nhiên, thay chuyên gia đối chiếu, tiêu phần dư hai lần và thay chuyên gia hành động 0 bằng hành động rỗng. Hai hành động cuối có thưởng mã hóa lần lượt 1/2 và 0. Nếu đánh đồng, chứng minh mất một lượng tỉ lệ với thời gian chờ. Phải dùng trung bình các gain trước khi pha hành động rỗng. Gain tại hành động trung bình có thể cao hơn. Cũng phải nhận phản hồi khối đầu trước quyết định chờ.

Nếu bỏ yêu cầu giữ số 0, bộ sửa có thể bỏ qua đề xuất và chạy thuật toán trực tiếp trên các chuyên gia. Vì vậy kết luận bất khả thi cho mọi bộ sửa là sai. Phần đóng góp tiếp theo hỏi mức độ được phép sửa làm thay đổi regret ra sao.

## Định lý 18 ở trang 32–33

Với T = 4n, sáu chuyên gia, h bằng căn T, m = 3 và phản hồi ở lượt kế, cùng một họ nguồn cho đề xuất luôn dương và regret mã hóa bậc căn T. Khi đề xuất v không quá 1/4, giới hạn hành động a ở v + λ(D − v), với D là trần hành động và λ thuộc [0,1]. Regret minimax gốc trên họ này có bậc

**Θ(√T + (1 − λ)T).**

Nếu luôn thiếu một tỉ lệ cố định so với quyền sửa toàn phần, trường hợp xấu nhất có regret tuyến tính. Để giữ bậc căn T, phần thiếu cần và đủ có bậc O(1/√T). Cận trên dùng sổ ngân sách ảo và cắt giảm hành động. Cận dưới dùng một chuyên gia điều chỉnh theo số dư, ước lượng phần mất do chạm biên và hai phân phối đầu vào riêng. Ví dụ mới có đề xuất luôn dương nên điều kiện giữ số 0 tự động đúng. Hai phát biểu bổ sung cho nhau.

Có 9.360 lượt duyệt khối đầu nhị phân trên cả hai cấu trúc. Ở cấu trúc mới, toàn bộ trường hợp ngắn đều không kích hoạt chờ. Các kiểm tra bổ sung với chuỗi dài đã kích hoạt chờ. Ở n = 40.000 với 16 hạt giống, số lượt chờ trung bình là 3.567,81. Khi λ = 0,9, cận dưới tính xấp xỉ là 104,20 và regret trung bình của bộ sửa mẫu là 350,63. Khi λ = 1 bộ sửa mẫu đạt 0 trên cả 16 chuỗi. Phân phối dấu cân bằng khác vẫn tạo ra cận dưới bậc căn T. Xem AUDIT.md và results/prior.csv.

## Thế năng, chi phí bit và benchmark

Đã kiểm tra 42.390 đẳng thức bằng phân số chính xác. Hệ số 3 đủ cho bất đẳng thức một bước khi giữ trần số dư. Nếu bỏ trần có 816 ca thất bại ở mức giảm. Với h = 1 và B = 5/2, sai lệch dương chính xác là 27100/452190681. Đây là phản ví dụ cho một phát biểu cục bộ mở rộng quá mức. Chưa chứng minh thuật toán có thể đi tới trạng thái ấy.

Cận thời gian bit đa thức còn đứng vững sau khi lần theo mẫu số chung, tích chưa rút gọn và số vòng tìm bước. Phép nghịch đảo không đệ quy qua số dư chuyên gia. Sổ tiền thật vẫn cộng nhiều phân số khác mẫu. Trong 42 cấu hình kiểm tra riêng gồm 1.152 lượt, một lần chạy T = 48 với tham số độ dài đầu vào 61 bit đã cần đến 179.428 bit ở sổ tiền và 15.036 bit ở hành động. Số đo này giải thích vì sao vẫn cần tối ưu bộ nhớ.

GD20 và GD21 bổ sung phép kiểm chứng cho trò chơi khác, không tạo chính sách chuyên gia thay thế GD19. Mỗi cặp dùng cùng dữ liệu. Có 14 cấu hình, 6 hạt giống, 168 lượt chạy trong tiến trình riêng. Đảo thứ tự theo hạt giống. Đo tổng thời gian cập nhật, loại phần khởi tạo và kiểm tra. Mọi mã băm hành động của 27 ca trùng GD19 đều khớp. Không ghi nhận vi phạm trong 27.648 quyết định của hai chính sách.

| Cấu hình | GD19–21, ms | GD22, ms | Trung vị tỉ số từng cặp | Bit GD19 / GD22 | Regret GD19 / GD22 |
|---|---:|---:|---:|---:|---:|
| Miền giữa, T = 128 | 92,39 | 100,97 | 1,107 | 76 / 173 | 17,91 / 18,03 |
| Miền giữa, T = 1024 | 903,43 | 1315,75 | 1,461 | 93 / 218 | 95,34 / 96,67 |
| Không biết trước T, 128 lượt | 5472,11 | 5174,34 | 0,966 | 79 / 177 | 22,16 / 22,24 |
| Nhãn theo lô, T = 128 | 157,82 | 165,79 | 1,092 | 112,5 / 165 | −5,62 / −4,45 |

Các cột thời gian, bit và regret là trung vị theo phiên bản. Bit đo thành phần lớn nhất của tử hoặc mẫu hành động trong một lần chạy. Ở T = 1024 cả sáu tỉ số đều lớn hơn 1, trong khoảng 1,359–1,657. Tỉ số thời gian CPU trung vị là 1,456. Ở cấu hình không biết trước T với 128 lượt, khoảng 0,876–1,041 đi qua 1. Không nên quảng bá GD22 nhanh hơn. Thử riêng hệ số 3 trên 42 ca sau benchmark không phát sinh vi phạm nhưng regret trung vị tại T = 1024 tăng lên 107,64. Giữ hệ số 12 trong bản chính. Dữ liệu GD23 là tổng hợp.

## Phản biện mô phỏng và quyết định

1. **Lý thuyết.** Điểm mạnh của bài là cận theo từng lịch đi cùng chính sách chung cho nhiều lịch, ba miền ngân sách và thuật toán hữu tỉ. Đề nghị một chuyên gia kiểm lại Bổ đề 7, 9, Định lý 10 và cách chuyển sang Định lý 13. Một người khác nên dựng lại độc lập bất đẳng thức số dư và thứ tự lượng từ của Định lý 18. Đây là khuyến nghị chuyên môn của nhóm nghiên cứu.
2. **Tính mới.** Blum & Shao (2020), Định lý 1, đã có lập luận hai khối về hai loại tổn thất. Điểm mới tiềm năng nằm ở cận hai phía đồng đều theo λ, nguồn luôn dương và ngân sách cứng. Chưa loại trừ một phép quy giản bảo toàn tốc độ cho quỹ đạo cụ thể của Braverman và cộng sự. Không tuyên bố đầu tiên hay phủ định toàn bộ framework. Việc rà tài liệu không chứng minh tính ưu tiên tuyệt đối.
3. **Thực nghiệm.** Tốc độ không phải luận cứ chính. Nếu muốn nêu ưu thế triển khai, cần xử lý mẫu số của sổ tiền trên dữ liệu có độ chính xác không đồng nhất và đo lại. Bản hiện tại công bố cả kết quả bất lợi.
4. **Hồ sơ.** Bản dùng jmlr2e, 35 trang, 5 từ khóa, 22 tài liệu trích dẫn và phần tóm tắt 180 đơn vị cách trắng. Chưa có danh tính, địa chỉ, email tác giả liên hệ và xác nhận đồng thuận, bản trùng, tài trợ, xung đột cũng như đề cử biên tập viên và phản biện đã lọc xung đột. Bản công khai đang ghi rõ hỗ trợ AI. Cần tác giả thật xác nhận trách nhiệm và nội dung. Tài liệu hướng dẫn ở https://www.jmlr.org/author-info.html.

Kết luận nội bộ là chuyển sang đọc phản biện ngoài trước khi mở thêm nhánh định lý. Nếu bác được đóng góp phụ về bộ sửa, vẫn cần đánh giá riêng kết quả minimax chính. Không có cơ sở ước lượng xác suất được nhận.
