# GD15 · Khi biên hành động tiến sát hai đơn vị thu nhập

**29/12/2026 · Tự phản biện có hỗ trợ AI.** Ba ý kiến dưới đây là mô phỏng từ các góc nhìn khác nhau của cùng một quá trình soạn thảo. Chưa có phản biện độc lập, quyết định biên tập hay xác nhận ưu tiên. Chưa gửi tạp chí.

## Quyết định

**Đáng phát triển để nhắm Q1. Chưa gửi bản hiện tại.** Đặt Định lý 6 ở trung tâm bài. Kết quả đủ cụ thể để một phản biện khác thử bác bỏ. Giá trị của Định lý 11 chủ yếu là kỹ thuật. Cận trên tổng quát chỉ giảm theo tỷ lệ xấp xỉ 7,87 × 10⁻²⁵. Cần tách phần giá lịch ẩn thành phụ lục hoặc bài riêng nếu không chứng minh được liên hệ trực tiếp hơn với thuật toán ngân sách.

## Thử phá ngưỡng

Mỗi lượt có thu nhập một, bước tối đa m, nhãn đang chờ được giữ chỗ toàn phần. Chuyên gia bị chặn số dư ở h, người học không có trần số dư. Lịch d có thể phụ thuộc vào nhãn. K ≥ 2, k = floor(log₂ K), Γ = Gₖ(d) theo (1). Giữ m cố định trong một lần chạy, nhưng cho phép m phụ thuộc độ dài của từng bài toán. Thuật toán biết m và K.

Với m = 2 + ε, 0 < ε ≤ 1 và h ≥ εT, bản thảo chứng minh bậc Θ(Γ + ε²T) với hằng số đồng đều. Khi ε = 0 dùng Định lý 1. Nếu có nhiều trễ, thang chuyển tiếp trở thành √(Γ/T). Chẳng hạn không có nhãn nào về trước khi kết thúc thì Γ = T. Không thể nhìn thấy một bậc lớn hơn T trong ví dụ đó.

| Thử nghiệm toán học | Hệ quả |
|---|---|
| Hai chuyên gia, phản hồi ngay, h = T, ε = T⁻¹ᐟ⁸ | Bậc T³ᐟ⁴. Bác bỏ suy diễn cứ vượt 2 là tuyến tính đồng đều và suy diễn cứ tiến về 2 thì chỉ còn √T. |
| Cùng thiết lập, ε = T⁻¹ᐟ⁴ | Hai số hạng cùng bậc √T. Chưa có hằng số chính xác tại điểm chuyển tiếp. |
| Cùng thiết lập, ε = T⁻¹ᐟ³ | Bậc √T. Không suy ra rằng regret thực nghiệm bằng đúng √T. |
| h = 0 | Cận ngân sách trong Định lý 1 bằng 0. Không thể bỏ điều kiện về h khỏi phát biểu chung. |
| h = T³ᐟ⁴, ε = T⁻¹ᐟ⁸, k = 1, phản hồi ngay | Cận dưới hiện cho T⁵ᐟ⁸ và cận trên cho T³ᐟ⁴. Đây là trường hợp cụ thể còn hở. |

**Kiểm tra hai mắt xích.** Hệ số co 2/(2+λ) sinh sai số tối đa ε²/8 mỗi lượt thông qua tính lõm của gain. Giá λ phải so được với mọi tiền tố vì lần bỏ qua cuối có thể được chọn sau khi xem chuỗi. Bổ đề 7 chặn trạng thái tích lũy và ép giá ra đúng đầu mút khi bão hòa. Hồi quy thử cả hai mặt. Cận dưới dùng cửa sổ dài hơn khả năng tích trữ, nên không được giả sử không tràn tiền. Mục 6.3 dùng thế năng bình phương. Những cửa sổ có quá nhiều nhãn chờ được bỏ đồng loạt khi xây đầu vào theo lịch cố định, trước khi tung đồng xu giá.

## Giá của việc ẩn lịch

**Phân hoạch liên tiếp.** Mệnh đề 15 nhúng dãy hệ số dự đoán được vào độ dài khối, sau đó dùng bản sao dấu độc lập để tính giá có thông tin. Chiều trên dùng thế năng Huber với số vị trí đã đi qua trong khối và bất đẳng thức Khinchin. Kết quả là 1,637993504228 < γ√(π/2) ≤ D₁ ≤ P∞ phân hoạch ≤ 2. Không có kết luận D₁ bằng giá phân hoạch.

**Lịch bất kỳ.** Nếu chỉ trả nhãn đầu trước lượt hai khi dấu đầu dương, cố định lịch sẽ làm dấu đầu mất tính công bằng. Đây là chỗ phép tách bản sao ngây thơ hỏng. Định lý 11 thay bằng cắt khoảng tại thời điểm đổi trạng thái, tách bước nhảy lớn, dùng mômen bậc bốn và khai thác độ chồng lấn trong mẫu số. Cận đề xuất là π(1−δ), δ = 625/793802366670923281691837041. Tính bằng số thực double sẽ làm tròn ngược thành π. Kết quả không xác định giá chính xác. Chưa có quy giản mọi lịch về phân hoạch. Cận dưới giải tích từ GD14 giữ nguyên.

## Ba phản biện mô phỏng

### Reviewer A · Online learning theory · Major revision

“The local alternative is the strongest result. Please separate the fixed-cap theorem from the joint limit and show why a last-skip comparator is predictable enough for the proposed argument.”

Đã tách phát biểu về tham số, đưa so sánh mọi tiền tố vào Bổ đề 7 và nêu rõ hai chính sách khi lấy min. Còn cần một người đọc độc lập dựng lại phép cộng từng phần ở hai thứ tự thời gian và kiểm tra riêng lệch một chỉ số tại nhãn về đồng loạt. Thiếu định lý khớp cho h nhỏ giới hạn phạm vi phát biểu.

### Reviewer B · Probability · Major revision

“Freezing a label-dependent release pattern is generally invalid. A strict improvement at the twenty-fifth decimal place is of limited quantitative interest. Which part actually uses tangent sequences?”

Đã thêm phản ví dụ hai lượt, phân biệt D₁ với giá trò chơi, ghi chi phí cắt là 130 lần kỳ vọng đỉnh chồng lấn và chi phí tách bước nhảy là 8 lần. Khi rà soát, ưu tiên tính dự đoán được của chỉ báo sống, phép ghép bình phương Γ trên từng đoạn, và dấu của phần dư bậc bốn. Cần kiểm tra bên ngoài cả ba bước. Hằng số tốt hơn cho riêng phân hoạch không áp dụng cho mọi lịch.

### Reviewer C · Scope and reproducibility · Weak reject as submitted

“The manuscript contains two distinct research questions. The financial panels do not establish a forecasting advantage. Show what a practitioner can verify before observing delayed labels.”

Đã công khai quy tắc kiểm tiền trước quyết định cùng dữ liệu kiểm thử tổng hợp và mã tính lại sổ tiền. Các bảng tài chính kế thừa dùng lại đoàn hệ, chưa có kiểm định mẫu mới ở GD15. Trước khi nộp nên rút ngắn phần trường hợp nhị phân, đưa ví dụ triển khai theo dòng vào thân bài và bổ sung bảng thời gian chạy, bộ nhớ, độ nhạy khi làm tròn. Không đề xuất áp dụng trực tiếp cho duyệt tín dụng.

## Đối chiếu tính mới và tạp chí

| Đối chiếu | Phần dễ bị xem là đã có | Phần cần bảo vệ |
|---|---|---|
| [Gatmiry–Schneider, COLT 2024](https://proceedings.mlr.press/v247/gatmiry24b.html) | Hình học đồ thị biết trước, bỏ điểm ngoại tuyến | Một chính sách cho mọi lịch, có hoàn dự phòng và so sánh mọi tiền tố |
| [Braverman và cộng sự](https://arxiv.org/abs/2610.11074) | Cấu trúc pacing và bước giá ngẫu nhiên | Hệ số ε², điều kiện h ≥ εT, tràn tiền và nhãn đang chờ trong mô hình gain và harm cùng do một nhãn sinh ra |
| [Harvey và cộng sự](https://doi.org/10.4171/MSL/38) và [Cox–Geiss](https://doi.org/10.1007/s10959-021-01085-6) | Hằng số anytime, khái niệm tách martingale | Phép nhúng vào lịch có tổng độ dài cố định, so sánh với giá biết trước và xử lý lịch phụ thuộc nhãn |

Chưa tìm thấy phát biểu đồng nhất trong phạm vi rà soát có mục tiêu. Đây chưa phải bằng chứng về quyền ưu tiên. Các quy giản trực tiếp bị vướng giả thiết vẫn để ngỏ quy giản gián tiếp. Danh mục kèm trang và phần đã kiểm tra có trong references.csv. Không nhận đã đọc trọn mọi PDF trong gói.

**Chọn Journal of Machine Learning Research (JMLR).** [SCImago, Software, 2025](https://www.scimagojr.com/journalsearch.php?q=20969&tip=sid) ghi Q1, hạng 31/527. Cách phân loại này không xác nhận JCR theo yêu cầu riêng của một cơ sở. [Hướng dẫn của JMLR](https://jmlr.org/author-info.html) nhấn mạnh đóng góp lý thuyết và phương pháp có độc giả rộng, yêu cầu giải thích giá trị thực tiễn. [Zierahn và cộng sự, JMLR 2025](https://jmlr.org/papers/v26/24-0496.html) cho thấy độ trễ là chủ đề phù hợp. Bài đó nghiên cứu bandit và MDP, khác mô hình chuyên gia quan sát đầy đủ sau trễ. Không suy ra xác suất nhận từ phân hạng.

**Trước khi nộp.** Phản biện toán học độc lập Định lý 6 và 11, kiểm tra lần cuối các bản tiền ấn phẩm liên quan, rút gọn thành một câu hỏi chính, chuyển sang mẫu JMLR và xác nhận tác giả, đóng góp, chính sách công bố cùng việc sử dụng AI. Nếu phải ưu tiên một hướng, hãy thử đóng khoảng trống T⁵ᐟ⁸ đến T³ᐟ⁴ ở ví dụ trên trước khi tiếp tục tối ưu chữ số của π.
