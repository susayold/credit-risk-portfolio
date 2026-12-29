# GD19 | Báo cáo thẩm định trước khi nộp JMLR

Ngày 29/12/2026 · Bản thảo 34 trang · Kiểm tra nội bộ có hỗ trợ của AI

**Khuyến nghị.** Giữ JMLR làm mục tiêu. Nên dừng mở rộng đề tài và chuyển sang vòng đọc độc lập, xác nhận tác giả và chuẩn bị hồ sơ. Chưa gửi ngay bản PDF hiện tại. Chưa có người phản biện bên ngoài và chưa có xác nhận của tác giả về toàn bộ định lý.

## 1. Định lý 13 chịu được những phép thử nào?

Chưa tìm được phản ví dụ cho cận bit khi đầu vào là phân số có tử và mẫu được ghi tường minh, đầu ra được giữ nguyên. Độ phức tạp là đa thức theo số lượt T, số chuyên gia K và độ dài bit đầu vào L. Giá trị h có thể lớn theo hàm mũ của L. Khi h ≥ εN, thuật toán bỏ thành phần cân bằng chuyên gia nên không cần thực hiện số vòng lặp tỷ lệ với h.

| Hướng thử phá | Cách đối chiếu | Kết quả |
|---|---|---|
| Ranh giới ba miền | h ở đúng biên và lệch 2⁻¹⁰⁰, ε rất nhỏ, h = 2³⁰⁰, k > N | Không lệch trạng thái chung |
| Hoàn phí và bão hòa | Đảo thứ tự đầu vào của các nhãn về cùng lượt, dựng lại phí từ sai số tuyệt đối | 129 đợt có nhiều nhãn và 903 lượt quan sát khoảng đã bão hòa |
| Lưới và chọn tọa độ | So trực tiếp với GD18, bao gồm chuỗi làm hỏng GD17 | 3.137 lần chuyển trọng số, 1.267 quyết định trùng nhau và không vượt ngân sách |
| Khởi động lại | Tất cả lịch rút gọn tới 6 lượt, k = 1, 2 | Trùng cả giá trị lẫn số bước của 1.746 cặp chứng nhận |
| Hàm mũ | So phép dừng sớm với đa thức đầy đủ trên 144 đầu vào | Tất cả trùng giá trị làm tròn xuống |
| Phình mẫu số | Lời khuyên phân số có mẫu lẻ khác nhau | Ở T = 32 với mẫu 112 bit, đầu ra tối đa 507 bit và thành phần đã lưu tới 7.385 bit |

Mẫu số tổng có thể gần tích các mẫu khác nhau. Độ dài bit của tích là tổng độ dài thành phần. Mấu chốt là chặn chiều sâu phụ thuộc. Trọng số và giá vô hướng trở lại lưới sau khi giải. Phí đã trả chỉ vào tổng, phép so sánh và lựa chọn nhánh. Giá hoàn phí chỉ dùng số dư của chuyên gia. Không liên tục lấy tích với toàn bộ hành động cũ. Tích chéo trong bộ giải mới được dựng lại trong mỗi vòng. Số bit tạm thời có thể lớn hơn mọi số trong bảng.

Rủi ro còn lại nằm ở việc bảo toàn quỹ đạo khi chuyển sang thư viện khác hoặc làm tròn đầu ra. Cận này chưa chứng minh hiệu năng tốt trên mọi dữ liệu. Lỗi binary64 của GD17 vẫn được giữ làm đối chứng ở GD18.

## 2. Tối ưu mà vẫn giữ quyết định

Dùng số nguyên cho tọa độ trên lưới. Sau mỗi lần chuyển trọng số chỉ hai đạo hàm thành phần thay đổi. Tính lại số dư từ khoản hoàn sớm nhất bị sửa. Dùng mẫu số chung khi kiểm tra hướng tiến trong bài toán chứng nhận. Với tổng Taylor Sⱼ và số hạng cuối Pⱼ, nếu tỷ số tiếp theo không quá 1/2 thì phần còn lại không quá Pⱼ. Khi q = floor(M/Sⱼ) và q(Sⱼ + Pⱼ) ≤ M, có thể dừng với đúng cùng giá trị q.

Trung vị thời gian cập nhật toàn chuỗi, mili giây. Cùng máy, cùng ba seed, K = 4, ε = 1/2, trễ đều từ một đến bốn lượt. Thứ tự thực hiện luân phiên. Tỷ số dùng hai trung vị đo lại trong GD19.

| Chế độ | T | GD17 | GD18 hữu tỉ | GD19 hữu tỉ | Nhanh hơn GD18 |
|---|---:|---:|---:|---:|---:|
| Nhỏ | 32 | 7,73 | 41,79 | 10,90 | 3,84× |
| Trung gian | 32 | 6,37 | 121,73 | 11,34 | 10,73× |
| Lớn | 32 | 6,88 | 34,08 | 8,06 | 4,23× |
| Anytime | 32 | 31,30 | 666,79 | 61,82 | 10,79× |
| Trung gian | 64 | 22,49 | 447,08 | 36,17 | 12,36× |
| Trung gian | 128 | 58,67 | 1.282,15 | 86,26 | 14,87× |
| Trung gian | 256 | 161,20 | 3.355,70 | 221,64 | 15,14× |
| Anytime | 64 | 130,11 | 6.700,05 | 419,89 | 15,96× |
| Trung gian | 1.024 | 691,04 | Không chạy | 972,46 | Chưa đo |

78 lượt chạy hoàn tất, cả 24 cặp hữu tỉ trùng mã băm chuỗi hành động. Ở T = 128, bản mới tốn khoảng 1,47 lần thời gian GD17. Kết quả này không áp dụng mặc định cho K lớn, mẫu số dài hay các lịch khác. Ba seed chỉ đủ mô tả thời gian của bộ kiểm tra này. Không có holdout tín dụng mới.

## 3. Bộ giải mã tự sửa và giới hạn của phép quy giản

**Định lý 15 đề xuất.** Với 2 ≤ m ≤ 3, nếu dùng mọi cách sửa nhân quả để bảo đảm ngân sách, mức mất lợi ích tệ nhất tối ưu so với chính đề xuất không bị ràng buộc nằm giữa cₘT và cₘT + O(Γ₁), trong đó cₘ = (√m − √2)². Nhãn về ở lượt kế tiếp cho hệ số tiệm cận đúng cₘ với m cố định. Nếu giấu mọi nhãn suốt kỳ, giá trị đúng bằng (m − 1)T.

Cận dưới dùng đề xuất m mọi lượt và nhãn 0 với xác suất q = 1/√(2m), còn lại là m. Ngân sách ép tổng hành động kỳ vọng không quá T/q. Cận trên tối ưu hóa chính xác biểu thức λ(m−2−λ)/(2+λ) trong phép thu nhỏ, đạt cực đại tại λ = √(2m) − 2. Với m gần 2, cₘ xấp xỉ (m−2)²/8. Khi m = 2, phần tuyến tính triệt tiêu, số hạng theo lịch vẫn có thể lớn.

**Mệnh đề 16 đề xuất.** Dùng ba chuyên gia dành hai lượt đầu để tích lũy rồi thay nhau đề xuất m. Nguồn dùng Hedge trên ba chuyên gia và một quy tắc luân phiên, trộn thêm hành động rỗng. Nguồn này có regret mã hóa không quá √(T log(4)/2) + Tm/(4h+m), chi phí mã hóa không vượt mức nền ở từng lượt. Mọi bộ sửa nhân quả vẫn có thể mất ít nhất cₘT trừ 2m và sáu lần cận regret mã hóa khi đối chiếu với đề xuất. Khi h = T^(3/4), ε = T^(−1/8), chi phí sửa tách riêng có thể cỡ T^(3/4), trong khi đích regret chuyên gia cỡ T^(5/8).

**Giới hạn kết luận.** Nguồn trên được dựng để thử phép suy luận từ hai thuộc tính khả thi và regret nhỏ. Chưa có chứng minh rằng thuật toán cụ thể trong [Braverman và cộng sự](https://arxiv.org/abs/2610.11074) sinh chính các quỹ đạo này. Một phân tích ghép phần lợi vượt chuyên gia với chi phí sửa vẫn có thể thành công. Việc cộng độc lập hai cận là điểm bị bác bỏ.

Minh họa với T = 8.192, m = 3, 12 seed. Sửa bằng cách chặn ở tiền khả dụng làm mất trung bình 579,40 so với đề xuất, nhưng regret so với chuyên gia tốt nhất là −2.078,59. Với giá vô hướng, hai con số là 657,37 và −2.000,62. Các số âm cho thấy hành động sau sửa vẫn thắng chuyên gia cố định. Bộ mô phỏng này dùng số thực, sai số cho phép 10⁻⁸, tách riêng khỏi kiểm tra chính xác của thuật toán hữu tỉ.

## 4. Kiểm tra lại minimax

Phụ lục B đưa ra đường chứng minh bổ sung. Một số bước có tính độc lập về phương pháp, chưa có sự độc lập về người đánh giá.

- Thay tín hiệu Gaussian bằng hữu hạn dấu ngẫu nhiên. Ghép tương quan qua hàm sin, lấy cận dưới Γₖ/(8√2) bằng khai triển các số hạng bậc lẻ. Lấy giới hạn các phân phối hữu tỉ sau cùng.
- Thay bước đi dừng bằng martingale lượng giác bị chặn. Có thể giữ chuyên gia ở cả các cửa sổ có nguy cơ tràn bằng thế năng phần dương bình phương và một cận thô khi h quá nhỏ.
- Hướng cận trên bỏ qua tồn tại Bayesian, tách ba phần regret rồi kiểm tra hệ số chuyển động, năng lượng và chi phí ghép giá. Vẫn dùng chung các bổ đề khoảng trễ, giá vô hướng và ghép sự kiện của chứng minh chính.
- Bộ giải độc lập với mã dự đoán đã kiểm tra 306 trò chơi chuyên gia và 45 trò chơi sửa đề xuất. Các nghiệm LP dùng HiGHS, kiểm tra đối ngẫu và khả thi tới 10⁻⁷. Lưới khối lượng dùng mẫu số 6k. Không coi nghiệm lưới là cực đại liên tục.
- Liệt kê chính xác 13.056 đường nhãn của cửa sổ riêng, 50.816 bước kiểm tra bất đẳng thức thế năng, 50 cấu hình khoảng rộng và 46 cấu hình khoảng hẹp. Không dùng mã thuật toán dự đoán cho phép kiểm này.

## 5. Đủ nộp JMLR chưa?

| Tiêu chí | Nhận định |
|---|---|
| Câu hỏi nghiên cứu và sự ăn khớp với JMLR | Đủ để nhắm tới tạp chí lý thuyết học máy |
| Tính mới | Cận chung, chính sách hữu tỉ và tách chi phí sửa khỏi regret tạo thành câu chuyện thống nhất. Chưa chứng nhận ưu tiên tuyệt đối |
| Tính đúng | Chưa tìm ra phản ví dụ trong phạm vi nêu trên. Cần người đọc khác dựng lại Bổ đề 11, ghép giá và giới hạn độ dài bit |
| Khả năng tái lập | Có mã, seed, bảng thô, kiểm tra chéo và mã băm. Hiệu năng chưa được khảo sát rộng với K lớn |
| Hồ sơ nộp bài | Cần tác giả xác nhận danh tính, liên hệ, đóng góp, tài trợ, xung đột lợi ích, phiên bản có giao thoa, đồng thuận và danh sách đề cử |

Theo [hướng dẫn JMLR](https://www.jmlr.org/author-info.html), bài dùng mẫu LaTeX của tạp chí. Bản hiện tại 34 trang, có năm từ khóa và tóm tắt dưới 200 từ. Hồ sơ cần thư đi kèm và thông tin tác giả thật. Đã chuẩn bị khung thư tiếng Anh trong gói JMLR riêng. Kiểm tra lại [danh sách Action Editors](https://jmlr.org/editorial-board.html) cùng quan hệ hợp tác của toàn bộ tác giả trước khi gửi. Vòng đọc bên ngoài là khuyến nghị khoa học của báo cáo này.

**Quyết định nội bộ.** Dừng thêm định lý vào bản chính. Chuyển cho người đọc độc lập với ba câu hỏi cụ thể. Giá hoàn phí trước và sau từng sự kiện đã được ghép đúng khi cả lô cùng về chưa? Có mẫu số nào được nhân lặp lại qua các hành động thay vì trở về lưới không? Kết quả nào về pacing đã cho phép bù trực tiếp lợi vượt chuyên gia vào chi phí sửa? Chỉ nộp sau khi tác giả đánh giá được câu trả lời và hoàn tất hồ sơ.
