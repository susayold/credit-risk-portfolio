# Phản biện nội bộ GD11 và quyết định về Q1

29/12/2026. [Bản thảo](manuscript.pdf) và [mã LaTeX](manuscript.tex). Đối chiếu có mục tiêu, chưa có người phản biện độc lập. Các kết luận về tính mới chỉ áp dụng trong phạm vi [10 tài liệu đã lưu](references.csv).

## 1. Kiểm tra lại từng mắt xích GD10

| Mắt xích | Phép thử hoặc lập luận | Kết luận |
|---|---|---|
| Thời điểm quyết định | Nhãn i được dùng từ đầu i+d_i. Vị trí cuối tham gia phương trình còn treo là i+d_i−1. Thử cả nhãn về ngay kỳ sau và không về trong kỳ. | Dùng đúng chỉ số. Đổi dấu bất đẳng thức ở điểm biên sẽ cộng hai lần hoặc bỏ sót. |
| Nghiệm phương trình | Với hai nhãn treo có độ rộng 1, neo và hướng cũ 0, v=2v/√(1+2v²) có ba nghiệm 0 và ±√(3/2). | Bác bỏ tính duy nhất. GD10 chỉ cần liên tục và kẹp nghiệm theo dấu. Không được viện dẫn tính đơn điệu hoặc dùng thuật toán Newton không kiểm tra. |
| Sai số số học | Mẫu số ≥1. Hệ số chuẩn hóa có hằng Lipschitz ≤2 cho từng nhãn. Tính lại số dư phương trình từ đầu từng tiền tố, kể cả hạng gia số mới. | Dùng sai số thực đo. Không suy ra 54 bước luôn đủ cho mọi T hay mọi độ rộng. |
| Bất đẳng thức theo đường đi | Phân tách thay đổi thang, dư Taylor và đổi đạo hàm. Mỗi hạng bị chặn bởi tăng thang. | Hệ số 3 đủ. Có tiền lệ về kỹ thuật Davis. |
| Điểm cuối giả trong chứng minh | Chỉ đặt hướng cuối bằng tổng sai số thật sau khi đã chọn mọi hướng dùng để dự đoán. Hệ số nhân gia số cuối không phụ thuộc hướng cuối. | Không rò rỉ tương lai. Nếu dùng điểm cuối giả để tính hệ số dự đoán sẽ sai. |
| Chuẩn hóa năng lượng | Mỗi tọa độ dùng phân phối riêng trên các gia số bình phương. Lấy cực đại Γ trước khi cộng, bỏ tọa độ năng lượng 0. | Được hệ số chuẩn Euclid của độ rộng, thường tăng theo √K. Không thể thay ngay bằng √log K. |
| Sổ và Jensen | Phải dùng chung một nhãn giả cho mọi lợi ích và hại trong một lượt. Hai chuyên gia chi (1,1) và (0,2) cho thấy trộn thay đổi có thể chi 3 khi chỉ được cấp 2. | Hệ GD10 cần bổ đề sổ GD9. Chứng minh mới của GD11 đi đường khác và dự phòng đầy đủ. |
| Tối ưu từng lịch | Biết lịch riêng rồi tối ưu từng chiến lược có thể lập trình cứng lịch. | GD11 chọn một bảng quyết định cho mọi lịch ở chân trời cố định. |
| Hệ số 7/6 | Đối chiếu nghiệm T=4 không dùng đối xứng của GD10, trình kiểm tra đối xứng của GD11 và trình kiểm tra khai triển đủ hai dấu. | Đúng cho trò chơi con. T=6 cho 46/39 lớn hơn, nên 7/6 không phải hệ số phổ quát tối ưu. |

Không tìm thấy phản ví dụ làm sai bổ đề vector GD10 trong phạm vi trên. [audit.py](audit.py) dùng lại bộ chọn hướng của GD10 và tính lại độc lập hệ số, tích vô hướng cùng bất đẳng thức. Tổng 4.282 đường đi nhị phân, 20.898 tiền tố khi tính cả lặp, sai số kẹp nghiệm lớn nhất khoảng 4,71 × 10⁻¹⁶. Đây là kiểm thử vô hướng hữu hạn.

## 2. Những chỗ có thể khiến reviewer bác GD11

1. **Tương quan giữa lịch và nhãn.** Không được trực tiếp thay kỳ vọng của tích bằng tích kỳ vọng. Bổ đề 2 tách các thời điểm bằng mức của độ phức tạp tiền tố đã quan sát, tính entropy còn lại ở lúc vào mức. Tập mức phải được biết trước gia số thông tin tương ứng. Lịch sử cần giữ cả thời điểm nhãn về. Trong lúc thử nghiệm, một bản nhóm các đường đi chỉ bằng nhãn hiện thấy làm sai tính martingale. Bản lưu đã sửa và có assertion kiểm tra điều kiện này ở mọi nút.
2. **Lựa chọn có thể dự đoán.** Nếu đợi nhận nhãn mới rồi mới quyết định tham gia, chỉ báo tham gia có thể phụ thuộc vào gia số hậu nghiệm cùng lượt. Chứng minh dùng tiền cuối lượt trước, sau đó mới dùng trọng số mới để trộn. Phí dự phòng chéo giữa các đoạn chơi được tính vào số kỳ nghỉ trước đó.
3. **Chuyển Bayes sang minimax.** Công thức hậu nghiệm cần phân phối đầu vào. Chứng minh hữu hạn hóa làm tròn bước xuống và nhãn lên, rồi co hành động để bảo vệ mọi tiền tố. Nó chỉ cho sự tồn tại của một chính sách dùng chung theo T, có thể cần bảng cực lớn. Không tuyên bố thuật toán hiệu quả đạt bậc sắc theo K. Đầu vào và chuyên gia phải ngoại sinh đối với hành động người học.
4. **Cận dưới ngân sách.** Bước đi ngẫu nhiên của giá có tiền lệ. Cần kiểm tra sự hợp lệ của việc đặt lại sổ từng cửa sổ, công khai giá qua giới hạn hành động, quyết toán khi còn khoản treo từ cửa sổ cũ và tích lũy sai số cắt bước. Cận dưới được viết cho m≥10. Nếu thu hẹp miền nhãn, chính sách hoặc m, phải chứng minh lại.
5. **Hệ số hữu hạn.** Hai trình kiểm tra dùng chung tệp chứng chỉ. Trường hợp 6 lượt có bảng nhân chứng gồm 11 hàng và kiểm tra tay (100−8)/78. Chưa xác định giới hạn chính xác. Kết quả hội tụ không giả thiết dãy đơn điệu.
6. **Khả năng triển khai.** Trong thí nghiệm hậu nghiệm 48 lượt, một số cấu hình nghỉ suốt 48 lượt. Kiểm thử tổng hợp chỉ kiểm tra tính nhất quán. Không được dùng các đường đi này như kết quả dự báo tín dụng hoặc coi người học biết phân phối là sản phẩm triển khai được.

## 3. Đối chiếu tính mới

- [Gatmiry và Schneider, 2024](https://proceedings.mlr.press/v247/gatmiry24b.html), mục 3–4 và phụ lục A. Đồ thị công bố trước, cận trên theo giá phủ nhân căn log K, chiều dưới sắc cho hai hành động trên đồ thị bắc cầu. Mệnh đề GD11 cho lớp khoảng, đặt trần trước khi cộng, dùng chung chính sách khi lịch ẩn. Dãy ví dụ T=n⁴, k=n² và n³ nhãn đầu bị giữ cho khoảng cách bậc n so với chặn toàn cục. Đây là so sánh với biểu thức cận. Không phải cận dưới cho thuật toán của họ.
- [Braverman và cộng sự, 2025](https://arxiv.org/abs/2503.14796) và [2026](https://arxiv.org/abs/2610.11074). Bước đi ngẫu nhiên và chi phí điều tiết theo quy mô lớp đã có. Phần cần bảo vệ là ghép với tổn hại dương từ cùng một nhãn vô hướng, tiền tố cứng, khoản treo và miền bão hòa khi K lớn.
- [Lattimore và Szepesvári](https://proceedings.mlr.press/v99/lattimore19a.html) và [Russo và Van Roy](https://arxiv.org/abs/1403.5556). Minimax qua Bayes và chặn thông tin bằng entropy là kỹ thuật nền. Ứng viên mới nằm ở cách định vị biến thiên hậu nghiệm trên từng khoảng ngẫu nhiên và ghép với sổ để có cận đồng thời.
- [Li và Li](https://arxiv.org/abs/2612.33697) phân tích đảo đồ thị cố định. Cần tiếp tục rà soát đặc trưng giá thông tin trên họ lịch. [Beiglböck và Siorpaes](https://arxiv.org/abs/1305.6188) là nguồn tiền lệ cho bất đẳng thức theo đường đi. Ba công trình còn lại về bỏ nhãn và giới hạn lưu có mô hình khác được đối chiếu tại GD10.

## 4. Khuyến nghị biên tập

**Đủ cơ sở nhắm Q1 lý thuyết, chưa nên nộp ngay.** Nên lấy định lý đồng thời theo lịch và K làm kết quả chính, chứng chỉ cùng giới hạn hệ số làm kết quả thứ hai. Chưa có xác nhận quyền ưu tiên. Trước khi nộp cần một người đọc độc lập kiểm tra nhất là bổ đề thông tin, sổ dự phòng và cận dưới theo h, đối chiếu trực tiếp hơn với các phép quy giản theo đồ thị, và đóng gói phụ lục chứng chỉ theo quy định nơi gửi. Một thuật toán hiệu quả tính toán cho cận mới sẽ làm bài mạnh hơn, nhưng không phải điều kiện lôgic để công bố một định lý tồn tại.

Nếu định vị là bài tài chính ứng dụng, bằng chứng còn yếu. So sánh chính GD10 có chênh lệch MAE +0,001704 bp, khoảng bootstrap bao gồm 0. GD11 chỉ tính lại từ bảng lưu, không thu thêm tập kiểm định. Bản thảo để ẩn danh vì chưa có thông tin tác giả, cơ quan và nơi gửi. Chưa gửi ra ngoài.
