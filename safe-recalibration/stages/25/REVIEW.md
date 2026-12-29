# GD25 — Thẩm định trước khi nộp JMLR

**Kết luận ngày 29/12/2026.** Có cơ sở gửi chuyên gia học trực tuyến đọc bản tiền công bố 35 trang. Chưa nên nộp bản hiện tại lên hệ thống JMLR. Cả 19 kết quả đánh số được giữ lại. GD25 bổ sung lập luận vào Mục 11.2 và 12, không tăng số định lý. Đây là phản biện mô phỏng nội bộ có hỗ trợ AI, không phải quyết định của tạp chí.

## 1. Điều thay đổi sau khi thử bác bỏ Định lý 19

Giả sử hai chuyên gia đều đề xuất 0, 0, 1,501 rồi 1 ở các lượt sau. Nhãn 0 về ngay lượt kế tiếp. Với T = h = 8, m = 2,5, bản chưa làm tròn giữ 1,501 ở lượt ba, còn 2,499 ở lượt bốn nên phải bỏ lượt. GD24 giữ 1,5 và được chơi tiếp ở đúng ngưỡng 2,5. Dữ liệu từng bước ở results/gate.csv.

Đã tìm được 9/36 chuỗi có quyết định chơi khác nhau. Cả 864 quyết định của ba phiên bản đều giữ ngân sách. Ví dụ này bác bỏ cách chứng minh dựa vào quỹ đạo gần nhau ở mọi lượt. Định lý 19 dùng số phí trên chính quỹ đạo mới nên chưa bị bác bỏ. Trong 2.916 ca kiểm tra cục bộ, 720 ca ghi thiếu nếu dùng sai hướng làm tròn. Bản đúng vượt qua các ca đó.

Cận dưới Ω(√N) mức hành động chỉ áp dụng nếu tập giá trị ở từng lượt được xác định trước, độc lập với lời khuyên hiện tại. Nếu cho phép bảng mã phụ thuộc đầu vào, chỉ cần thêm chính giá trị lời khuyên khi các chuyên gia đồng ý là phản ví dụ cũ mất hiệu lực. Chưa có cận dưới tổng quát cho bộ nhớ toàn thuật toán.

## 2. Quan hệ với Braverman và cộng sự

Đã đọc lại bản lưu Optimally Pacing Budget Spending and Learning, arXiv 2610.11074v1, đặc biệt công thức (8), (9), (13), Bổ đề 4.1, 4.3 và Algorithm 3. Tệp PDF nằm trong gói tài liệu riêng. Các công thức và trường hợp biên ở AUDIT.md.

| Phương án | Điều đạt được | Giới hạn |
|---|---|---|
| GD24, một tài nguyên và ước lượng tổng biến động | O(T^(3/4)) khi h = √T, ε = 1 và K cố định | Chỉ xét nhãn về lượt kế |
| GD25, dùng Algorithm 3 trên sự kiện ảo và mỗi tiền tố là một tài nguyên | O(√(T log T log K)) khi h = √T và nhãn về lượt kế | Cần biết T. Xử lý được nhãn trễ không báo trước nhưng phí dịch chuyển có thể tuyến tính |
| GD25, giữ điều chuẩn entropy và sửa bộ điều khiển | O(Γₖ + εh√k), do đó đạt O(Γₖ) khi h ≤ √T | Cần cơ chế theo dõi kỷ lục, dự phòng, hiệu chỉnh trễ và Bổ đề 11. Lập luận dùng số thực |

Phương án thứ nhất của GD25 xử lý mỗi lần phát hành và mỗi lần nhận nhãn như một sự kiện. Các nhãn chưa về chỉ được bổ sung sau khi kết thúc để phân tích. Không có thông tin tương lai nào được dùng để ra quyết định. Với K cố định và phản hồi lượt kế, cận đổi từ T^(3/4) thành √(T log T). Thừa số √log T là phần dư của phép phân tích, chưa phải cận dưới bất khả thi.

Phương án sửa bộ điều khiển thu hẹp tuyên bố mới về bản thân hàm giá. Có thể giữ entropy nhị phân nếu thay đổi cách xử lý kỷ lục và chuyển động trọng số. Kết quả không suy ra trực tiếp từ định lý gốc của Braverman. Phần đáng bảo vệ nhất vẫn là một chính sách chung theo lịch thực tế cùng cận khớp trong cả ba miền và tính khả thi ở mọi tiền tố.

Đã chạy 40 cấu hình kiểm tra lõi Algorithm 3, có 8 cấu hình mà chi phí gốc vượt giới hạn trước khi sửa. Mã chỉ kiểm tra lõi, chưa ghép thành một triển khai đầy đủ của phép quy giản. Mô phỏng riêng 144 đường trọng số, 10.752 lần phát hành, 7.581 lượt hoàn và 82 lần lập kỷ lục kiểm tra các bất đẳng thức entropy. Các đường thử này không phải nghiệm của bộ giải tối ưu mới.

## 3. Lưới thích nghi và chi phí đánh đổi

Bộ làm tròn mới nhớ phần dư có dấu bằng số nguyên. Nếu mục tiêu cộng phần dư cách điểm lưới gần nhất quá một phần ba ô thì dùng điểm giữa. Mỗi pha thêm tối đa một bit ở mẫu hành động. Tổng sai số có dấu của mọi tiền tố trong pha nhỏ hơn 7/12 ô. Cận cộng vào phân tích regret tối đa 13N/S, vẫn cùng bậc căn N. Sai số có dấu nhỏ không bảo đảm regret giảm. Đã kiểm tra 14.691 chuyển trạng thái và 73.455 so sánh cục bộ.

### 84 cặp trên cùng dữ liệu GD24

Cả 84 mã băm đầu ra GD24 đều khớp. GD25 đạt regret thấp hơn 80 cặp, bằng 1 và cao hơn 3. Chênh lệch trung vị −0,04858. Thời gian thấp hơn 35 cặp, tỉ số trung vị 1,035. Không có vi phạm trong 27.648 quyết định.

| Cấu hình | Regret GD24 → GD25 | Bit | Tỉ số thời gian từng cặp, trung vị |
|---|---:|---:|---:|
| Miền giữa, T = 128 | 18,115 → 18,026 | 9 → 10 | 1,079 |
| Miền giữa, T = 256 | 33,000 → 32,798 | 9 → 10 | 1,000 |
| Miền giữa, T = 1024 | 97,011 → 96,668 | 10 → 11 | 1,318 |
| Không biết trước T, 128 lượt | 22,272 → 22,232 | 11 → 12 | 0,965 |
| Theo lô, 128 lượt | −4,406 → −4,448 | 9 → 10 | 1,050 |

Bit là trung vị theo lần chạy của độ dài thành phần lớn nhất trong tử và mẫu hành động. Thời gian tính tổng các bước cập nhật trong tiến trình riêng, luân phiên thứ tự phiên bản. Có nhiễu tải máy, bao gồm tác vụ kiểm tra khác trong một phần đợt đo. Với sáu hạt giống cho mỗi cấu hình, không nên suy rộng tỉ lệ thời gian thành đặc tính thuật toán.

### 256 chuỗi đối chiếu mới

Mỗi chuỗi 96 lượt, 4 chuyên gia, ε = 1/2, h = 36. Dùng 16 hạt giống kết hợp 4 lịch trễ và 4 dạng kết quả. Bốn chính sách có chung lưới lời khuyên và ngưỡng phí. Tất cả 98.304 quyết định giữ ngân sách. Các chuỗi chung hạt giống có phụ thuộc, không xem là 256 lần rút độc lập.

| Cách làm tròn | Regret trung bình | Trung bình cực đại sai số tích lũy có dấu | Số lần dùng điểm giữa |
|---|---:|---:|---:|
| GD24 làm tròn xuống | 7,904706 | 0,175387 | 0 |
| Gần nhất trên lưới gốc | 7,889160 | 0,013615 | 0 |
| Gần nhất trên lưới mịn gấp đôi | **7,886472** | 0,006660 | 11.645 |
| GD25 thích nghi | 7,887267 | **0,001294** | 7.881 |

GD25 thắng, hòa, thua GD24 lần lượt 176, 2, 78 chuỗi. Trong 64 chuỗi hoàn toàn thuận lợi, GD25 thắng cả 64. Trong 64 chuỗi hoàn toàn bất lợi, GD25 thua cả 64. Khi so với lưới tĩnh mịn, GD25 thắng 102, hòa 23 và thua 131. Sự chênh lệch regret trung bình chỉ 0,000795. Chưa có bằng chứng cho ưu thế regret của cơ chế thích nghi so với làm tròn gần nhất trên cùng tập đầu ra. Không chọn lại tham số sau khi xem kết quả.

## 4. Phản biện toàn bản thảo

Đây là rà soát theo cấu trúc lập luận và các điểm rủi ro. Các chứng minh cũ không được xác minh hình thức từng dòng ở GD25.

| Mục | Đánh giá của phản biện mô phỏng |
|---|---|
| 1–2. Động cơ và mô hình | Phân biệt thời điểm phát hành, thời điểm nhận nhãn, phí thực và phí tạm. Đặt trọng tâm vào học trực tuyến. Ví dụ tài chính không đủ làm bằng chứng ứng dụng. |
| 3. Định lý 2 và Bổ đề 3 | Đối chiếu thời điểm điều kiện hóa, khối lượng tiền nghiệm hữu hạn và lập luận compact. Cần người đọc thứ hai kiểm tra phép chiếu số dư khi nhãn còn ẩn. Tránh khẳng định chọn được chính sách đo được cho mọi phân phối liên tục. |
| 4–5. Mệnh đề 4 và Bổ đề 5–7 | Giữ bước neo và hai lượt trễ trong năng lượng. Chứng nhận gradient chỉ cần bất đẳng thức tại điểm tiếp theo. Không suy ra cực đại toàn cục từ tính dừng. Độ dài phần này có thể khiến người đọc mất dấu mục tiêu. |
| 6–7. Cận dưới, Định lý 8 và Bổ đề 9 | Đối thủ biết lịch cố định, không biết đồng xu riêng. Chọn cửa sổ theo lịch trong chứng minh dưới là hợp lệ. Việc cắt ở thời điểm cuối không phải thời điểm dừng cho martingale. Lập luận cần bất đẳng thức cực đại như bản hiện tại. |
| 8. Định lý 10, Bổ đề 11 và Mệnh đề 12 | Mấu chốt là tiền tố tại lần cuối có giá dương và thứ tự ghi nhận sự kiện. Nên kiểm tra riêng phép ghép pha cùng khoản dự phòng chưa hoàn khi khởi động lại. |
| 9–10. Định lý 13 và Mệnh đề 14 | Phân biệt độ phức tạp đa thức theo T với theo log T. Khoản phí có thể truy hồi qua phép cộng nhưng không được tích lũy tích chưa làm tròn. Mệnh đề 14 giả thiết chuyển an toàn cho mọi hỗn hợp, không loại được phép sửa ở GD25. |
| 11. Kết quả 15–18 và quy giản | Kết quả sửa đề xuất có đối tượng so sánh riêng. Cận cho nguồn được dựng chưa phải cận bất khả thi cho chính bộ điều khiển đã xuất bản. Mục 11.2 thu hẹp khoảng cách với công trình trước. Khuyến nghị phản biện ngoài tự dựng lại phép chuyển tài nguyên tiền tố. |
| 12. Định lý 19 | Đúng trong phạm vi kiểm tra, phụ thuộc bảng đầu ra định trước. Lưới thích nghi kiểm soát tổng sai số có dấu. Không tuyên bố cải thiện đồng đều regret hoặc tốc độ. |
| 13. Tái lập | Công bố đầy đủ ca xấu. Các kiểm tra đều dùng dữ liệu tổng hợp. Thử nghiệm điều khiển ảo và thử nghiệm thuật toán hữu tỉ là hai nhánh khác nhau. |

**Ý kiến biên tập.** Bài phù hợp hướng lý thuyết học máy. Rủi ro lớn là phạm vi rộng, nhiều chứng minh và kết quả phụ. Nếu cần rút gọn thêm, ưu tiên giữ định lý minimax, chính sách xây dựng được, mô hình bit và sơ đồ phụ thuộc. Chuyển các biến thể sửa đề xuất sang tài liệu bổ trợ sau khi xác nhận chúng không cần cho lập luận chính.

## 5. Hồ sơ

Đã giữ 35 trang, 5 từ khóa, tóm tắt 190 đơn vị tách theo khoảng trắng, đối chiếu 22 trích dẫn với tệp lưu. Tài liệu hướng dẫn tại https://www.jmlr.org/author-info.html. Bản nghiên cứu còn tên giữ chỗ. Chưa xác nhận tên, địa chỉ, email, đóng góp, hỗ trợ AI, đồng thuận, tài trợ, xung đột, tiền công bố hay đề xuất biên tập viên và phản biện đã lọc xung đột. Chưa gửi tạp chí hoặc liên hệ người khác.

Ưu tiên trước nộp là một vòng đọc độc lập về các điểm trong Mục 3, 8 và 11.2. Đây là khuyến nghị khoa học nội bộ. Không có cơ sở đưa xác suất được nhận hoặc cam kết xếp hạng tạp chí.
