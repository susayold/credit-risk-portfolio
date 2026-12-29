# GD17 · Thuật toán đạt cận ba miền ngân sách

**29/12/2026 · Báo cáo tự thẩm định có hỗ trợ AI.** Bản tiếng Anh 38 trang theo mẫu JMLR. Đây là bản nghiên cứu chưa nộp, chưa có người phản biện độc lập.

## Quyết định

Đáng nhắm Q1. Chưa nên nộp ngay. So với GD16, thay đổi quan trọng nằm ở Định lý 10, trang 17–21. Chứng minh thứ hai đưa ra thuật toán xác định, dùng được khi không có phân phối đầu vào, lịch phản hồi hoặc thời hạn đã biết. Khẳng định thời gian đa thức chỉ áp dụng cho mô hình đếm phép toán số thực chính xác. Tính ổn định khi làm tròn và độ phức tạp theo số bit vẫn còn mở.

## 1. Thử bác bỏ Định lý 2 của GD16

Giữ giả thiết của bản cũ. Thu nhập mỗi lượt bằng một. Trần bước m = 2 + ε cố định trong từng lần chạy, 0 ≤ ε ≤ 1. Chuyên gia có số dư tối đa h và người học không bị chặn trên số dư. Phải giữ chỗ toàn bộ bước chưa có nhãn. Lịch và nhãn có thể tương quan, đầu vào ngoại sinh với người học. Đặt k = floor(log₂ K) với K ≥ 2. Độ khó thông tin Γ là Gₖ(d) ở công thức (1).

| Điểm có thể sai | Cách kiểm tra | Kết luận nội bộ |
|---|---|---|
| Thay chuyên gia thắng bằng phân phối có điều kiện quá sớm | Kiểm tra độ lệch phí theo tổng khoảng cách hậu nghiệm tại lúc phát hành và trả nhãn | Không thấy vi phạm trên 40 phân phối mới, trọng số không đều |
| Coi số dư thật là quan sát được | Dùng 14 nút mà cùng lịch sử công khai có nhiều số dư thật | Cần phép chiếu trong chứng minh GD16 |
| Dừng sai thời điểm khi tràn tiền | Kiểm tra đẳng thức phương sai dừng bằng phân số, có 618 đường dừng bên trong thời hạn | Không thấy vi phạm trong bộ thử |
| Nhánh xác suất bằng không | 160 ví dụ mở rộng bằng hành động 0 từ lịch sử chưa gặp | Hỗ trợ trực giác khả thi, không kiểm chứng được định lý compact |
| Cắt trạng thái ở cả hai phía | Sau 300 phản hồi −1 và 12 phản hồi +2, ở lượt 313 tổng là −276 nhưng trạng thái cắt hai phía cho giá dương | Bác bỏ cách tái sử dụng máy móc bổ đề cũ để suy ra tính chất mới. Bổ đề gốc không đòi hỏi tính chất đó |

Chưa có phản ví dụ cho Định lý 2. Chứng minh mới không dùng tiên nghiệm, phép chiếu số dư hay compact. Hai chứng minh vẫn dùng chung bất đẳng thức chuyển động, một số kết quả của bài toán chuyên gia và cận dưới. Không thể coi đây là hai thẩm định độc lập toàn bộ định lý.

## 2. Thuật toán

Bản thảo đề xuất cùng bậc Γ + min{ε²T, εh√k, ε³ᐟ²√(hT)} cho cả cận trên và cận dưới, với hằng số đồng đều.

| Miền ở thời hạn T | Hạng cộng thêm | Cách thực hiện trong một pha |
|---|---|---|
| hk ≤ εT | εh√k | Điều chỉnh trọng số theo kỷ lục số dư và giá bị chặn trên |
| εT/k < h < εT | ε³ᐟ²√(hT) | Tính giá từng lần giữ chỗ và hoàn tiền, ghép lại theo chỉ số ban đầu |
| h ≥ εT | ε²T | Dùng quy tắc co của GD15 |

Ở biên, hai công thức kề nhau cho cùng giá trị. Khi ε bằng 0 dùng nhánh cuối. Khi k bằng 1 miền giữa rỗng. Trong phiên bản anytime thay T trong việc chọn nhánh bằng độ dài ảo N của pha. N do mức độ khó đã quan sát quyết định. Không truyền T thật vào Anytime.

Điểm mới của miền giữa là thế năng Φ = J + exp((Y−J)/B)(B+z). Y là tổng chi phí đang ghi sổ theo trọng số lúc phát hành trừ thu nhập. J là kỷ lục cao nhất của Y. z là số dư theo trọng số hiện tại. Thế năng tuyến tính theo z nên việc thay đổi trọng số không phát sinh phần dư bậc hai theo z. Phải tách từng lần hoàn tiền trong một lô. Chặn sai lệch giá bằng số sự kiện trên mỗi khoảng cho phép dùng lại Γ ngay cả khi lịch phụ thuộc vào nhãn.

**Các điểm cần người khác đọc lại.** Dấu trong bất đẳng thức ở Bổ đề 11, đổi trọng số giữa hai lượt trong Mục 8.4, bất đẳng thức ghép giá khi nhiều nhãn về đồng thời và phép chuyển độ dài ảo sang cận mọi tiền tố ở Mục 8.5. Cận dưới vẫn phụ thuộc vào tính khả thi của sổ riêng ở Mục 7.3.

## 3. Kiểm tra thực thi

| Phép kiểm tra | Kết quả |
|---|---|
| 121 luồng miền nhỏ, 60 miền giữa, 61 miền lớn, 25 luồng anytime | 12.784 quyết định, không thấy vượt ngân sách ở sai số cho phép 10⁻⁷ |
| Đối chiếu từng sự kiện miền giữa trong bộ đầu | 5.047 sự kiện, 2.167 lần hoàn |
| Bộ bổ sung khi giá ít được kích hoạt | 80 luồng, 5.952 quyết định, 1.376 lần co thật sự trên lượt chơi |
| Tính lại số dư bằng tổng hậu tố thay cho cây | 90 luồng, 2.880 lượt, 1.813 lần hoàn |
| Kiểm tra tại các điểm gãy của hàm lợi ích | 34.848 bộ số hữu tỉ |
| So sánh chứng chỉ độ khó với SLSQP | 48 lịch nhỏ, cả 48 lần bộ giải báo hội tụ |
| Điểm biên giữa ba miền | 18 cấu hình |

Giá dương chỉ xuất hiện 4 lần trong nhóm lượt chơi được theo dõi ban đầu. Vì vậy cần nhóm gây áp lực bổ sung với chuyên gia có vốn đầu pha bằng h. Nhóm này kiểm tra giả thiết mạnh của bổ đề khởi động lại. Bộ hậu tố dùng trọng số do chương trình chính sinh. SLSQP không xác nhận tối ưu toàn cục bằng chứng chỉ chính xác. Không suy ra tốc độ tiệm cận, hiệu quả tín dụng thực tế hay độ an toàn triển khai từ các thử nghiệm ngắn.

## 4. Quy giản về Braverman

Đã kiểm tra lại bản [Optimally Pacing Budget Spending and Learning](https://arxiv.org/abs/2610.11074) v1. Các đoạn trọng yếu là Giả thiết 2.1, định nghĩa subpacing, Định lý 4.6 và công thức (32)–(33) của Định lý 5.5. Phần đuôi trong Định lý 4.6 có điều kiện bật khoản dư. Không thể mặc định mọi trường hợp đều phải trả phần dư tuyến tính.

**Điều quy giản được.** Ở một lần tính sổ cố định có thể xây chứng cứ subpacing. Cộng phần thu nhập bị bỏ rồi chuẩn hóa còn cho phép đạt pacing đối xứng tại lần tính sổ đó.

**Điều chưa suy ra được.** Với một tài nguyên, mức nền b₀, chi phí mã hóa ít nhất b₀ lần harm và thưởng mã hóa ít nhất a lần gain, Mệnh đề 12 cho thấy có chuỗi mà phần đuôi của cận công bố sau đổi đơn vị ít nhất h/10. Kết luận cần các giả thiết của định lý được áp dụng và từng chuyên gia khả thi phải thuộc lớp so sánh đã mã hóa. Ví dụ dùng T−h lượt đầu có kết quả 1 và h lượt cuối có kết quả 0, h nguyên từ 1 đến T/2. Một chuyên gia thu lợi đầu kỳ, một người tiết kiệm rồi chi hai đơn vị mỗi lượt cuối.

Khi h xấp xỉ T³ᐟ⁴, ε = T⁻¹ᐟ⁸, k = 1 và phản hồi ngay, cận mới có bậc T⁵ᐟ⁸. Riêng phần đuôi của cận chuyển đổi đã có bậc ít nhất T³ᐟ⁴. Đây là trở ngại cho lớp quy giản trực tiếp nêu trên. Không phải cận dưới cho regret thực của thuật toán Braverman. Chưa loại trừ ánh xạ nhiều tài nguyên, đổi thưởng bằng khoản bù có dấu hay phân tích lại thuật toán cũ.

## 5. Đánh giá Q1

[Journal of Machine Learning Research](https://www.jmlr.org/author-info.html) phù hợp với đóng góp lý thuyết có phạm vi rộng. [SCImago 2025](https://www.scimagojr.com/journalsearch.php?q=20969&tip=sid) ghi Q1 ngành Software. Phân hạng JCR theo quy định riêng của cơ sở chưa được xác nhận.

Nếu chứng minh được xác nhận, đóng góp đáng bảo vệ nhất là cận khớp ba miền kèm thuật toán nhân quả, sau đó là giới hạn định lượng của phép chuyển đổi trực tiếp. Kết quả chưa chứng minh ưu tiên toàn cầu. P∞ ≤ 2 tổng quát vẫn mở và không dùng trong Định lý 10.

Trước khi nộp, ưu tiên thẩm định bên ngoài Mục 8 cùng các bổ đề phụ thuộc, kiểm tra số bit và sai số khi so tiền ngay sát biên, bổ sung thực nghiệm thời gian và bộ nhớ trên chuỗi lớn, rút phụ lục trò chơi nhị phân nếu làm loãng trọng tâm. Xác nhận thông tin tác giả, tài trợ, đóng góp và việc dùng AI. Chưa có quyết định biên tập hay xác suất nhận bài.
