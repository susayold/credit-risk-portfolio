# Phản biện GD7 và kiểm tra quy giản

Rà soát nội bộ theo hướng tìm lỗi. Không có phản biện độc lập của người thứ hai. Xem [bản chứng minh trước](../07/PROOF.md), [đối chiếu trước](../07/REDUCTIONS.md), [nguồn và trang](references.csv).

## 1. Những chỗ có thể làm sai cận

| Thử bác bỏ | Kiểm tra lại | Kết luận |
|---|---|---|
| Tại cực đại, bỏ sót hạng chéo λv w·c | Theo chuẩn L1 của w, trị tuyệt đối hạng chéo ≤ λh N²/2. Pinsker cộng chính quy bậc hai cho AN²/2. Với A≥2λh vẫn còn AN²/4. | Hợp lệ nếu giữ hằng số đó. |
| Dùng thông tin tương lai qua p_t | Thuật toán GD7 chỉ tối đa hóa ở t−d. p_t dùng trong chặn hậu nghiệm. Tổng dữ liệu thiếu khi d cố định là tối đa d−1 kỳ trước đó. | Hợp lệ. Không được thay d bằng d_t khi nhãn sai thứ tự. |
| Đợt co bắt đầu quá sớm hoặc kết thúc quá muộn | Nếu thiếu tiền tại r+1, số dư thật ở r < md, kể cả hoàn tối đa. Sau k≤L kỳ ≤md+L. Với đúng B, v tối ưu cuối bằng 1. Nếu cắt bởi T, tính riêng tối đa m(L−1). | Hợp lệ kể cả đợt không trọn. |
| Có thể thay min_i bằng lựa chọn chuyên gia từng lượt | Không. Phải cố định cùng một w tại cực đại cuối đợt. Dùng cùng w trong tổng chặn Q. | Chỉ đúng cho đối chứng cố định. |
| Lần cắt cuối của cận dưới là thời điểm dừng | Nói chung sai. Lập luận GD7 dùng cực đại toàn khối và Doob tại N cố định, sau đó tính kỳ vọng của bước dự đoán được. | Không dựa vào dừng tùy ý. |
| Hai đối chứng phải là hai chính sách người học không thể biết trước | Không cần. E và L đều cố định và cắt ở số dư. Đồng xu quyết định nhãn cuối, không quyết định lời khuyên giữa. So với min sau cùng mạnh hơn chọn một theo nhánh. | Cận dưới đứng vững trong lớp đã nêu. |
| Cận dưới áp cho mọi bộ chuyên gia | Hai chuyên gia trùng nhau luôn cho regret 0 nếu theo một trong hai. | Bác bỏ suy diễn rộng này. |
| H có thể đại diện cho số dư của chính người học | Không, trần chỉ đặt trên đối chứng. | Cần chứng minh khác nếu người học cũng bị trần. |

Bẫy lịch trễ. Với d_1=100, d_2=1, d_3=1, trước lượt 3 mới chỉ có nhãn 2. Dùng tiền tố t−d_t sẽ lấy cả nhãn 1 chưa đến. Do đó công thức GD8 phát lại đúng các vị trí đã biết. Chặn số dư ước lượng riêng với tiền được cấp.

## 2. Thử suy ra từ Braverman và cộng sự 2026

Đặt b=1, S_i=−c_i ở cấp chuyên gia. Phí f=1+S_i−S_{i−1}=max(l_i,1−S_{i−1}−h) là đúng phép chỉnh chi tại Bổ đề 5.2. Chia mọi phí và ngân sách cho m nếu cần. Hàm thế GD7 bằng cấu trúc công thức (8) cho một tài nguyên, đổi chính quy của biến v thành bậc hai và dịch mức báo động thêm B. Phần này có quy giản. Không tuyên bố là phát minh độc lập.

**Tổng ngân sách.** Định lý 4.6 dùng điểm dừng khi quỹ tổng sắp hết. Với T≥2, chi 2 ở lượt đầu sau đó 0 thỏa quỹ T và sai tiền tố 1. Chạy T bản riêng cho T chân trời không tạo thành một chính sách duy nhất khi các hành động trước đã phát hành.

**Ánh xạ thẳng sang định lý 5.5.** Lặp (a,z)=(1,1),(2,0) với d=h=1, trong các lịch sử khác cắt theo sổ. Số dư 1 rồi 0, phí f lần lượt 0 và 2, lợi ích 1 và −2. Tại mọi lượt lẻ, g≤αf+ε cần ε≥1. Hạng dư tuyến tính có thể triệt tiêu ý nghĩa của cận. Dịch g lên để không âm làm mất tính chất hành động rỗng, không tự chữa được hạng dư. Dịch mọi phí dương lên một đơn vị và tăng ngân sách thành hai cũng không bảo toàn an toàn nếu hành động rỗng vẫn miễn phí. Nghỉ một kỳ rồi hại 3 hợp lệ trong hệ mới, sai ở hệ gốc.

**Một quy giản gần hơn.** Có thể xem cả đợt L là một lượt lớn, vì tổng phí ảo ≥L−h. Tuy nhiên khi cam kết một phân phối cho mỗi khối dài L và dùng cận căn số khối, sau khi đổi đơn vị, hạng mất mát thường là L√(T/L)=√(TL). Không thu được khớp theo H ở miền h≈√T. GD7 chỉ gộp lúc thiếu tiền. Với GD8, chi phí giả định phụ thuộc cũ, khi một nhãn đến muộn nó có thể thay đổi nhiều f quá khứ. Chỉ đưa các vector chi vào thuật toán theo thứ tự nhận mà bỏ việc tính lại c không phải một phép quy giản đúng. Ví dụ h=1, hai bước 1 và 0. Nếu bước đầu trả 1 thì hai f là 1,0. Nếu hại thực của bước đầu là 0 thì hai f thành 0,1 vì tràn trần ở bước sau. Chặn sai khác của số dư tránh phải coi mỗi f là một phản hồi độc lập.

**Phán quyết.** Bác bỏ các phép áp dụng trực tiếp trên, không loại trừ mọi mã hóa hoặc định lý tương đương. Có thể reviewer coi đây là mở rộng kỹ thuật của Braverman. Lợi ích và hại do cùng nhãn quyết định chủ yếu có ý nghĩa ở cận dưới. Cận trên dùng tính lõm, lồi, chặn và Lipschitz nên có thể áp cho bài toán rộng hơn.

## 3. Trễ và tính mới

Quanrud và Khashabi (2015) đã có phụ thuộc căn tổng trễ. Ryabchenko, Attias và Roy (2026) nghiên cứu quy giản có độ trôi và đẳng thức đếm nhãn đang chờ. Qiu và cộng sự (2026) phân tích cả tổng trễ và mức chờ cực đại. Ryabchenko và cộng sự (2025) xét dung lượng theo dõi nhãn, khác trần tích lũy h. Zimmert và Seldin (2020) đã xét bỏ qua lượt có trễ lớn. Không nhận các kỹ thuật đó là mới. Điểm có thể bảo vệ là bảo đảm đồng thời khả thi từng tiền tố, đối chứng có sổ riêng, hại dương, nhãn về sai thứ tự và chi phí cộng theo h. Chưa có kết luận quyền ưu tiên.

## 4. Kiểm chứng tính toán

test_limits.py chạy 120 cấu hình qua đúng mã GD7 của hai biến thể và kiểm tra lại tiền tố riêng. LP dùng một biến cho mỗi lịch sử thông tin ở mỗi lượt, thêm một biến cho regret tệ nhất, ràng buộc tuyến tính cho mọi chuỗi nhãn nhị phân. Với hành động [0,1], h=0, hai đối chứng 0 và 1 và nhãn 0/1, sai số tuyến tính trên đoạn nên ngẫu nhiên hóa không cải thiện so với kỳ vọng. Đây là giá trị tối ưu tính bằng HiGHS ở sai số số học của trò chơi con. Nó không kiểm chứng tối ưu theo h. Kiểm tra số không thay thế chứng minh.
