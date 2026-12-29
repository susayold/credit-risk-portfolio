# GD22 · Thẩm định thuật toán và quyết định nộp JMLR

29/12/2026 · 33 trang, 17 kết quả đánh số, 21 tài liệu trích dẫn

**Kết luận.** Giữ JMLR làm mục tiêu và chuyển bản này sang vòng đọc chuyên môn độc lập. Chưa nên bấm nộp. Bản mới có một kết quả mạnh hơn về bộ sửa đề xuất, một cách chứng minh gộp và thuật toán hữu tỉ đã thay đổi. Các lập luận đó mới trải qua kiểm tra nội bộ có AI hỗ trợ. Chưa có nhà nghiên cứu bên ngoài xác nhận.

## Thử phá ba kết quả của GD21

| Kết quả | Thử nghiệm chính | Kết luận |
|---|---|---|
| Bổ đề 7 | 192 đường trọng số, 44.269 kiểm tra theo tọa độ, 3.072 khoảng | Chưa thấy sai. 1.976 khoảng bão hòa và 1.096 khoảng dưới ngưỡng |
| Bổ đề 9 | 954 lần chạy, 6.262 kiểm tra điều kiện chọn giá, 7.216 tiền tố | Chưa thấy sai ở các bất đẳng thức được thử. Đã gặp 469 trường hợp cắt ở hai biên |
| Định lý 10 | 3.456 lượt phát hành, 2.142 lượt hoàn phí, 216 phép cộng gộp trên cả đường | Chưa thấy sai. Có 767 lần số hoàn phí theo trọng số gốc khác với theo trọng số lúc nhãn về |
| Bản cũ và mới | 121 chuỗi, mỗi chuỗi 16 lượt. Chạy bản cũ cố định, bản mới cố định và bản mới không biết T | Kiểm tra lại sổ từ đầu ở 1.936 quyết định cho mỗi phiên bản. Không phát hiện vi phạm |

Các con số là phạm vi thử nghiệm. Bổ đề 7 và 9 được kiểm tra bằng Decimal 60 chữ số, sai số cho phép 10⁻⁴². Phần hàm mũ cũ dùng 70 chữ số và dung sai 10⁻⁴⁸. Phí, sổ và thế năng hữu tỉ mới dùng phân số. Các kiểm tra trên cùng đường có phụ thuộc lẫn nhau. Không suy xác suất đúng của một định lý từ số lần kiểm tra.

### Những cách rút gọn bị phản ví dụ bác bỏ

* **Bỏ hiệu chỉnh dịch chuyển trong Bổ đề 7.** Giữ trọng số ở đỉnh thứ nhất trong 10.000 bước, rồi chuyển đều tới đỉnh thứ hai trong 10.000 bước, mọi nhãn đều bị giữ. Tổng khoảng cách ít nhất 20.000, còn cận đã bỏ số hạng tuyến tính dưới 6.223. Phản ví dụ giải thích vai trò của gradient.
* **Cắt cả hai biên cho suy luận về tiền mặt trong Bổ đề 11.** Dùng 300 giá trị −1 rồi 12 giá trị +2. Tổng thật là −276 trong khi giá đối xứng có thể dương. Bổ đề 9 gốc cho phép cắt đối xứng. Kết luận mạnh hơn về thiếu hụt tiền mặt mới đòi cắt một phía.
* **Chỉ đếm thời gian khi ghép giá trong Định lý 10.** Bắt đầu pha với 24 đơn vị, giữ lại 12 khoản dự phòng bằng 3 rồi một khoản bằng 1. Khi trả chung 13 nhãn, độ đổi giá ở khoản cuối bằng 3136/29791, lớn hơn 3/112 nếu chỉ đếm một bước trễ. Cận dùng cả số sự kiện cho 3/8 và vẫn đúng.
* **Sắp lại cả ngân sách theo thứ tự trả nhãn.** Tiết kiệm h lượt rồi chi hai đơn vị h lượt. Nếu nhãn của khối sau về trước, sổ sắp theo nhãn thiếu h dù sổ theo phát hành hợp lệ. Chỉ phản bác cách đổi thứ tự này.

## Có quy giản đồng thời về hai framework được không?

Đối chiếu [Braverman và cộng sự](https://arxiv.org/abs/2610.11074v1), công thức (5), (8), (13), thuật toán 3, Định lý 4.6, 5.5, và [Ryabchenko, Attias, Roy](https://arxiv.org/abs/2602.02634v2), công thức (3), thuật toán 1, Định lý 5.2. Cả hai PDF có trong bộ tài liệu riêng. GD22 dùng lại đúng phiên bản đã lưu, không tính đó là hai bài mới.

Có thể kết hợp ý tưởng giá tài nguyên và phí dịch chuyển vào một chứng minh. Chưa thu được Định lý 10 chỉ bằng cách gọi nguyên hai định lý có sẵn. Cận delayed OCO theo thứ tự quan sát dùng trọng số tại các dịp cập nhật. Trong mô hình của bài này, sổ còn thay đổi ngay ở lần phát hành dù không có nhãn. Một cận chi tiêu cuối kỳ cũng có thể bỏ sót mức vượt lớn nhất trước khi hoàn tiền.

GD22 giữ Y là mức chi vượt đã tính cả dự phòng, J là kỷ lục của Y và z là số dư chuyên gia trộn theo trọng số hiện tại. Mỗi khoản hoàn phải dùng trọng số tại lúc phát hành. Ba miền ngân sách được xử lý như sau.

1. Khi hk≤εN và h<εN, dùng giá tối ưu của một bài toán bậc hai trên [0,1]. Tính phần tín dụng bị mất do trần vào chi phí ảo để Y+z bất biến khi phát hành. Độ trễ của giá được trả bằng năng lượng chuyển trọng số. Trường hợp h=0 dùng trực tiếp giới hạn một đơn vị.
2. Khi εN/k<h<εN, đặt B=12 max(1,√(εhN)), ξ=1+(J−Y)/B. Dùng thế năng J+B/ξ+z/ξ² và giá co 2z/(Bξ³). Thuật toán hữu tỉ làm tròn căn lên rồi tính nghịch đảo, bình phương và lập phương chính xác. Không cần xấp xỉ hàm mũ bằng chuỗi Taylor như GD21.
3. Khi h≥εN hoặc ε=0, giữ cách co có điều kiện tiền mặt của phiên bản trước.

Ký hiệu N chỉ độ dài bài toán con. Cơ chế khởi động lại bằng chứng nhận quan sát được vẫn loại bỏ nhu cầu biết T. Hằng số và hành động ở hai miền đầu thay đổi. Không dùng benchmark tốc độ cũ để quảng cáo cho thuật toán mới. Xem chi tiết giải tích và nguồn tại AUDIT.md và Mục 8.3.

## Mệnh đề 17 mới · Từ chi phí sửa sang regret so với chuyên gia

GD21 cho thấy một nguồn đề xuất có thể rất khó sửa, nhưng bản thân nguồn lại thắng chuyên gia cố định một khoảng đủ lớn để bù chi phí sửa. GD22 xây dựng nguồn khác để kiểm tra chính điểm yếu đó.

Đặt T=4n, m=3, K=5, nhãn về ngay lượt sau. Ba chuyên gia luân phiên hoạt động trong n lượt đầu và hai chuyên gia còn lại chơi 0. Ở 3n lượt sau, bốn chuyên gia đầu chơi 1 và người thứ năm tiếp tục chơi 0. Nguồn chạy Hedge trong khối đầu, có thể dùng thêm chiến lược luân phiên bên trong. Tính H là lợi ích trộn trước khi thêm hành động rỗng và G là lợi ích cao nhất của bốn chuyên gia đầu. Nguồn dành L=floor(max(0,H−G)) lượt để đề xuất 0 rồi khởi động lại Hedge.

Trên **mọi chuỗi**, nguồn vẫn khả thi trong biểu diễn pacing và có cận regret mã hóa

    √(n log(5)/2) + √(3n log(2)/2) + 4n(1−ρ),  ρ=4h/(4h+3).

Trên phân phối khó, các nhãn ở đoạn sau đều bằng 1. Chuyên gia đạt G vẫn nhận đủ 3n lợi ích. Mọi bộ sửa phải trả 0 khi đề xuất bằng 0 đều mất toàn bộ L cơ hội trong thời gian chờ. Vì G+L≥H−1, phần vượt chuẩn không thể che hết thiệt hại. Với từng bộ sửa hợp lệ thuộc lớp này, tồn tại một chuỗi cố định có regret kỳ vọng so với chuyên gia khả thi ít nhất

    (5−2√6)n − 7 − 6√(n log(5)/2).

Khi h=√T, cận trên của nguồn là O(√T) trong thang mã hóa còn cận dưới sau sửa là Ω(T) trong trò chơi gốc. Đây là kết quả cho một nguồn được xây dựng có chủ đích và lớp sửa giữ nguyên 0. Nó bao gồm mọi quy tắc chỉ được giảm đề xuất. Bộ sửa có quyền thay số 0 có thể bỏ qua nguồn và dùng thuật toán của Định lý 10. Không có kết luận rằng thuật toán công bố của Braverman thất bại.

### Kiểm tra hữu hạn

Với n=10.000, T=40.000, K=5 và h=200, cận dưới theo phân số lớn hơn 464,82. Đây là phát biểu tồn tại chuỗi xấu cho từng bộ sửa. Hệ số tăng tuyến tính là kết luận tiệm cận.

Mã kiểm tra đã liệt kê 1.184 lịch sử nhị phân đầu cho n=5,7,10. Đoạn cuối gộp các trạng thái cùng tổng dấu và giữ lợi ích nguồn nhỏ nhất, không đếm thành hàng nghìn tỷ phép mô phỏng. Riêng thí nghiệm dài dùng 32 hạt giống 22000–22031, tính số thực binary64.

| Đại lượng | Trung bình |
|---|---:|
| Lượt chờ | 3.243,31 |
| Regret của nguồn theo thang mã hóa | 145,41 |
| Regret gốc khi chỉ cắt theo tiền mặt | 1.129,96 |
| Regret gốc khi được thay 0 bằng 1 trong đoạn chờ | −2.113,35 |

Hai dòng cuối có cùng chuẩn chuyên gia, có thể so sánh trực tiếp. Dòng nguồn dùng thang đo khác. Regret âm nghĩa là tổng lợi ích vượt chuyên gia cố định tốt nhất. Nhãn cuối được đặt bằng 1 có chủ đích, nên việc đổi hành động này không bảo đảm kết quả tương tự trên dữ liệu khác. Không có kiểm định tín dụng mới.

## Đánh giá nộp JMLR

**Đóng góp chính nên giữ** là cận hai phía theo từng lịch ẩn Γₖ(d)+min{ε²T,εh√k,ε^(3/2)√(hT)}, một chính sách dùng chung không cần biết T và thực thi hữu tỉ đúng ngân sách. **Kết quả phụ đáng ưu tiên** là Mệnh đề 17 vì nó dùng đúng chuẩn so sánh chuyên gia gốc. Phần quy giản về một bit là kết quả riêng. Hệ số khi nhãn về ngay, order cover khi lịch đã biết, và ý tưởng giá tài nguyên đều có tiền lệ gần. Việc ghép chúng làm rõ cơ sở của phương pháp, đồng thời thu hẹp phạm vi có thể tuyên bố mới.

**Đánh giá nội bộ là cần sửa trước khi gửi.** Chưa thấy phản ví dụ cho ba kết quả được hỏi trong mô hình đã nêu. Tính mới chưa được xác minh trên toàn bộ văn liệu. Rủi ro còn lại là một phép phân tích khác cho quỹ đạo thực sự của thuật toán pacing, hoặc lỗi chung trong bổ đề kiểm soát chuyển động. Mệnh đề 17 và thế năng mới cần người đọc chuyên môn tự dựng lại từ đầu. Việc lấy ý kiến như vậy là khuyến nghị của đợt rà soát, không phải điều kiện hành chính của JMLR.

Bản chính giảm từ 35 xuống 33 trang, giữ số thứ tự 1–16, thêm Mệnh đề 17 ở trang 30–31. Các chứng minh thay thế và bảng cũ còn nguyên trong GD21. Trang đầu còn để Research preprint. Tác giả cần hoàn tất thông tin liên hệ, kiểm tra bản công bố trùng, đồng thuận, tài trợ và xung đột lợi ích của các đề cử theo [hướng dẫn JMLR](https://www.jmlr.org/author-info.html). Chưa có thư hay bài nào được gửi đến tạp chí hoặc người phản biện.
