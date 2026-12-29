# GD16 · Thẩm định kết quả minimax ngân sách nhỏ

**29/12/2026 · Tự thẩm định có hỗ trợ AI.** Bản tiếng Anh 32 trang dùng mẫu JMLR ở chế độ preprint. Chưa gửi tạp chí, chưa có phản biện độc lập và chưa xác nhận quyền ưu tiên.

## Kết quả đáng bảo vệ

Định lý 2 ở trang 5 đề xuất cận khớp đồng đều cho mọi h ≥ 0, K ≥ 2, 0 ≤ ε ≤ 1. Trong mỗi lần chạy, m = 2 + ε cố định. Các đầu vào ngoại sinh có thể tương quan lịch trễ với kết quả. Người học nhận một đơn vị mỗi lượt, giữ chỗ toàn bộ bước đang chờ và không có trần số dư. Chuyên gia có trần h. Đặt k = floor(log₂ K) và Γ = Gₖ(d) trong công thức (1). Hạng minimax là tổng của Γ và số hạng trong bảng.

| Khoảng h khi ε dương | Chi phí ngân sách bổ sung |
|---|---|
| 0 đến εT/k | εh√k |
| εT/k đến εT | ε³ᐟ²√(hT) |
| Từ εT | ε²T |

Ở k = 1 miền giữa thu về một điểm. Ví dụ h = T³ᐟ⁴, ε = T⁻¹ᐟ⁸, k = 1 và phản hồi ngay cho chi phí εh = T⁵ᐟ⁸. Cộng Γ = √T không làm đổi bậc. GD15 mới có cận trên T³ᐟ⁴. Không được suy diễn rằng từng bộ dữ liệu thực phải đạt bậc xấu nhất.

### Kiểm tra các bước dễ sai

1. Chọn chuyên gia tốt nhất sau khi xem toàn bộ chuỗi, rồi lấy phân phối có điều kiện theo thông tin thực sự quan sát được. Thay phân phối tại thời điểm trả nhãn bằng phân phối lúc ra quyết định có sai số. Bổ đề 3 chặn tổng sai số bằng một trò chơi phụ có vector dấu đã trừ kỳ vọng. Phân phối này chỉ có sẵn trong bài toán biết phân phối đầu vào.
2. Chỉ ghi kỷ lục chi vượt thu trên các lượt đã chơi. Nếu tính cả lượt bỏ qua, kiểm soát tổng chi phí dự báo không tự suy ra số lượt bị bỏ qua. Chứng minh dùng kỷ lục đã lọc, với phần tăng thêm tối đa bằng số lượt bỏ qua.
3. Sổ giữ chỗ của từng chuyên gia quan sát được cho cận h√k thông qua entropy. Sổ dùng phí thật của chuyên gia thắng có thể chưa quan sát được. Mục 3.4 lấy kỳ vọng có điều kiện trước khi lập martingale. Dùng trực tiếp số dư thật sẽ sai khi nhãn trễ.
4. Dừng tổng phương sai khi kỳ vọng tích lũy của phần thu nhập bị mất do tràn trần đạt εT/2. Sau khi vượt ngưỡng, tiền tràn đã đủ bù phần chi vượt dự báo lớn nhất có thể còn lại. Điều kiện dừng dùng thông tin trước gia số. Đoạn này chỉ phục vụ chứng minh, không phải quy tắc tạm dừng hệ thống.
5. Cận cho từng phân phối hữu hạn chuyển thành một chính sách chung bằng minimax lồi và tính compact. Lập luận cho kết quả từng chuỗi xác định. Không tuyên bố có lựa chọn đo được trên mọi không gian đầu vào ngẫu nhiên hay có bộ giải hiệu quả cho không gian vô hạn. Khởi động lại theo mức độ khó dùng chuyên gia bắt đầu ở h và người học bắt đầu ở 0.

**Rủi ro chính.** Cận trên dùng kết quả chuyên gia không ràng buộc và so sánh tiền tố ở các phần sau. Reviewer cần kiểm lại cả hai bổ đề phụ thuộc, đặc biệt mốc trả nhãn ở cuối và hạng chuyển động. Cận dưới kế thừa cách xây dựng giá ngẫu nhiên và thế năng phản xạ từ GD15. Chưa có xác nhận bên ngoài cho chuỗi chứng minh này.

## Thử phá Định lý 6 của GD15

Định lý cũ được đánh số 8 ở bản mới. Không tìm thấy phản ví dụ trong phạm vi sau.

| Phép thử | Kết quả |
|---|---|
| Toàn bộ lịch rút gọn và nhãn đầu mút T = 5, ba giá trị ε, hai cột lời khuyên cố định | 11.520 đầu vào |
| Bao gồm các lần chạy phụ và kiểm tra thay đổi hậu tố | 68.992 quyết định, 128 phép đối chiếu tiền tố |
| Kiểm tra riêng cận dưới | 116 cửa sổ, 2.432 bước thế năng đủ điều kiện |
| Phân phối hữu hạn, tính bằng phân số | 240 phân phối, 5.760 đường đi, 48.960 quyết định |
| Số dư thật thay đổi trong cùng lịch sử quan sát | 1.052 nút |
| So sánh bài toán minimax hữu hạn bằng quy hoạch tuyến tính | 48 bài toán, kiểm tra lại ngân sách và mục tiêu đối ngẫu |

Không có vi phạm trong bộ kiểm tra. Chỉ 44 nút buộc phải co do lập kỷ lục chi vượt. Đây là độ phủ còn hạn chế. Các bài toán hữu hạn dùng lời khuyên cụ thể và không đủ để ước lượng số mũ tiệm cận. Không chạy thêm dữ liệu tín dụng thực ở GD16.

## Vì sao chưa kết luận P∞ ≤ 2

Mệnh đề 20 ở trang 27 cho một điều kiện đủ theo độ chồng lấn và cách chia nhóm những khoảng có giao chung. Trên 873 lịch có T từ 1 đến 6, quy tắc không bỏ nhãn thỏa điều kiện ở cả 63 phân hoạch và thêm 400 trong 810 lịch còn lại. Điều kiện đủ thất bại không có nghĩa tỷ số lớn hơn 2.

Phản ví dụ mạnh hơn cho một hướng chứng minh xuất hiện khi chọn T = n⁶, n chẵn. Nếu ngưỡng tuổi A(T) dưới n⁴, cho mọi nhãn về sau A + 2 lượt. Nếu ngưỡng lớn hơn hoặc bằng n⁴, tạo n² khối, trong đó một nhóm nhỏ ở đầu mỗi khối trước khối cuối bị treo tới hết khối. Dùng dấu xen kẽ rồi dồn dấu dương vào khối cuối. Tỷ số của quy tắc Huber dùng số nhãn chờ và ngưỡng tuổi cố định theo T ít nhất n/4 trong trường hợp xấu nhất. Các độ trễ, dấu và dự đoán đều được nêu ở phụ lục B.4.

Điều này loại trừ họ chiến lược cụ thể trên. Giá minimax lấy infimum trên mọi chiến lược. Cận tổng quát hiện tại vẫn là γ√(π/2) ≤ P∞ ≤ π(1−δ*) với δ* xấp xỉ 7,87 × 10⁻²⁵ từ GD15. Chưa chứng minh P∞ ≤ 2 và cũng chưa bác bỏ được. Không nên dùng kết quả chưa biết này làm điều kiện bắt buộc để hoàn thiện bài về ngân sách.

## Tính mới và lựa chọn nơi gửi

* [Gatmiry và Schneider, COLT 2024](https://proceedings.mlr.press/v247/gatmiry24b.html) cho công cụ hình học lịch. Cần phân biệt giá đã biết đồ thị, giá có một chính sách chung và chi phí do dự phòng.
* [Braverman và cộng sự, 2026](https://arxiv.org/abs/2610.11074) cho cận pacing theo độ lệch tích lũy. Điểm đáng bảo vệ trong GD16 là ba miền đồng thời với ε đang giảm, h thay đổi, khoản hoàn phí khi nhãn về, và phí lẫn lợi ích cùng do một nhãn sinh ra. Trở ngại của quy giản trực tiếp không loại trừ mọi quy giản gián tiếp.
* Kỹ thuật Bayes, chiếu có điều kiện, bất đẳng thức cực đại, entropy và compact đều có trước. Đóng góp đề xuất nằm ở việc dùng chung hai sổ và ngưỡng tràn dự đoán được để thu đúng ba miền. Chưa tìm thấy phát biểu tương đương trong nhóm tài liệu đã kiểm, chưa có căn cứ tuyên bố đầu tiên trên thế giới.

**Mục tiêu đề xuất vẫn là Journal of Machine Learning Research.** [SCImago 2025](https://www.scimagojr.com/journalsearch.php?q=20969&tip=sid) xếp Q1 ngành Software. Đây không phải xác nhận JCR. [Quy định JMLR](https://www.jmlr.org/author-info.html) chú trọng ý nghĩa rộng, chứng cứ rõ ràng và định dạng. [Mẫu chính thức](https://github.com/JmlrOrg/jmlr-style-file) đã được dùng. Cần xác nhận tác giả, địa chỉ, đóng góp, tài trợ, chính sách về AI và quyền công bố trước khi nộp.

**Quyết định nội bộ.** Đáng nhắm Q1 nếu Định lý 2 vượt qua kiểm tra độc lập. Chưa nên gửi ngay. Hãy ưu tiên đọc chéo chứng minh Mục 3 với Bổ đề 9, tìm cách hiện thực hóa tốc độ đồng đều bằng thuật toán thời gian đa thức và cân nhắc tách phụ lục giá nhị phân. Chưa có bằng chứng về tỷ lệ nhận bài. Phần thực nghiệm chỉ hỗ trợ kiểm tra mã, chưa xác lập lợi thế dự báo.
