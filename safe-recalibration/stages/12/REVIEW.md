# GD12 · Phản biện định lý, tính mới và quyết định gửi bài

**29/12/2026 · Đề xuất tiếp tục theo hướng lý thuyết học trực tuyến. Chưa gửi Q1 ngay.** Điểm thay đổi quyết định là có một quy tắc tính được trong mô hình số thực, đạt bậc theo số chuyên gia K của GD11 khi chưa biết lịch. Độ phức tạp tệ nhất còn cao. Cận giá lịch ẩn vẫn cách xa nhau. So sánh dự báo tài chính có cả kết quả âm.

Đây là tự phản biện có chủ đích. Ba báo cáo bên dưới đều là tình huống giả lập, không có chuyên gia bên ngoài tham gia. [Hồ sơ, bản thảo và mã](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/12) có kèm GD11 ở thư mục bên cạnh.

## 1. Thử bác bỏ GD11

| Điểm có thể sai | Kết quả kiểm tra và giới hạn |
|---|---|
| Lịch có thể tiết lộ nhãn | Thời điểm i+dᵢ là thời điểm dừng với lịch sử có chỉ số và thời điểm trả nhãn. Nếu điều kiện hóa trước trên toàn bộ lịch, bước hậu nghiệm của GD11 có thể sai. Chứng minh gốc phân tầng bằng độ phức tạp tiền tố, có thể đo được trước gia số tiếp theo. Phần trên mới đúng theo từng đường đi, bỏ hẳn bước đổi từ Bayes sang minimax. |
| Hậu nghiệm có thật sự đối chiếu với cùng một chuyên gia? | Chọn một chỉ số tốt nhất với quy tắc phá hòa cố định. Kỳ vọng có điều kiện tại thời điểm nhãn về cho tích vô hướng đúng. Mất tính chất này nếu chính hành động người học làm thay đổi dữ liệu phản hồi. Bản mới giữ đầu vào ngoại sinh. |
| Rời rạc hóa ở GD11 | Giảm bước và tăng nhãn sau khi chặn vào [0,m] chỉ làm giảm phí và dự phòng. Khi quay lại dữ liệu thực, mỗi phí tăng tối đa 2ε, co bước theo 1/(1+2ε) bảo vệ từng tiền tố. Lập luận tồn tại đứng vững, chi phí bảng quyết định vẫn quá lớn. |
| Nhân thẳng √log K vào bài hai chuyên gia | T=n⁴, n³ nhãn đầu không về, các nhãn sau trễ một lượt và k=n². Biểu thức nhân thẳng cho bậc n⁴, tổng chặn từng khoảng cho bậc n³. Phản ví dụ này chỉ bác bỏ tính sắc của phép nhân chung. |
| Tính mới của phần khi biết lịch | Mục 2 chứng minh bằng minimax và ngưỡng 1/2 rằng bỏ trước một tập lượt rồi dùng đối ngẫu bao phủ của Gatmiry–Schneider cho cận trên cùng bậc, sai khác tối đa hệ số 2 ở hàm độ phức tạp. Không nhận đóng góp riêng cho cận trên biết lịch. |
| Cận dưới thông tin | Chia khối lượng p thành k ngăn bằng nhau, cắt cả nguyên tử tại biên. Một đoạn cắt ba ngăn chứa trọn ngăn giữa. Chọn ngăn theo lịch cố định nên không rò dấu Gaussian. Nhãn đã trả ở lượt i chỉ dùng phần trước i. Có đủ 2ᵏ chuyên gia bit. |
| Cận dưới số dư | Chỉ dùng bước tới 10. Chi tiêu có thể bị cắt vì phải đặt trước toàn bộ. Kiểm tra ở lần cắt cuối bằng bất đẳng thức cực đại, không lấy kỳ vọng martingale tại một thời điểm dừng không hợp lệ. Hồi tố chọn kế hoạch sau khi cố định đường giá hợp lệ vì bộ chuyên gia đã chứa mọi lựa chọn. Không mở rộng kết luận khớp hai phía xuống m=1, khi đó mọi hành động đều luôn đủ ngân sách. |
| Pₜ có tăng theo T? | Sai vì 7/6 lớn hơn 8/7. Lặp nguyên khối cho Pₐq ≥ Pq. Lượt dư phải tính vào mẫu số khi chứng minh giới hạn. Kiểm lại hai bộ xác minh hữu tỉ cho T từ 1 đến 7. |

Không tìm thấy phản ví dụ bác bỏ phát biểu GD11 trong các giả thiết trên. Kiểm tra hữu hạn không chứng minh định lý tổng quát.

## 2. Ba báo cáo giả lập và phản hồi tác giả

### Reviewer A · Online learning theory · Major revision

> An offline deletion argument seems to recover the capped rate. Which step needs hidden feedback? The participation flag and the gradient appear to depend on the very weights being optimized.

**Đã sửa ở mục 2–4.** Nêu rõ phép quy giản khi biết lịch. Ở lượt s, nhận nhãn, dựng số dư, quyết định việc chơi ở s+1 với mức dự phòng giả định m nếu đang chơi, rồi mới giải trọng số s. Khi tính phí tương lai, chỉ lưu bước thực. Độ rộng làm trơn, hệ số entropy và hệ số cực đại chỉ dùng biến động đến s−2. Tách chỉ số chẵn lẻ trong bổ đề chuyển động để trả chi phí độ trễ nhân tạo này. Đoạn nghỉ cuối cùng được tính riêng sau lần thiếu tiền cuối cùng.

**Rủi ro còn lại.** Cần chuyên gia độc lập dựng lại bất đẳng thức phần dư Taylor, các dấu của hạng chỉnh bình phương và phép cộng các đợt chơi. Chỉ cần sai một chỉ số là tính nhân quả có thể hỏng.

### Reviewer B · Optimization and complexity · Major revision

> The maximization objective is nonconcave. A generic solver is not a complexity proof. Are the constants and the stopping rule implementable?

**Đã sửa ở mệnh đề 2 và mã.** Chứng minh chỉ cần độ hụt Frank–Wolfe không quá 1/√T. Hướng về đỉnh có tọa độ gradient lớn nhất tăng mục tiêu ít nhất 1/(4LₛT) khi chưa đạt ngưỡng. Chặn miền giá trị và độ trơn cho số phép toán đa thức khi m cố định. Bộ giải thử tối đa 64 lần tuyến tính hóa rồi dùng bước có bảo đảm. Không giả định tìm được cực đại toàn cục. Bộ nhớ O(KT). Kiểm tra độc lập 48 đường đi từ đầu cho sai lệch tối đa 1,14 × 10⁻¹³.

**Rủi ro còn lại.** Đây là mô hình số thực có log và căn bậc hai. Chưa có chứng minh độ phức tạp bit hoặc quy tắc làm tròn bảo đảm tuyệt đối. Trên 288 cấu hình, số bước dự phòng cao nhất là 63.487 cho cả một đường chạy. Kết quả này không biện hộ cho tuyên bố chạy nhanh trong sản xuất.

### Reviewer C · Minimax games and empirical relevance · Major revision for theory, reject as an accuracy paper

> A selected subgame cannot certify the full price. The two SBA endpoints reuse the same cohorts. Is the reduction in harm merely due to initial abstention?

**Đã sửa ở mục 6–8 và phụ lục.** Trò chơi 16 lịch ở T=8 cho chính xác 21848/18311 nhờ 16 nghiệm biết lịch và một nghiệm chung. Cả hai bộ kiểm tra cùng đọc chứng chỉ, một bộ mở đủ 4.096 cặp lịch–nhãn. Điều này chỉ suy ra cận dưới cho toàn bộ 40.320 lịch. Cận trên π√2 áp dụng mọi T bằng martingale dấu của tổng, phương sai dự đoán được và bất đẳng thức theo tiền tố. Hai đầu xấp xỉ 1,19316 và 4,44288. Giá trị đúng vẫn chưa biết.

**Kiểm tra sau khi xem kết quả.** Đặt đầu ra GD10 bằng 0 ở 26 kỳ đầu, giữ nguyên trạng thái nội bộ. Đây chỉ là đối chứng cho tác dụng của việc không phát hành bước ban đầu. Trên SBA3 ở β=1, chênh lệch MAE của GD12 so với đối chứng này là −0,06212 bp với khoảng khối 12 là [−0,16222, 0,02301]. Chênh lệch hại trung bình là −0,09322 bp với khoảng [−0,19009, −0,02504]. Không tách được quan hệ nhân quả của từng thành phần.

## 3. Đọc kết quả đúng phạm vi

| Mục tiêu, β=1 | MAE GD10 → GD12 | Hại trung bình GD10 → GD12 | Khoảng 95% của ΔMAE, khối 12 |
|---|---:|---:|---:|
| SBA3, điểm cơ bản | 23,10841 → 23,05091 | 0,48889 → 0,35941 | [−0,16427, 0,04018] |
| SBA đầy đủ, điểm cơ bản | 132,23833 → 132,15142 | 0,44303 → 0,28084 | [−0,16618, −0,01744] |
| CFPB, giờ | 3,43517 → 3,47694 | 0,03504 → 0,03235 | [−0,00250, 0,13058] |

Cả 12 lượt chạy có 26 lần nghỉ đầu kỳ, không có dừng vì thiếu tiền sau đó. Trên SBA3 hại cực đại từng tháng tăng từ 3,4067 lên 3,9183 bp ở β=1. Ngân sách tích lũy không bảo hiểm từng tháng. Dữ liệu là bảng tổng hợp GD10. Hai đích SBA dùng chung nhóm giải ngân và CFPB đo xử lý khiếu nại. Khoảng bootstrap tròn 10.000 lần mang tính mô tả, không hiệu chỉnh nhiều phép thử. Không có kiểm định ngoài mẫu độc lập mới.

Các thử nghiệm bổ sung gồm 288 cấu hình kèm thay đổi dữ liệu còn ẩn, 48 phép dựng lại trạng thái, 64 phân phối chung của lịch và nhãn và 6 phép ép chọn chuyên gia đang chi nhiều. Phép ép chọn thay bộ tối ưu chỉ kiểm tra quản lý ngân sách. Kết quả số không thay thế chứng minh cận.

## 4. Tính mới và quyết định Q1

Đối chiếu có mục tiêu trên thư mục 10 PDF kế thừa GD11, đặc biệt [Gatmiry và Schneider, mục 3–4](https://proceedings.mlr.press/v247/gatmiry24b.html), [Braverman và cộng sự, giả thiết 2.1 và định lý 4.6, 5.5](https://arxiv.org/abs/2610.11074) và [Ryabchenko và cộng sự, định lý 5.2](https://arxiv.org/abs/2602.02634). Bản ghi nguồn và SHA-256 nằm trong references.csv. Tra cứu bổ sung theo temporal feedback graphs, unknown delay schedules, instance-optimal regret, budget pacing. Chưa xác nhận quyền ưu tiên toàn bộ tài liệu quốc tế.

- **Đóng góp mạnh nhất nếu đứng vững** là một chính sách chung khi lịch ẩn, phụ thuộc đúng bậc vào K trên từng lịch, có ràng buộc từng tiền tố và tính được bằng điều kiện bậc nhất. Ngay cả hệ quả không ngân sách cũng đáng tách ra để người đọc kiểm tra.
- **Dễ bị hạ mức mới** là cận biết lịch, cách chia ngân sách theo bước ngẫu nhiên, entropy và Frank–Wolfe riêng lẻ. Với cách ánh xạ trực tiếp sang Braverman, phần thưởng dương khi phí bằng 0 có thể buộc tổng phần dư tuyến tính. Điều này chưa bác bỏ mọi phép biến đổi khả dĩ.
- **Đóng góp phụ** là khoảng có chứng minh cho P∞. Đặt đúng trò chơi hai bit và mẫu số minimax chính xác. Không dùng khoảng này làm bảo đảm cho bài toán tín dụng.

**Quyết định.** Đáng nhắm tạp chí Q1 về lý thuyết học trực tuyến hoặc tối ưu sau một vòng kiểm chứng bên ngoài. Chưa đủ cơ sở gửi như bài tài chính thực nghiệm. Ưu tiên tiếp theo là nhờ một người dựng chứng minh mà không đọc mã, người khác triển khai lại luật cập nhật từ mục 3, sau đó đối chiếu các phép quy giản với bài gần nhất. Nếu phần tính toán hoặc tính mới không đứng vững, hạ tuyên bố ngay cả khi số liệu tốt. Không cần biết chính xác P∞ để gửi bài về thuật toán nếu định lý chính được xác nhận.
