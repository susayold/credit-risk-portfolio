# GD10 · Phản biện quy giản và tính mới

Ngày rà soát 28/12/2026. Rà soát có mục tiêu theo các từ khóa temporal feedback graphs, unknown delays, schedule-dependent regret, subpacing, pathwise Davis. Dùng các phần được chỉ rõ trong [danh mục 7 PDF](references.csv). Hồ sơ gồm 4 tài liệu GD9 và 3 bản tải thêm. Đối chiếu kỹ thuật dưới đây không thay thế bình duyệt độc lập hoặc rà soát hệ thống.

## 1. Gatmiry–Schneider có suy ra kết quả không?

[COLT 2024](https://proceedings.mlr.press/v247/gatmiry24b.html), chương trình (3), định lý 3, 4, 14, 15. Đặt S_t={i ∣ i+d_i≤t}. Khi i thuộc S_t thì S_i⊆S_t. Mỗi chuỗi quan sát đầy đủ là một tập khoảng rời nhau. Giá phủ UB của họ bằng Γ như đã chứng minh ở [GD9, mục 2](../09/THEORY.md). Phần hình học, bậc regret cho K cố định khi biết lịch và ý tưởng nhiễu chung đã có tiền lệ rõ rệt. Tập quan sát trong mô hình của họ được biết trước.

**Thử biến phủ tĩnh thành quyết định nhân quả.** Xét T=3, hai lịch (1,1,1) và (1,2,1). Thông tin ngay trước lượt 2 giống nhau. Nếu phân bổ trọng số không âm của mỗi lượt lên các chuỗi có chỉ số cố định và không được sửa lại, lịch đầu đạt √3 chỉ khi các cột 1,2,3 trùng nhau, do đẳng thức tam giác cho tổng các hàng chuẩn Euclid. Với lịch sau, cột 2 và 3 có hỗ trợ rời nhau. Nếu cột 1 trùng cột 2 thì giá ít nhất √2+1. Nghiệm tối ưu chia cột 1 đều cho hai hàng chứa 2 hoặc 3, cho √5 theo tính lồi hoặc theo p₂=p₃=1/2. Do √2+1>√5, cách cam kết phủ tối ưu này không hoạt động đồng thời. Phản ví dụ không loại trừ phủ xấp xỉ, tạo bản sao có chia lại lịch sử hoặc một phép quy giản khác. GD10 thay phân bổ chuỗi bằng hiệu chỉnh các gia số trên nhãn còn chờ.

**Điểm cần phân biệt.** [Li & Li, 20/12/2026](https://arxiv.org/abs/2612.33697) cho thấy đảo chiều đồ thị có thể thay đổi khả năng học và đưa ra công thức mô phỏng qua tổng biến phân ở định lý 3. Đồ thị của họ cố định trước. Ví dụ phân tách tổng quát nằm ngoài lớp lịch ở đây. Kết quả phân số 7/6 so sánh một chính sách chung trên nhiều lịch với tối ưu từng lịch, không phải phép đảo cạnh của một đồ thị. LP và đối ngẫu dùng kỹ thuật minimax tiêu chuẩn. Cần kiểm tra thêm khả năng mã hóa trò chơi chung bằng mô phỏng của họ.

## 2. Braverman và cộng sự

[Optimally Pacing Budget Spending and Learning](https://arxiv.org/abs/2610.11074), bản v1. Với mức cấp 1, c là số dư, S=−c, chi phí điều chỉnh f=1+c_cũ−c_mới. Khi sổ thật hợp lệ, 0≤c≤h và f=max(ℓ,1+c_cũ−h). Đây là phép đổi chi phí theo tinh thần bổ đề 5.2. Hàm thế của GD9 dùng cấu trúc (8) với một tài nguyên, chính quy khác và thêm độ lệch dự phòng. Không nhận phần đó là đóng góp độc lập.

- Định lý 4.6 với giới hạn ngân sách cuối kỳ chưa đủ bảo vệ mọi tiền tố. Chi 2 ngay kỳ đầu rồi ngừng vẫn có thể hợp lệ cho ngân sách cuối kỳ bằng 2.
- Định lý 5.5 kiểm soát đường chi với độ lệch W. Ngân sách cứng tổng và độ lệch cộng W cho subpacing không tự cho tổng phí ≤n ở từng n. Thuật toán 5 quan sát chi phí và lợi ích ngay sau hành động. Ở GD10, phản hồi giả tức thời dùng sổ ảo có thể âm và không quyết định việc giải phóng tiền thật.
- Thử dùng f đã chỉnh trong giả thiết 2.1. Cho h=1, nhãn về lượt kế, lặp (a,z)=(1,1),(2,0). Số dư 1 rồi 0, f là 0 rồi 2. Lợi ích dương 1 trên mọi lượt lẻ có f=0 nên tổng phần dư ít nhất ⌈T/2⌉. Chia đơn vị bằng hằng không xóa tăng trưởng tuyến tính này. Hơn nữa g có thể âm. Dịch g lên đồng đều phá tính chất thưởng bằng 0 ở hành động rỗng. Không kết luận loại trừ mọi biến đổi phi tuyến.
- Kể cả khi có một mã hóa chi tiêu khác, vẫn cần giải thích cách đạt Γ khi chỉ nhận sự kiện trả nhãn. [GD8](../08/REVIEW.md) có thêm phản ví dụ về chỉnh lại sổ cũ và gộp khối.

## 3. Các tiền lệ khác

- [Beiglböck & Siorpaes](https://arxiv.org/abs/1305.6188), định lý 1.2 cho bất đẳng thức Davis theo đường đi. Mục 3 trong THEORY.md là phiên bản làm trơn đơn giản cho giá trị cuối. Ứng viên mới là dùng hệ số dự đoán được trong bất đẳng thức này để tự khử tích chéo ở mọi khoảng bằng một phương trình giải được trước khi thấy nhãn.
- [Zimmert & Seldin](https://proceedings.mlr.press/v108/zimmert20a.html) và [Ryabchenko, Attias & Roy](https://arxiv.org/abs/2602.02634), phụ lục G, đã dùng bỏ qua nhãn quá cũ. Cận C của GD9 có thể lớn hơn Γ theo hệ số tăng vô hạn trên họ khối đã nêu ở GD9. Điều này phân tách biểu thức bảo đảm, không cho cận dưới của mọi thuật toán bỏ nhãn.
- [Xiang, Yang & Shen](https://arxiv.org/abs/2608.16216) phân tích hình học trễ với số chỗ lưu hữu hạn, quan sát bandit một điểm và mất phản hồi nếu bỏ. Bộ GD10 lưu mọi nhãn chưa về và nhận đầy đủ vector. Kết quả không thay thế được nhau.

## 4. Kết luận về khả năng công bố

| Thành phần | Mức bảo vệ hợp lý |
|---|---|
| Γ, tô khoảng, pacing, quy hoạch tuyến tính | Có tiền lệ. Chỉ dùng làm nền. |
| Bổ đề vector (3), hướng ẩn xác định bằng phương trình (1) | Điểm mạnh nhất. Có thể trình bày độc lập với tín dụng. Cần rà soát thêm văn liệu về bất đẳng thức theo đường đi và các thuật toán đạt cận đồng thời. |
| Giá P₄=7/6 và họ 4b | Có chứng chỉ hữu tỉ cùng chứng minh kéo dài. Giá trị học thuật phụ thuộc việc có công trình tương đương trước đó. |
| Bảo đảm sổ cứng và đối chứng có trần | Hệ quả ghép GD9. Cần phản biện riêng bổ đề chuyển. |
| Giá trị ứng dụng | Yếu. Ở phép so sánh chính MAE tăng nhẹ và hại cũng tăng. Không có đợt co tự nhiên trên hai mẫu. |

**Khuyến nghị.** Đủ cơ sở phát triển bản thảo nhắm tạp chí Q1 thiên về lý thuyết, chưa khuyến nghị nộp ngay. Đặt bổ đề vector và giá thông tin ở trung tâm. Trước khi nộp, nhờ phản biện độc lập kiểm tra (1)–(3) cùng bằng chứng GD9, kiểm tra văn liệu về giá của lịch ẩn, và siết phụ thuộc K. Hướng ứng dụng cần thêm thời điểm nhãn thật sự có sẵn ở tổ chức cho vay, mức cải thiện có ý nghĩa thực tế và các cửa sổ cạn ngân sách. Chưa xác nhận quyền ưu tiên hoặc ước tính xác suất được nhận.
