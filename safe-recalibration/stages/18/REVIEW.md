# GD18 | Thẩm định trước khi gửi JMLR

Ngày 29/12/2026 · Phản biện mô phỏng do AI thực hiện · Chưa nộp bài

**Kết luận.** Nên giữ mục tiêu JMLR và tiếp tục thẩm định. Tôi sẽ yêu cầu sửa lớn nếu chấm bản hiện tại. Đóng góp có sức nặng nhất là cận minimax chung theo lịch trễ và ba miền ngân sách, kèm một thuật toán hữu tỉ có thể kiểm tra từng quyết định. Điểm yếu chính là mức độ độc lập của kiểm chứng và phạm vi của lập luận về các phép quy giản.

## 1. Phản ví dụ phá được điều gì?

Định lý 10 GD17 đếm phép tính trên số thực, kể cả hàm mũ. Chưa tìm thấy phản ví dụ cho phát biểu đó. Đã tìm được phản ví dụ cho việc dùng mã binary64 GD17 để bảo đảm ngân sách. Đây là lỗi ảnh hưởng tới quyết định thực tế dù lời khuyên của cả hai chuyên gia đều hợp lệ.

Dùng T = h = 51, K = 2, m = 2, mỗi nhãn về ngay trước lượt kế tiếp. Lần lượt lặp các bộ (lời khuyên 1, lời khuyên 2, nhãn) sau.

| Số lần | Bộ giá trị |
|---:|---|
| 6 | (0, 0, 0) |
| 3 | (2, 0, 2) |
| 9 | (2, 1, −2⁶⁰) |
| 12 | (0, 2, 2) |
| 21 | (1, 2, −2⁶⁰) |

Ở nhãn âm này, phí thật bằng toàn bộ hành động. Trong phép trừ hai sai số tuyệt đối của GD17, hai số lớn làm tròn thành cùng giá trị. Đọc từng đầu ra binary64 đúng như phân số nó biểu diễn, lần đầu vi phạm ở lượt 44. Hết lượt 51, sổ nội bộ còn ghi khoảng 1,9932 đơn vị phí trong khi phí thực đạt 58,2744. Trong phép thử thứ hai, đổi nhãn từ 2 sang 2⁶⁰ giữ nguyên hàm lợi ích trên toàn miền hành động nhưng làm regret mã cũ tăng từ 4,3290 lên 64,5 sau 128 lượt. Đây là phép thử cực trị hợp lệ theo mô hình. Chưa có bằng chứng tần suất lỗi đó trong dữ liệu tín dụng thông thường.

| Biến thể | Phí trên chuỗi 51 lượt | Điều có thể kết luận |
|---|---:|---|
| GD17 | 58,2744 | Vượt 7,2744 đơn vị |
| Guarded | 49,7709 | Chặn từng đầu ra bằng sổ ngoài chính xác. Bộ giải bên trong vẫn có thể lỗi, chưa có cận regret cho biến thể này |
| BitPolicy | 48,9214 | Qua phép thử và có chứng minh riêng ở Định lý 13 với đầu vào hữu tỉ |

## 2. Phản biện A về chứng minh

**Câu hỏi khó nhất.** Làm tròn một số có thể đổi hẳn nhánh quyết định tại ngưỡng tiền. Tại sao regret không bị cộng dồn theo số lần đổi nhánh?

Chứng minh GD18 đánh giá trực tiếp quỹ đạo hữu tỉ. Kiểm tra sổ tiền và biên bão hòa dùng số chính xác. Căn làm tròn lên được áp dụng cho năng lượng tích lũy của từng khoảng, giữ sai lệch tổng không quá N/M. Tại ngưỡng scalar, thử 0 rồi 1 trước khi chia đôi. Ở miền trung gian, vẫn phân tích thế năng mũ chính xác trên chính các trọng số hữu tỉ. Chỉ giá đưa vào hướng cập nhật và mức thu nhỏ đề xuất được xấp xỉ. Chi phí mới lần lượt không quá 2εhN/M và 3εhN/(BM). Chứng minh không đòi hỏi hai bản cùng chơi ở các lượt như nhau.

| Điểm thử phá | Kết quả và giới hạn |
|---|---|
| Chặn trạng thái một phía | Xóa khoản tiết kiệm quá lớn bằng chặn hai phía phá được suy luận của bổ đề tiền. Cách chặn một phía vẫn giữ được tổng đầu vào đã quan sát làm cận trên. Kiểm tra 40 trường hợp mặt biên |
| Nhãn về đồng thời | Phải giữ danh sách cũ để tính năng lượng bước vừa qua, dù nhãn vừa rời danh sách. Đối soát lại 61 đợt có nhiều nhãn |
| Ranh giới h k = εN và h = εN | Kiểm tra bằng phân số đúng ở biên và cách biên 2⁻⁸⁰. Có cả h = 0, ε = 0 và k > N |
| Bão hòa và restart | Ghi 165 lần quan sát khoảng tồn đọng đã bão hòa trong bộ bổ sung. Kiểm tra 18 trường hợp có lịch cực trị và 6 lịch chia khối với nghiệm biết trước |
| Chi phí bit | M nằm giữa 512 và 1024 lần K(N+1)³. Mỗi lần chuyển khối lượng tăng mục tiêu ít nhất 3/(4M⌈√s⌉). Tối đa O(M N^(3/2) log(2K)) lần chuyển mỗi lần giải. Tử và mẫu của các phân số trung gian được phân tích riêng ở cuối Mục 9 |

Với L là số bit tối đa của từng tử hoặc mẫu đầu vào, cận là đa thức theo T, K, L. Cận không khẳng định thời gian đa thức theo log T, không mô phỏng đúng từng bit quỹ đạo GD17 và không áp dụng sau khi tự ý làm tròn đầu ra. Phần kiểm thử phí độc lập vẫn gọi cùng bộ tối ưu. Kiểm toán độc lập từ một nhóm khác nên tập trung vào bước ghép giá hoàn phí, cận mẫu số và chứng minh cận dưới cho từng lịch.

## 3. Phản biện B về tính mới

Đã đối chiếu [Braverman và cộng sự, bản v1](https://arxiv.org/abs/2610.11074), Giả thiết 2.1, định nghĩa subpacing, (4), Định lý 4.6 và 5.5. Định lý 5.5 yêu cầu lớp chuyên gia mạnh hơn. Mệnh đề 14 chỉ áp dụng khi thỏa giả thiết của kết quả tương ứng.

GD17 xét một tài nguyên và yêu cầu chi phí mã hóa chặn từng phí thật. GD18 cho phép nhiều tài nguyên hữu hạn, lịch chi tiêu thay đổi và bỏ yêu cầu chặn chi phí theo lượt. Đổi lại, mọi dãy hỗn hợp khả thi sau mã hóa phải giải mã thành tổng phí thật khả thi. Cần thêm đường chi phí cố định, hành động rỗng, giải mã theo trọng số và một chuyên gia có tổng thưởng mã hóa ít nhất aT/4. Hai lớp giả thiết không lồng nhau hoàn toàn.

Trên chuỗi hai chuyên gia thay nhau chi 2 sau khi tích lũy, trộn 3/4 chuyên gia đang chi với 1/4 hành động rỗng gây thiệt hại 9T/8. Phải có ít nhất một tài nguyên bác bỏ hỗn hợp đó. Cộng sai lệch hai đầu mỗi khối cho tài nguyên này ép Dᵢ > Bᵢh/(6T). Dùng đúng điều kiện đưa Vᵢ vào cận, phần chi phí sau đổi thang vượt h/50. Với h cỡ T^(3/4) và ε = T^(−1/8), mục tiêu chỉ cỡ T^(5/8).

**Phản biện ngược.** Có thể mã hóa chuyên gia với độ lệch 1/8 và V = 0 bằng cách cộng hằng số vào chi phí rồi trừ tín dụng được giữ lại. Khi h ≥ 5, hỗn hợp sai vẫn lọt qua. Ví dụ cho thấy giả thiết an toàn khi giải mã có vai trò thiết yếu. Mệnh đề chỉ loại cách dùng trực tiếp các biểu thức cận đã nêu. Vẫn có thể xây bộ giải mã tự sửa, chỉ chứng minh an toàn cho quỹ đạo thuật toán thực sự đạt tới hoặc phân tích lại regret bằng thế năng khác. Kiểm thử số gồm 183 cấu hình và 45 trường hợp thoát giả thiết. Đây là kiểm tra bất đẳng thức, chưa phải đối đầu hiệu năng với thuật toán của Braverman.

## 4. Phản biện C về giá trị thực nghiệm

Các số sau là trung vị mili giây cho toàn bộ chuỗi cập nhật trên 3 seed mỗi ô, K = 4, ε = 1/2, nhãn trễ 1–4 lượt, một luồng CPU Xeon Platinum 8573C, Python 3.12.16.

| Chế độ | T | GD17 | Guarded | Hữu tỉ |
|---|---:|---:|---:|---:|
| Nhỏ | 32 | 10,22 | 10,18 | 46,91 |
| Trung gian | 32 | 8,61 | 10,60 | 158,25 |
| Lớn | 32 | 9,40 | 7,35 | 37,34 |
| Anytime | 32 | 37,53 | 49,01 | 751,69 |
| Trung gian | 64 | 30,11 | 28,97 | 534,93 |
| Trung gian | 128 | 65,40 | 82,10 | 1.652,02 |

54 lượt chạy ghép cặp cuối cùng qua kiểm tra sổ chính xác. Lần đầu có 3 lỗi chuyển kiểu tại nhánh lớn của mã cũ, đã lưu riêng và chạy lại toàn bộ sau khi thống nhất kiểu đầu vào. Trong 45 lượt đo quy mô riêng cho GD17, cùng T = 256, K = 8, nhãn về ngay tốn 45,85 ms, theo lô 16 tốn 315,89 ms. Bản anytime theo lô tốn 4.580,25 ms và trung vị 20.779 bước tính chứng nhận. Không có timeout trong 99 lượt cuối. Không suy rộng tốc độ số hữu tỉ lên T = 1024 từ kết quả của bản cũ.

Hai bộ kiểm tra hữu tỉ bao gồm 437 + 654 quyết định theo pha và 84 + 104 quyết định anytime. Không vi phạm nào trong 1.279 quyết định này. Không có dữ liệu tín dụng độc lập mới. Mức phí thấp hơn trên một chuỗi cũng không cho phép kết luận độ chính xác tốt hơn.

## 5. Quyết định biên tập mô phỏng

[SCImago](https://www.scimagojr.com/journalsearch.php?q=20969&tip=sid) xếp JMLR Q1 ngành Software năm 2025. Đây là phân hạng tạp chí theo SJR, không phải xác suất nhận bài hay phân hạng JCR. [Hướng dẫn JMLR](https://www.jmlr.org/author-info.html) nhấn mạnh đóng góp rõ ràng, đối chiếu tiền nhiệm, khả năng tái lập và giá trị thực tiễn của lý thuyết. Bản hiện tại 30 trang kể cả phụ lục. Phần giá chính xác của trò chơi nhị phân và các bảng kiểm cũ còn nguyên trong GD17.

**Nên nhắm Q1. Chưa nên gửi ngay.** Việc chuyển sang số hữu tỉ làm đóng góp thuật toán đáng tin hơn, nhưng tính mới cần dựa trên toàn bộ định lý minimax và cách xử lý ngân sách chung với lịch ẩn. Không nên dùng riêng lỗi số học, thuật toán lưới hoặc Mệnh đề 14 làm tuyên bố đột phá. Chưa có phản biện bên ngoài hoặc bằng chứng loại mọi công trình tương đương.

Ưu tiên trước khi gửi, theo thứ tự tác động đến kết luận.

1. Nhờ người đọc độc lập dựng lại cận dưới, Bổ đề 11, trường hợp trung gian và Định lý 13 chỉ từ phát biểu. Một sai sót tại bất kỳ bước nào sẽ làm thay đổi mức đóng góp.
2. Thử bộ giải mã chỉ sửa hành động khi vượt ngân sách, đo hoặc chặn tổng tổn thất do sửa. Đây là lối thoát quan trọng nhất còn lại của lập luận pacing.
3. Đo thêm độ dài bit trung gian và chi phí cập nhật chứng nhận theo lô lớn, so với đối chứng đơn giản cùng ngân sách. Định vị bài là lý thuyết học trực tuyến. Chỉ đưa tuyên bố ứng dụng tín dụng nếu có đánh giá ngoài mẫu thực sự độc lập.
4. Xác nhận tác giả, đóng góp, hỗ trợ nghiên cứu, công bố dùng AI và phiên bản tài liệu tham khảo trước khi gửi. Chưa gửi bản thảo cho tạp chí hoặc cho bên thứ ba để phản biện.
