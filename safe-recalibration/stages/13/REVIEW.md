# GD13 · Có nên nhắm Q1?

**29/12/2026. Đáng tiếp tục theo hướng lý thuyết học trực tuyến. Chưa khuyến nghị nộp ngay.** Phần mạnh nhất là định lý đồng thời cho mọi tiền tố khi không biết T và lịch trễ. Cận cho trò chơi hai bit là đóng góp riêng. Kết quả trên dữ liệu cũ không đủ để viết bài về tăng độ chính xác dự báo tín dụng.

[Bản thảo, mã và chứng chỉ](https://github.com/susayold/credit-risk-portfolio/tree/research/safe-recalibration/safe-recalibration/stages/13)

## 1. Thử phá GD12

| Phép thử | Kết luận |
|---|---|
| Đồng nhất điểm dừng với cực đại | Bác bỏ. T=16, K=2, m=1, h=0, chuyên gia (0,1), lượt đầu chưa có nhãn. Tại lượt 2, trọng số đều và hai đỉnh đều có độ hụt Frank–Wolfe bằng 0. Giá trị mục tiêu lần lượt là 0 và 0,9535037. Điểm đều là cực tiểu địa phương. GD12 chỉ cần bất đẳng thức bậc nhất nên phản ví dụ này không bác bỏ định lý. |
| Giả định hai bộ giải phải trả cùng hành động | Bác bỏ. Khi tự chạy, sai khác hành động lớn nhất là 1,70783 cho GD12 và 1,20777 cho GD13 với m=2. Đây là rủi ro tái lập dự báo nếu thay bộ giải. Khi ép cùng đường trọng số, các công thức và điều kiện dừng khớp tới sai số số học. |
| Cho T tăng gấp đôi rồi cộng cận | Có thể mất hệ số không bị chặn. Với 2j+1 đoạn độ dài 1,2,…,2^(2j) theo lũy thừa hai, cho M=2^j nhãn đầu mỗi đoạn trong j+1 đoạn cuối cùng về ngay sau cuối đoạn. Tổng cận từng đoạn ít nhất M(j+1), độ phức tạp toàn lịch tối đa √T+M√(j+1). Phản ví dụ nhằm vào cách cộng cận, không chứng minh mọi thuật toán khởi động lại đều kém. |
| Thay T bằng thời điểm hiện tại trong mọi công thức | Không đủ lập luận. Độ rộng 1/s giảm có thể làm thế làm trơn tăng khi cộng dồn. GD13 cố định phần nền ở 1/i theo lượt phát hành i. Bổ đề cực đại phải trả thêm chi phí thay đổi thang B và tính tổng có trọng số của biến thiên số dư. |
| Cắt giả tạo ở lượt T | Bản GD12 đặt cờ lượt T+1 bằng 0. Bản không biết T vẫn tính cờ này. Trong chứng minh chỉ thay trọng số cuối bằng đỉnh chuyên gia tốt nhất. Không đưa đỉnh đó vào trạng thái thật. |
| Kiểm tra chứng chỉ GD12 | Hàm dự phòng lower trong price_search.py gọi .items() trên danh sách cặp. Lỗi xuất hiện khi nghiệm nguyên thủy được làm tròn không khả thi ở T=10. Chứng chỉ T=8 cũ dùng nhánh đầy đủ, đã xác minh lại ra 21848/18311. Hàm mới trong hunt.py duyệt danh sách cặp, bỏ nghiệm nguyên thủy chung khi chỉ cần cận dưới. Thư mục GD12 được giữ nguyên để kiểm toán lịch sử. |

Không tìm thấy đường đi làm sai định lý GD12 trong phạm vi kiểm tra. Đây là tự thẩm định. Hai chương trình do cùng một quy trình nghiên cứu xây dựng nên vẫn có thể chia sẻ cách hiểu sai mô hình.

## 2. Điều gì mới ở GD13?

**Định lý 1, mục 2–5.** Một chính sách chỉ cần K, m và h. Với mọi tiền tố T, cận trên là hằng số phụ thuộc m nhân min(T, Γₖ+Bₖ). Ở đây k=floor(log₂K), b=min(h,T), Bₖ=min(b√k,√(bT)), Γₖ là cực đại trên phân phối p của tổng min(1,√(k p(Iᵢ))). Cận dưới giữ nguyên từ GD12 khi m≥10, kể cả đối thủ biết lịch. Không có tuyên bố khớp hai phía cho mọi m.

- Bₛ đổi theo tiền tố. Chi phí do tăng thang trong thế cực đại không quá một nửa mức tăng của Bₛ. Trong miền bₛk>s, tổng có trọng số được khống chế nhờ bₛ/Bₛ không tăng. Đây là chỗ cần người khác kiểm chứng kỹ nhất.
- Sổ so sánh cục bộ bắt đầu mỗi đợt chơi với tối đa min(h,l−1). Nó luôn lớn hơn hoặc bằng số dư thực của chuyên gia sau hoàn phí cũ. Chỉ sổ so sánh được đặt lại. Mọi khoản dự phòng của người học và dữ liệu nhãn cũ đều được giữ.
- Cây nhị phân ghép các ánh xạ số dư giảm tổng chi phí cập nhật sổ từ O(KT²) xuống O(KT log(2T)). Tổng chi phí thuật toán còn phụ thuộc số nhãn treo và số lần tính gradient. Chặn số vòng lặp tệ nhất mỗi lượt giảm một lũy thừa của thời gian nhờ chỉ cần chặn độ cong phía dưới. Chưa có bảo đảm về độ phức tạp bit hoặc tăng tốc thời gian thực.

**Kiểm tra độc lập ở mức mã.** reference.py không nhập mã bộ giải hay sổ của GD12/GD13. Nó dựng lại lịch sử và dùng SLSQP. Mỗi chính sách được kiểm tra trên 192 cấu hình, 3.792 quyết định. Sai lệch tối đa ở các đại lượng đối chiếu trên cùng đường đi dưới 1,3 × 10⁻¹². Các cờ quyết định khớp. Kiểm tra dừng sớm và thay phần tương lai chưa quan sát giữ nguyên các đầu ra tiền tố ở 192 ca GD13.

Các phép thử khác gồm 500.000 bộ số cho phần dư Taylor, 8.192 đường đỉnh nhị phân và hai nhóm ngẫu nhiên cùng cỡ, 128 phân phối lịch–nhãn phụ thuộc, 20 ca ép chi tiêu và 6.592 tiền tố kiểm tra các bất đẳng thức. Các phép ép chi tiêu bỏ qua bộ tối ưu, chỉ kiểm tra những mệnh đề không cần điều kiện dừng. Không suy ra định lý từ kết quả số.

## 3. Giá của lịch ẩn trong trò chơi hai bit

GD12 cho [1,19316258… đến 4,44288294…]. GD13 thu được **430656/359587 ≤ P∞ ≤ π**, tương ứng khoảng 1,19764063 đến 3,14159265.

Cận trên dùng hàm chặn trị tuyệt đối dạng bậc hai ở giữa, tuyến tính ở hai đuôi. Với thang √(2Q), chi phí kỳ vọng cho mỗi khoảng giảm từ 2 E√Q xuống √2 E√Q. Không đòi lịch độc lập với nhãn. Không nhận tính mới riêng cho bất đẳng thức martingale.

Cận dưới dùng 21 lịch dài 10, 77 trọng số nguyên trên các hàng đối xứng. Tổng có trọng số là 2.915.620, trừ 547.012 do hành động tốt nhất theo lịch sử, chia cho 3.955.457/2. Kết quả xác minh lại bằng phân số với hai cách dựng lịch sử. Đây là cận dưới của P₁₀, không phải giá trị chính xác của P₁₀, trò chơi con hoặc P∞. Các số thập phân trong nhật ký tìm kiếm không được dùng làm chứng minh.

## 4. Dữ liệu và tác dụng phụ

Bản thử đầu dùng ngưỡng nghỉ cũ cộng thêm số nhãn treo. Trên SBA3 với β bằng 5 và 10, nó nghỉ 265 và 268 trong 276 lượt. Sau khi xem kết quả, chúng tôi thay sổ so sánh và quy tắc nghỉ. Bản cuối nghỉ 26 lượt đầu trên cả 12 lượt chạy. Mọi kết quả của bản đầu được giữ lại. Không chọn phiên bản theo MAE.

| Dữ liệu tại β=1 | MAE GD12 → GD13 | Mức hại trung bình GD12 → GD13 |
|---|---:|---:|
| SBA3, điểm cơ bản | 23,05091 → 23,07247 | 0,35941 → 0,41421 |
| SBA đầy đủ, điểm cơ bản | 132,15142 → 132,16184 | 0,28084 → 0,29087 |
| CFPB, giờ | 3,47694 → 3,47467 | 0,03235 → 0,03248 |

MAE tăng ở hai đích SBA, mức hại trung bình tăng cả ba. CFPB đo xử lý khiếu nại. Hai đích SBA chung nhóm giải ngân. Đây là dữ liệu GD10 được dùng lại, có chỉnh thiết kế sau khi quan sát. Không có kiểm định độc lập mới hay kết luận ưu thế dự báo.

## 5. Quyết định và rủi ro công bố

Đối chiếu có mục tiêu với [Gatmiry–Schneider](https://proceedings.mlr.press/v247/gatmiry24b.html), [Braverman và cộng sự](https://arxiv.org/abs/2610.11074) và [phép quy giản phản hồi trễ](https://arxiv.org/abs/2602.02634). Danh mục PDF và hàm băm kế thừa ở references.csv. Chưa xác nhận quyền ưu tiên trên toàn bộ văn liệu.

1. Cận khi biết lịch có thể suy từ phép bỏ lượt và đối ngẫu bao phủ trong phạm vi hệ số hai. Cần đặt trọng tâm vào bảo đảm đồng thời mọi tiền tố, từng lịch ẩn và ngân sách cứng. Cây nhị phân, Frank–Wolfe và phép lấy tổng từng phần là kỹ thuật có sẵn.
2. Cần phản biện ngoài nhóm về phép cộng có trọng số, chi phí các đợt nghỉ, bước nhảy ở bₛk=s và quan hệ với các phép quy giản hiện có. Nếu một phép quy giản đã có cho cùng bảo đảm, phải điều chỉnh tuyên bố mới.
3. Khoảng P∞ còn rộng. Có thể giữ thành kết quả phụ nếu định lý chính đứng vững. Cần phân biệt mô hình số thực và chương trình dùng dấu phẩy động. Không hứa hẹn xác suất được nhận Q1.

**Khuyến nghị** là chuyển sang thẩm định lý thuyết độc lập trước khi nộp. Nếu nhắm tạp chí tài chính ứng dụng, cần một mẫu có thời điểm nhận nhãn thực, chốt thiết kế trước khi mở mẫu và so sánh lại với các quy tắc đơn giản.
