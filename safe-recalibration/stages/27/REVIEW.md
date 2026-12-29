# GD27 · Phản biện trước khi gửi JMLR

**30/12/2026 · Khuyến nghị tiếp tục nhắm JMLR và gửi bản này cho chuyên gia đọc trước. Chưa nên nộp ngay.** Đây là thẩm định nội bộ có hỗ trợ AI. Chưa có phản biện bên ngoài hay quyết định của tạp chí.

## 1. Kết luận khoa học

**Mệnh đề 20, trang 31–32.** Chưa tìm thấy phản ví dụ khi giữ đầy đủ giả thiết. Khoản dịch chuyển D_* xuất hiện vì đề xuất được chọn tại thời điểm phát hành, trong khi lợi ích chỉ được ghi nhận khi nhãn về. Cận ngắn của GD26 vẫn cần điều kiện tổng khoảng cách sự kiện tuyến tính.

**Mệnh đề 21, trang 32.** Nếu bỏ D_* và giữ nguyên bộ điều khiển GD26, kết luận mạnh hơn là sai. Chọn T = 4L², h = 2L, hai chuyên gia và m = 3. Sau 2L lượt tích tiền, lặp 2L−1 cặp lô. Mỗi lô dài L lượt với tư vấn (0,1), nhãn đồng loạt bằng một rồi bằng không, chỉ công bố sau khi hết lô. Số dư chuyên gia đều đầy nên giá tài nguyên không phân biệt hai người. Thuật toán tăng trọng số của chuyên gia thứ hai ngay trước lô mà chuyên gia này thua. Sau từng cặp, hai chuyên gia hòa nhau.

Đặt P = 2L−1 và δ = 1/(1+exp(−1/64))−1/2. Khi đó regret bằng PLδ, D_* bằng 2P(L−1)δ, còn 𝒢₁ bằng √(2L+2PL²). Hai đại lượng đầu tăng tuyến tính theo T và đại lượng thứ ba tăng theo T^(3/4). Bước sửa tiền không đổi hành động trên ví dụ này. Đây là giới hạn của cách mã hóa và cách chọn hệ số cụ thể. Chưa thể suy rộng sang mọi thuật toán của Braverman.

**Hai bản không cần biết trước T.**

| | Chia pha theo sự kiện | Sửa theo nhãn đang chờ |
|---|---|---|
| Mã | Epoch | Anchored |
| Bước tối ưu | Giữ bước tối ưu của Algorithm 3, khởi động lại bài toán ảo | Đổi hàm mục tiêu, đưa cả chênh lệch so với mức chi cao nhất và từng nhãn chưa về vào cập nhật |
| Ràng buộc gốc | Duy trì một sổ thật liên tục | Duy trì một sổ thật liên tục |
| Đầu vào biết trước | K, h, m | K, h, m |
| Cận tổng quát | O(𝒢₁ + (√T+h)√k + D_*) | O(𝒢_k + εh√k) |
| Giới hạn | Còn phụ thuộc dịch chuyển | Có thể yếu hơn Định lý 10 khi h lớn |

**Định lý 22, trang 33–34.** Trên đồng hồ sự kiện, mỗi nhãn tạo một đoạn đóng từ lúc phát hành tới cả sự kiện nhận nhãn. Đẩy khối lượng xác suất về lượt phát hành gần nhất và đưa ngược lên các sự kiện phát hành cho thấy độ phức tạp theo đoạn bằng đúng 𝒢_k gốc. Nhờ vậy có thể tái sử dụng Bổ đề 7, hấp thụ chi phí dịch chuyển vào bất đẳng thức regret. Với h ≤ √T, cận còn O(𝒢_k) trên mọi lịch, kể cả nhãn về theo lô, sai thứ tự hoặc chưa về cuối kỳ. D_* thực tế vẫn có thể lớn. Một tài nguyên ở đây vẫn đòi hỏi lưu số dư theo chuyên gia và các nhãn đang chờ. Định lý dùng số thực lý tưởng.

## 2. Các phép thử phá chứng minh

- Kiểm tra vòng lặp logic trong chứng minh ổn định của Mệnh đề 20, dấu của Z âm, thứ tự cập nhật giá và số dư. Hệ số kiểm tra tài nguyên phải bằng ε/2.
- Dựng lại số dư từ lịch sử và điều kiện tối ưu từ đầu trên 2.420 đường chạy gồm 20.708 sự kiện. Ghi nhận 6.449 tiền tố có Z âm và 2.059 nhãn vượt qua ranh giới pha. Sai số lớn nhất khi tính lại phương trình trọng số KL xấp xỉ 2,78 × 10⁻¹⁶. Đây là kiểm tra độc lập công thức trên cùng vết chạy.
- Thử thay đổi nhãn chưa công bố và cắt ngắn luồng. Những cặp đã thử có cùng hành động và đề xuất trên phần lịch sử trùng nhau. Bản chia pha vẫn ghi nhận lợi ích nhãn từ pha cũ, không cấp lại ngân sách thật.
- Phản ví dụ đúng h = √T được đối chiếu bằng thực thi ở T = 16, 64, 256. Các dòng lớn hơn trong results/square.csv chỉ tính công thức. Năm lô đo thời gian riêng dùng h = L, T = L + 2L².

## 3. Benchmark và kết quả bất lợi

Tổng cộng 308 lượt chạy, 25.544 quyết định sau sửa, không ghi nhận vi phạm chi phí bằng phân số. Chạy lại khớp mọi chuỗi hành động, gồm 144 trường hợp đối chiếu với kho GD26. Dữ liệu tổng hợp. Bảng dưới dùng 24 đường chạy mỗi T với K = 4, h = √T, m = 3. Mỗi ô là regret trung bình / trung vị tổng thời gian cập nhật (ms).

| Thuật toán | T = 16 | T = 64 | T = 144 |
|---|---:|---:|---:|
| GD26 biết T | 1,933 / 2,36 | 0,974 / 10,33 | 3,427 / 24,63 |
| Chia pha | 1,937 / 1,96 | 0,972 / 10,01 | 3,556 / 25,06 |
| Sửa theo sự kiện | 2,098 / 3,47 | 2,007 / 29,20 | 3,654 / 103,89 |
| Entropy GD26 không biết T | 1,821 / 2,05 | 2,307 / 12,86 | 4,184 / 36,55 |

So với GD26 biết T, bản sửa có regret cao hơn ở 42/72 cặp, chênh trung bình +0,475 và trung vị tỷ số thời gian 2,17. So với entropy GD26 không biết T, bản sửa có regret thấp hơn ở 38/72 cặp, chênh trung bình −0,184, chậm hơn khoảng 2,05 lần theo trung vị tỷ số. Trên lô riêng T = 528 bản sửa có regret 12,568 so với 1,393 của bản biết T. Hệ số của cận dưới tuyến tính nhỏ. Không có bằng chứng bản sửa thắng trên mẫu hữu hạn. Các lịch dùng lại seed và đầu vào, không thể diễn giải như 72 mẫu độc lập. Không có kiểm định mới trên khoản vay thực tế.

## 4. Phản biện mô phỏng và quyết định

**Phản biện lý thuyết.** Bằng chứng rõ nhất là một họ đầu vào phân tách hai chính sách ở đúng h = √T. Kết quả âm dựa trên hiện tượng học theo lô quen thuộc khi điểm số tài nguyên triệt tiêu. Đóng góp có thể bảo vệ là chứng minh hiện tượng vẫn xảy ra với sổ dự phòng, rồi sửa nó trên đồng hồ sự kiện. Nên nhờ chuyên gia kiểm tra riêng bước từ trọng số ở lần nhận nhãn sang trọng số sau đó, việc giữ nhãn vừa về thêm một bước khi tính năng lượng và hệ số của phần dư entropy.

**Phản biện tính mới.** Định lý 22 chưa cải thiện bậc minimax tổng thể của Định lý 10. GD26 cũng đã có cách điều khiển entropy theo lượt đạt cùng bậc trong miền nhỏ. Không nên tuyên bố lần đầu đạt bậc này hoặc đã đưa toàn bộ kết quả về Algorithm 3 nguyên bản. Cần bảo vệ vai trò của một chính sách chung cho nhiều lịch ẩn, điều kiện ngân sách cứng, ba miền minimax và thuật toán hữu tỉ. Phân tích GD27 là kết quả bổ trợ giúp xác định ranh giới của phép quy giản. Đối chiếu có trọng tâm với ba framework dưới đây chưa chứng minh tính ưu tiên trên toàn bộ tài liệu.

**Phản biện thực nghiệm.** Bộ giải binary64 và sổ chi phí phân số giúp kiểm tra hành vi. Chưa có định lý sai số bit cho bản mới. Có đủ bằng chứng để báo cáo khả năng tái lập và trường hợp bất lợi. Chưa đủ bằng chứng để khuyến nghị thay thuật toán thực tế.

**Điều kiện trước khi nộp.** Bản thảo giữ 35 trang, 22 tài liệu trích dẫn. Đề nghị một người chuyên về online learning đọc độc lập các Mục 3, 5, 8 và 13, ưu tiên Bổ đề 7 và 11, Định lý 10 và 22. Đây là khuyến nghị chất lượng, không phải quy định bắt buộc của JMLR. Cần xác minh tác giả, trách nhiệm với chứng minh và mã, đồng thuận, tài trợ, xung đột, mức độ sử dụng AI, phần trùng với bản công khai và các đề cử trong thư. Chưa gửi bài hay liên hệ người phản biện.

## Nguồn

- [Braverman và cộng sự](https://arxiv.org/abs/2610.11074v1), Algorithm 3 và Bổ đề 4.1, 4.3.
- [Gatmiry và Schneider](https://proceedings.mlr.press/v247/gatmiry24b.html), đồ thị phản hồi biết trước và cận theo cấu trúc.
- [Phép quy giản delayed OCO](https://arxiv.org/abs/2602.02634v2), cách tách chi phí dịch chuyển do trễ.
- [Hướng dẫn JMLR](https://www.jmlr.org/author-info.html) và [kho GD27](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/27).
