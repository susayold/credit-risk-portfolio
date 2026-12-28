# GD14 · Thẩm định định lý Anytime và quyết định gửi bài

**29/12/2026 · Đáng nhắm Q1 ở hướng lý thuyết học trực tuyến. Chưa nên gửi nguyên trạng.** Mục tiêu phù hợp là một bài về cận minimax theo từng lịch ẩn. Ngưỡng m = 2 và phép nhúng thời điểm dừng là hai kết quả cần ưu tiên kiểm chứng ngoài nhóm. Kết quả thực nghiệm không biện hộ cho tuyên bố cải thiện dự báo tín dụng.

[Hồ sơ trên GitHub](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/14) · Bản thảo tiếng Anh có định lý, chứng minh và danh mục tài liệu.

## 1. Mức độ độc lập của việc kiểm tra

Đây là kiểm tra nội bộ bằng cách dựng lại bất đẳng thức, thay chứng minh ở các mắt xích rủi ro, đối chiếu nguồn và viết các phép kiểm tra mới. Chưa có tác giả ngoài nhóm đọc và ký xác nhận. Chứng minh thứ hai ở Mệnh đề 6 phụ thuộc vào giả thiết đã có thuật toán biết trước chân trời. Nó xác nhận bậc có thể đạt được theo con đường khác, không chứng nhận triển khai GD13. Phần kiểm tra trực tiếp của triển khai nằm ở mục 3–4 bản thảo và mã kiểm thử.

Đã đối chiếu bản LaTeX với GD13 và chạy lại bộ tái lập GD13. Mã băm của bộ kết quả đã lưu vẫn khớp. Các phép thử hữu hạn có thể tìm phản ví dụ, không thể thay thế chứng minh tổng quát.

## 2. Những mắt xích đã thử bác bỏ

| Mắt xích | Cách kiểm tra khác | Kết luận |
|---|---|---|
| Trọng số khi cắt ở T | Giữ nguyên cờ chơi T+1 đã ra quyết định. Chỉ thêm đỉnh chuyên gia tốt nhất trong phần tính toán chứng minh. | Không cần truyền T hoặc đỉnh so sánh cho thuật toán. |
| Khởi động lại khi nhãn chưa về | Cấp số dư giả tối đa cho riêng sổ so sánh. Khi tua lại lịch sử, số dư thật ở đầu đoạn luôn nhỏ hơn hoặc bằng mức đó. | Không được xóa dự phòng, điểm thưởng hoặc nhãn đang treo của người học. |
| Biến thiên số dư | Dùng bất đẳng thức từng tọa độ Cₛ−Cₛ₊₁ ≤ m−1. Nếu nghỉ, số dư so sánh tăng đến trần. Nếu chơi, hoàn phí chỉ có lợi và trừ tối đa m sau khi nhận 1. | Bỏ bước chặn tổng biến thiên hai chiều. Tổng bình phương có trọng số cần kiểm soát trong Bổ đề 4 không quá 4mBₙ sau khi ghép hạng tuyến tính. |
| Phần dư làm trơn | Tách trường hợp cùng phía và đi qua điểm neo. Cùng phía có đẳng thức đại số, khác phía dùng giá trị nhỏ hơn giữa hai chặn tuyến tính và bậc hai. | Hệ số trước W trong Bổ đề 5 giảm từ 36 xuống 20. Mã kiểm tra 4.116 trường hợp hữu tỉ. Đây là hằng số trung gian. |
| Chuyển từ chân trời cố định sang Anytime | Chia giai đoạn theo mức tăng của max(Γₖ, Bₖ). Khởi tạo bằng lượt giả không chi tiêu để có đủ tín dụng và nối đuôi 0 chỉ trong chứng minh. | Khôi phục cùng bậc bằng một phép quy giản. Không nên nhận riêng việc bỏ T là đóng góp mạnh. Chính sách trực tiếp tránh tối ưu Γ ở mỗi lượt. |
| Cộng cận khi nhân đôi thời gian | Phân bố nhiều cụm trễ cùng kích thước ở các giai đoạn khác nhau. Tổng cận có thể lớn hơn cận toàn cục theo hệ số không bị chặn. | Chỉ bác bỏ cách cộng cận ngây thơ. Không bác bỏ mọi cách khởi động lại. |

Không tìm được phản ví dụ lật phát biểu GD13 trong mô hình đã nêu. Kết quả không bao gồm đầu vào phản ứng với hành động người học, giới hạn bộ nhớ cứng hoặc một chứng minh độ phức tạp bit.

## 3. Kết quả chính mới ở Định lý 1

Đơn vị thu nhập ngân sách mỗi lượt được chuẩn hóa bằng 1. m là mức tối đa của hành động chia cho thu nhập đó. Đặt k = floor(log₂ K), b = min(h,T). Γₖ là cực đại theo phân phối p của tổng min(1,√(k p(Iᵢ))). Đại lượng Bₖ bằng min(b√k,√(bT)).

| Miền | Bậc minimax đề xuất | Cơ chế |
|---|---|---|
| 1 ≤ m ≤ 2 | Γₖ | Thêm chuyên gia luôn thực hiện 0. Che điểm thưởng của mọi chuyên gia ở lượt nghỉ. Bất đẳng thức ℓ + g/2 = ∣g∣/2 ≤ 1 ở lượt chơi buộc số lượt nghỉ cùng bậc với regret đối với chuyên gia 0. |
| m > 2 cố định | min(T, Γₖ+Bₖ) | Đặt η = min(1,(m−2)/8). Dùng cặp mức chi (1−η,1+η) hoặc (1,1), với bước giá η/(4√n). Giới hạn hành động được thỏa vì (1+η)(2+3η) ≤ m. |

Ví dụ với hai chuyên gia, phản hồi ngay ở lượt kế tiếp và h = T, bậc thay đổi từ √T sang T. Kết quả là tệ nhất trên các bộ lời khuyên hợp lệ, cho từng m cố định. Hằng số cận dưới có thể tiến về 0 khi m giảm về 2 từ bên phải. Chưa chứng minh một tốc độ đều khi m thay đổi theo T.

## 4. Thử quy giản về khung có sẵn

| Nguồn đối chiếu | Quy giản thành công | Phần còn thiếu |
|---|---|---|
| [Gatmiry–Schneider, chương trình (7)](https://proceedings.mlr.press/v247/gatmiry24b.html) | Với lịch biết trước, dùng khối lượng trên các khoảng và đối ngẫu bao phủ rồi bỏ lượt ngoại tuyến. Sai khác tối đa hệ số 2 ở hàm độ phức tạp. | Để chọn tập giữ lại cần thông tin tương lai. Chưa có bước chuyển trực tiếp từ bộ giải biết đồ thị sang chính sách chung có ngân sách. |
| [Braverman và cộng sự, mục 2.2 và Định lý 5.5](https://arxiv.org/abs/2610.11074) | Ở một lần tua sổ, tín dụng được giữ lại vₜ trong [0,1] cho sai lệch tích lũy giữa v và phí nằm trong [0,h]. Sau chuẩn hóa đây là trường hợp con của subpacing. | Chiều ngược sai với (2,0), trần 1 và thu nhập 1. Còn vấn đề dự phòng thay đổi theo nhãn. Ánh xạ trực tiếp thưởng/phí có thể làm tổng phần dư tuyến tính nếu lợi ích dương nhưng phí bằng 0. |
| [Ryabchenko và cộng sự, Định lý 5.2 và Hệ quả G.2](https://arxiv.org/abs/2602.02634) | Có thể tách hạng phản hồi trễ thành chi phí dịch chuyển. | Với n cụm dài n², mỗi cụm có n nhãn đầu chờ đến cuối, biểu thức bỏ lượt theo tổng trễ ít nhất n²/2, còn Γ₁ tối đa 2n^(3/2). Chỉ tách hai bảo đảm đã viết ra, chưa loại trừ phân tích khác từ khung tổng quát. |
| [Harvey và cộng sự, công thức (2.6) và Định lý 2.1–2.2](https://doi.org/10.4171/MSL/38) | Hằng số γ và biên dừng căn bậc hai là kết quả đã biết. | Phần cần bảo vệ tính mới là cách mã hóa thời điểm dừng vào lịch trễ có chân trời công khai cố định và chuẩn hóa bằng giá trị minimax biết lịch. |

Điểm mạnh tiềm năng là định lý theo từng lịch với ngưỡng hành động và chính sách tính được. Chưa tìm thấy phép suy ra toàn bộ phát biểu từ những nguồn đã đối chiếu. Việc này không xác nhận quyền ưu tiên tuyệt đối. Bản thảo nguồn và bản xuất bản của Harvey là cùng một công trình.

## 5. Siết P∞ bằng giải tích

**Cận dưới tăng từ 430656/359587 ≈ 1,19764 lên γ√(π/2) ≈ 1,637993504229. Cận trên vẫn là π.** Đây là giá cạnh tranh giữa chiến lược chung và chiến lược biết lịch trong trò chơi hai bit, không phải tỷ lệ cải thiện dự báo tín dụng.

1. Bổ đề 11 cho giá trị biết lịch của các khối có độ dài công khai aᵢ bằng một nửa kỳ vọng trị tuyệt đối của tổng các dấu công bằng nhân aᵢ. Dùng bất đẳng thức dây cung để kiểm soát cả nhãn không đồng nhất trong khối.
2. Mệnh đề 12 lấy một thời điểm dừng τ ≤ N. Lặp từng dấu L lần cho đến τ, rồi lấp phần còn lại bằng nhãn độc lập từng lượt. Tổng số lượt luôn bằng LN. Trước khi khối kết thúc, không có thông báo nào cho biết nó là khối lặp cuối. Kỳ vọng điểm dự báo có dấu bằng 0.
3. Mẫu số biết lịch được tính từ phân phối dấu mới trên một lịch cố định. Không được thay f(τ) bằng kỳ vọng trị tuyệt đối của tổng có điều kiện theo τ. Nhầm lẫn ở đây sẽ làm mất hiệu ứng chọn thời điểm dừng.
4. Cho L tiến ra vô hạn trước khi tăng N. Với biên c√n và c < γ, chứng minh kỳ vọng √τ hữu hạn bằng phương trình nhiệt lùi và phần dư khả tổng. Sau đó dùng giới hạn f(n)/√n → √(2/π), cho c tiến tới γ. Xem Định lý 13.
5. Dừng tại 2 nếu hai dấu đầu trùng nhau và tại 4 nếu khác nhau đã cho 6/5. Phép đếm đến 4096 với biên 1,1√n cho 1,49852714. Các số này kiểm tra cơ chế, không phải giá P₄ hay P₄₀₉₆. Phép kẹp hữu tỉ chỉ kẹp hằng số cận dưới, không kẹp giá trị thật của P∞ tới 12 chữ số.

## 6. Quyết định Q1

**Nên đầu tư vòng phản biện bên ngoài trước khi nộp.** Định lý 1 và Định lý 13 là hai mục mà một phản biện có thể kiểm tra riêng. Đề nghị một người tái dựng cận dưới cho m sát 2 và người khác tìm lỗi về thông tin hiển thị trong phép nhúng thời điểm dừng. Đó là hai điểm có thể làm thay đổi kết luận nhiều nhất.

Nếu gửi tạp chí lý thuyết, nên giữ bảng tài chính ở vai trò minh họa hoặc chuyển sang phụ lục. Không chọn tạp chí chỉ bằng nhãn Q1. Chưa xác minh phân hạng từng tạp chí theo năm và ngành. Không có mẫu tài chính mới ở GD14. Ở ngân sách chính GD13, hai MAE của SBA tăng và hại trung bình tăng trên cả ba bảng so với GD12. Không nên gửi như một bài chứng minh ưu thế dự báo tín dụng.
