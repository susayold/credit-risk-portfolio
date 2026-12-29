# GD20 | Thẩm định trước khi nộp JMLR

29/12/2026 · Bản thảo 34 trang · Mục 11, trang 27–29

**Kết luận.** Nên giữ JMLR làm mục tiêu và chuyển bản này cho một người đọc chuyên về online learning. Chưa nên nộp tệp hiện tại. Bản thảo còn dùng tên Research preprint, chưa có địa chỉ và email tác giả. Các xác nhận về đồng tác giả, quyền công bố, tài trợ và xung đột lợi ích chưa được cung cấp. Phản biện dưới đây là kiểm tra nội bộ có AI hỗ trợ.

## 1. Định lý 15

Ký hiệu C là giá trị của trò chơi sửa đề xuất. Người chơi phải giữ mọi tiền tố khả thi. Chuẩn so sánh là chính dãy đề xuất, kể cả khi dãy này tiêu quá ngân sách. Với lịch d cố định, m từ 2 tới 3 và c = (√m − √2)², cận đề xuất là cT ≤ C ≤ cT + O(Γ₁). Chỉ khi Γ₁ nhỏ hơn tuyến tính mới suy ra hệ số trên mỗi lượt tiến về c. Khi m = 2, c bằng 0 nhưng giá trị hữu hạn vẫn có thể dương.

### Các bước đã thử bác bỏ

| Dòng GD19 | Kiểm tra | Kết luận |
|---|---|---|
| 821–835 | Lịch cố định có cho người sửa lợi thế bất hợp lệ không? | Cho phép biết lịch khi lấy infimum. Chính sách cận trên vẫn chạy được khi không biết lịch. Viết lại lượng từ. |
| 836–838 | Có thể dùng ngẫu nhiên hóa để né cận dưới không? | Với nhãn độc lập bằng 0 với xác suất q = 1/√(2m), mọi hành động trước nhãn có phí kỳ vọng q lần hành động. Hệ số 1−2q không âm. Lấy trung bình sau khi cố định bộ sửa. |
| 839–845 | Tối ưu sai tại biên λ hoặc bỏ sót điểm gãy của sai số tuyệt đối? | Đặt t = 2+λ. Biểu thức là m+2−t−2m/t, đạt cực đại tại √(2m). Đã kiểm tra 10.959 tổ hợp hữu tỉ ở các điểm gãy và hai đuôi trên lưới đề xuất và giá. |
| 846–848 | Chi phí bỏ lượt hoặc trường hợp không nhận nhãn? | Bổ đề 9 trả được phần m nhân số lượt bỏ, trừ phần theo Γ₁. Nếu mọi nhãn đều bị giữ, tổng dự phòng giới hạn hành động ở T. Kết quả đúng là (m−1)T. |

### Phần mới trong GD20

Với từng lịch cố định, giá trị minimax trên mọi đề xuất và nhãn thực bằng giá trị khi đề xuất luôn bằng m và nhãn chỉ nhận 0 hoặc m. Điểm khó là giữ tính nhân quả và đúng ngân sách khi chuyển từ trò chơi hai nhãn về dữ liệu thật.

1. Ở lượt i, lấy trung bình hành động của chính sách hai nhãn trên các bit ảo đã có xác suất. Gọi kết quả là b̄ᵢ. Thực hiện aᵢ = vᵢ b̄ᵢ/m.
2. Chỉ gán xác suất nhãn xấu qᵢ = ℓᵢ(aᵢ)/b̄ᵢ sau khi nhãn về. Nếu b̄ᵢ = 0 thì đặt qᵢ = 0. Luôn có qᵢ ≤ vᵢ/m.
3. Trên một đường dữ liệu đã cố định, lấy phân phối tích của các bit ảo. Hành động hai nhãn ở lượt i độc lập với chính bit i do độ trễ ít nhất một lượt. Phí kỳ vọng sau khi nhãn về bằng phí thật. Khoản dự phòng kỳ vọng trước khi nhãn về chặn được hành động thật.
4. Nếu phí bằng 0, tính Lipschitz cho cận mất lợi ích. Nếu phí dương, hàm lợi ích có độ dốc −1 từ hành động đã sửa tới đề xuất. Cả hai trường hợp đều được chặn bởi (1−2qᵢ)(m−b̄ᵢ).

Điều này nâng các LP hai nhãn từ bằng chứng cho trò chơi con thành cách tính đúng giá trị trò chơi sửa đề xuất với lịch biết trước. Số lịch sử có thể tăng theo hàm mũ. Thuật toán chuyên gia đa thức của Định lý 13 giải một mục tiêu khác.

| Kiểm định | Số lượng | Kết quả |
|---|---:|---|
| LP hai nhãn, tất cả lịch rút gọn tới 5 lượt, 3 giá trị m | 459 | Chứng nhận gốc và đối ngẫu bằng phân số |
| LP có ba mức đề xuất và ba mức nhãn tới 3 lượt | 27 | Mọi giá trị trùng chính xác với LP hai nhãn |
| Đường đi trên lưới | 13.635 | Qua kiểm tra dự phòng và bất đẳng thức lợi ích |
| Đường bổ sung với phân số khác lưới và nhãn ngoài miền | 2.754 | Qua kiểm tra |

Ví dụ với m = 3 và hai lượt, giá trị là 3 khi nhãn đầu về trước lượt hai và 4 khi cả hai nhãn bị giữ. Một phản ví dụ cho cách mở rộng quá đơn giản là v = 0, b = 1, m = 3, z = 0. Nếu cứ chơi b và coi đây là bit xấu, mất lợi ích thật là 1, còn hiệu hai nhãn là −2. Phải co theo đề xuất.

## 2. Mệnh đề 16

| Dòng GD19 | Thử bác bỏ | Kết luận |
|---|---|---|
| 853–859 | Nhầm thứ tự lượng từ | Cố định một nguồn cho bộ tham số. Mỗi bộ sửa có thể có một đường khó khác nhau. |
| 860–861 | Chuyên gia không có đủ dự phòng khi vừa chịu lỗ tối đa | Hai lượt nghỉ khôi phục ít nhất hai đơn vị, cộng thu nhập hiện tại đủ cho m ≤ 3 nếu h ≥ 2. Với m = 3 và h = 1,5 điều này thất bại ngay ở lần chơi đầu. |
| 862–863 | Quy tắc luân phiên có cần thuộc lớp chuyên gia khả thi? | Quy tắc chỉ dùng bên trong Hedge. Trộn hành động rỗng giữ chi phí mã hóa dưới mức nền. Bỏ phần trộn này có thể làm chi phí vượt 1/2. |
| 864–865 | Phần bù khi đổi thang thưởng có sai dấu? | Phần bù đúng là 3ρ cho mỗi lượt. Sau khi trừ điểm của quy tắc chuyển đổi còn dư +3T(1−ρ), bỏ đi vẫn bảo toàn chiều cận. |
| 866–869 | Trường hợp nào cận thực sự dương? | Ở T nhỏ cận có thể âm. Ví dụ mới với T = 10.000, m = 3, h = 1.000 cho c₃ > 0,1 và B < 91,5 nên mất lợi ích kỳ vọng trong trường hợp xấu nhất lớn hơn 445. |

Đã duyệt 19.683 đường nhãn trên chín cây bảy lượt, với 29.511 cạnh. Sổ tiền và giới hạn chi phí dùng phân số. Trọng số mũ dùng 60 chữ số thập phân. Cận 445 là kết quả đại số, không phải số đo thực nghiệm. Cả ba trường hợp thất bại khi bỏ giả thiết đều được giữ trong mã.

Mệnh đề này chỉ ra giới hạn của cách cộng riêng regret mã hóa và chi phí sửa. Một nguồn vẫn có thể vượt chuyên gia tốt nhất đủ xa để bù chi phí sửa. Chưa có chứng minh rằng thuật toán cụ thể của Braverman tạo ra quỹ đạo xấu này. Cũng chưa bác bỏ mọi phép quy giản sử dụng phân tích chung.

## 3. Độ tin cậy của chứng minh chính

Hồ sơ review_ranges.tsv ghi 92 đoạn liên tiếp của 1.053 dòng LaTeX GD19. Ghi chú nhóm các dòng trong cùng phép biến đổi. Tệp verify_source.py chỉ kiểm tra độ phủ, khóa trích dẫn, số hiệu và định dạng. Không có kiểm chứng hình thức bằng Lean hay người phản biện độc lập.

Các thay đổi gồm tách ký hiệu hằng số Định lý 1 và Định lý 15, làm rõ m ≥ 2 trong hai phép dựng pacing có hành động 2, bổ sung quy ước điểm neo của Bổ đề 7, nêu rõ trạng thái có dự phòng trong Bổ đề 5, làm rõ biên m = 2 trong Bổ đề 9 và sửa phạm vi của phát biểu về phí thật. Ví dụ thất bại khi chỉ nhân đôi thời gian đã chuyển vào Mục 3. Chứng minh restart phụ của GD19 vẫn được lưu trong phiên bản cũ. Phụ lục A mới giữ chứng minh kiểm tra chéo cận minimax.

Ba điểm người đọc bên ngoài cần tự dựng lại là sự đổi thứ tự giữa cập nhật trọng số và hoàn phí trong Mục 8, sự phụ thuộc của mẫu số trong Mục 9 và phép lấy phân phối tích của bit ảo trong Mục 11. Đây là khuyến nghị thẩm định khoa học.

## 4. Trích dẫn và tính mới

Đã đối chiếu 12 công trình của GD19 với PDF lưu trữ và bổ sung bốn công trình liên quan. Có 16 khóa trích dẫn được dùng, 91 tham chiếu nội bộ và không có tham chiếu LaTeX chưa giải quyết. Russo và Van Roy (2018) đăng ở Operations Research 66(1), 230–252. GD19 ghi sai tên tạp chí. Mục references.csv chỉ rõ phiên bản, vị trí đã kiểm tra, vai trò và mã SHA-256. Số trang của PDF tác giả có thể khác bản nhà xuất bản.

| Nhóm công trình | Phần đã có và giới hạn tuyên bố |
|---|---|
| Gatmiry–Schneider, Li–Li | Đã có cận phủ thứ tự cho đồ thị biết trước. Không nhận cách tính đối ngẫu hay cận từ việc chọn trước tập bỏ là đóng góp mới. Trọng tâm là lịch chưa biết, thông tin còn hiệu lực sau khi về và sổ dự phòng. |
| Braverman và cộng sự, hai bản 2025–2026 | Đã có benchmark pacing, cấu trúc bước đi ngẫu nhiên và nhiều tài nguyên. Không nhận ý tưởng đó là mới. Phần riêng là lợi ích và phí phát sinh từ cùng nhãn, giới hạn ba miền và cách sửa đề xuất. |
| Wu, Bernasconi de Luca, Hu và cộng sự | Đã nghiên cứu an toàn so với chuẩn. Với phí phần dương, một lượt thắng không tạo thêm thu nhập bù lỗ ở lượt khác. Phản hồi chậm và từng nghĩa vụ dự phòng phải được mô hình hóa riêng. |
| Liakopoulos, Zimmert–Seldin, Ryabchenko và cộng sự | Phân biệt khả thi tiệm cận với mọi tiền tố, phân biệt cận sau khi bỏ nhãn với framework tổng quát có thể phân tích chặt hơn. |

Đã tìm theo các cụm temporal feedback graphs, persistent delayed experts, budget pacing, subpacing, conservative prediction, positive-part harm, online repair và hard prefix constraints. Chưa tìm thấy công trình tái tạo đồng thời toàn bộ kết quả. Đây là tìm kiếm có mục tiêu, chưa chứng minh ưu tiên tuyệt đối. Phép quy về hai nhãn là bổ sung mới so với GD19. Các kỹ thuật dùng tính lồi, LP, Hedge và ghép ngẫu nhiên là công cụ đã biết.

## 5. Quyết định biên tập

Đủ để gửi cho người đọc chuyên môn trước khi nộp. Chưa đủ để gửi nguyên bộ hiện tại đến JMLR. Trang đầu và thư phải do tác giả xác nhận. Kiểm tra lại tên, địa chỉ, email, vai trò, tài trợ, nội dung công bố trùng, đồng thuận, xung đột với từng người được đề cử và trách nhiệm đối với phần AI hỗ trợ. Hồ sơ riêng có thư dự thảo, danh sách đề cử và hướng dẫn hoàn tất. Không có thư hay dữ liệu nhận dạng cá nhân trên nhánh công khai.

Hướng dẫn chính thức ở https://www.jmlr.org/author-info.html và danh sách biên tập viên ở https://www.jmlr.org/editorial-board.html. Không có cam kết hoặc dự báo tỷ lệ nhận bài.
