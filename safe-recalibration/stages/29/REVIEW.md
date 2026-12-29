# GD29 · Đánh giá trước khi nộp JMLR

**Khuyến nghị ngày 30/12/2026 — tiếp tục nhắm JMLR, chưa gửi bản hiện tại.** Đây là đánh giá nội bộ có hỗ trợ AI. Chưa có phản biện độc lập của nhà nghiên cứu bên ngoài. Chưa gửi cho tạp chí.

## Bài này đóng góp gì?

Khi nhãn chưa về, người dự báo phải dành đủ ngân sách cho toàn bộ điều chỉnh. Mỗi chuyên gia chỉ tích lũy được h đơn vị. Người học phải giữ ngân sách hợp lệ sau từng lượt và không biết lúc nào các nhãn sẽ về. Với mức điều chỉnh tối đa bằng 2+ε lần thu nhập mỗi lượt, k là phần nguyên của log₂ K, kết quả trung tâm là

$$
\Theta\!\left(\Gamma_k(d)+\min\{\epsilon^2 T,\ \epsilon h\sqrt{k},\ \epsilon^{3/2}\sqrt{hT}\}\right).
$$

Điểm đáng chú ý là cùng một chính sách đạt cận cho từng lịch trễ, kể cả khi chưa biết chân trời T. Hai mốc chuyển miền của phần ngân sách là εT/k và εT. Khi k=1, miền giữa rỗng. Cận dưới cho phép người học biết lịch và T, còn chuyên gia vẫn phải dành đủ tiền cho các khoản chờ. Định lý 10 xây dựng chính sách với số phép toán đa thức. Định lý 13 mới xử lý chi phí bit cho dữ liệu hữu tỉ.

## Kết quả thử phá

| Phần | Phép kiểm tra | Kết luận và giới hạn |
|---|---|---|
| Định lý 2 | 36 phân phối hữu hạn, 2.304 đường đi dài 6, 13.824 lần kiểm tra tâm có điều kiện và 13.824 bất đẳng thức sổ dự phòng | Trong 127 cặp phân phối và thời điểm, gia số thô chưa đo được theo thông tin ở lượt sau. Dạng đã chiếu thỏa cả 36 đẳng thức phương sai dừng. Cần phép chiếu trong đường chứng minh này. |
| Định lý 10 | 27.540 trường hợp điều chỉnh đề xuất, 3.528 trường hợp với phần dư tiếp tuyến | Chưa tìm thấy sai dấu. Bổ sung chi tiết về trọng số lúc cấp và lúc hoàn, sàn B=12, chứng chỉ chia pha. Lập luận vẫn phụ thuộc Bổ đề 7 và 9. |
| Định lý 23 GD28 | 693 nghiệm đối chiếu bằng điều kiện tối ưu KKT, trong đó 679 lần phải cải thiện. Thêm 378 quyết định trên 27 đường đi với đầu vào hữu tỉ cực trị | Không có vi phạm đã kiểm tra. Ba cách triển khai có dùng chung mã. Số lần thay đổi độ rộng trên mỗi nhãn không phải thời gian chạy mỗi lượt. |

**Phản ví dụ cho biến thể lưới thô.** Với hai tọa độ, hệ số phạt bằng một, điểm đầu (1/2,1/2) và điểm số (0,1/16), nghiệm liên tục là (23/48,25/48). Mẫu số lưới bằng hai đưa nghiệm về đúng điểm cũ dù độ lệch tối ưu 1/32 vượt ngưỡng 1/64. Mẫu số này nằm ngoài giả thiết của Định lý 23. Kết quả không chứng minh lưới đang dùng là nhỏ nhất có thể.

Mã chạy lại toàn bộ GD28 đã hoàn thành. Các số trên là phép thử mới ở GD29. Chúng không thay thế chứng minh tổng quát. Các thử nghiệm là dữ liệu tổng hợp. GD29 không suy luận hiệu quả trên Freddie Mac hay mức an toàn khi triển khai tín dụng.

## Tính mới và điểm có thể bị phản biện

Các kết quả về đồ thị thời gian của Gatmiry–Schneider và Li–Li đặt nền tảng cho phần thông tin. Công trình của Braverman và cộng sự đã có hàm thế năng tài nguyên. Phép quy giản delayed OCO của Ryabchenko và cộng sự đã xử lý chi phí thay đổi trọng số. Trong phạm vi tra cứu, chưa xác định được một kết quả suy ra đồng thời cận ba miền, dự phòng cứng ở mọi tiền tố và chính sách chung cho lịch trễ ẩn. Chưa thể khẳng định ưu tiên tuyệt đối.

Một kiểm tra hữu ích là đặt T=n⁸, ε=1/n, k=n², h=n⁶ và nhãn về ở lượt kế tiếp. Phần thông tin là n⁵. Hai nhánh đầu đều là n⁶, còn nhánh giữa theo dung lượng là n^(11/2). Phần cải thiện vẫn thấy được sau khi cộng chi phí thông tin. Phản ví dụ theo lô trong bản chính chỉ áp dụng cho phép mã hóa và cập nhật đã nêu ở Mệnh đề 14. Nó không loại trừ mọi cách quy giản về Braverman.

## Quyết định biên tập và hồ sơ

- Bản chính 30 trang, 18 tài liệu tham khảo. GD28 dài 35 trang. Bản mở rộng 36 trang giữ đủ 23 kết quả cùng 22 tài liệu tham khảo. Định lý 23 cũ là Định lý 17 trong bản chính. Các số 2, 10 và 13 giữ nguyên.
- Tệp AUDIT.md và line_map.csv ghi 305 dòng nguồn không trống theo nhóm suy luận. Có thể kiểm tra từng dòng bằng hàm băm của mã GD28. Các bước về chia pha, dừng và sai số làm tròn được viết rõ hơn.
- Tệp NOVELTY.md ghi các phép đối chiếu và giới hạn. Bộ hồ sơ riêng có bản chính, thư tiếng Anh, mẫu tác giả, thông tin nộp và danh sách kiểm tra. Danh sách biên tập viên và phản biện chỉ là đề xuất, chưa được kiểm tra xung đột theo từng tác giả.

**Trước khi gửi**, cần xác nhận tên và đóng góp từng tác giả, người liên hệ và địa chỉ, sự đồng thuận, các bản công bố trùng lặp, tài trợ, lợi ích liên quan và khai báo việc dùng AI đúng thực tế. Tôi khuyến nghị mời người làm lý thuyết học trực tuyến độc lập kiểm tra Bổ đề 7, 9, bước chiếu và dừng ở Định lý 2, bước ghép hoàn tiền ở Định lý 10 và chuyển sang số hữu tỉ ở Định lý 13. Đây là khuyến nghị chuyên môn của đợt rà soát. Không có cơ sở gán xác suất được nhận.

[Hướng dẫn JMLR](https://www.jmlr.org/author-info.html) · [Kho GD29](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/29)
