# Giai đoạn 2 • Chuyển tín hiệu giữa các nhóm vay

## Tái lập ngoại tuyến

Đã thử trên Python 3.12, Linux. Không cần tải hồ sơ khoản vay nếu dùng bảng đếm trong data/. Không sửa repo GitHub.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh
```

Nếu đã có đủ thư viện tương thích, chỉ cần lệnh cuối. Mã sẽ ghi lại các bảng trong out/. Dùng sha256sum -c SHA256SUMS trước khi chạy để kiểm tra bản tải. Có thể đọc ngay out/scores.csv và out/contrasts.csv bằng Excel. Lệnh thử dựng từ hồ sơ gốc là bash rebuild.sh, chỉ dùng khi có quyền sử dụng dữ liệu, curl và vài GB đĩa. Các URL công khai có thể thay đổi, từng tệp phải khớp SHA-256. Không đưa các tệp nguồn, cache hoặc ID lên GitHub. Nếu không thể tải lại nguồn, chạy ngoại tuyến vẫn bao gồm tính xác suất, lựa chọn trọng số, mô hình chuyển trạng thái và bootstrap.

## Nguồn

Dữ liệu Fannie Mae qua https://huggingface.co/datasets/yeigen/fannie-mae-loan-performance. Đây là bản sao bên thứ ba. Hai danh sách data/A.json và B.json định danh tệp, phiên bản, hàm băm. Tham khảo định nghĩa tại https://capitalmarkets.fanniemae.com/media/861/display. Đã đối chiếu toàn bộ kết quả chính M1–M3 của mẫu A với giai đoạn trước. Nhãn ra đời sau 12 tháng. Tệp raw duy nhất của một khoản thuộc một phần đầu vào trong mẫu đủ điều kiện. Kiểm tra trên các ID cho thấy không trùng trong mẫu và giữa hai mẫu. Không kiểm tra được trùng người vay. Không sử dụng thông tin định danh để huấn luyện.

A dùng 2 phần mỗi quý trước 2019Q3 (0,10), sau đó 3 phần (đầu, giữa, áp chót) để đủ tháng. B dùng 3,13 rồi 1, giữa trừ 1, số phần trừ 3. Cả hai dùng 97 quý từ 2000Q1–2024Q1 và quan sát đến 03/2025. Điểm gốc và ngưỡng chia 5 dải từ A 2000–2002 dùng chung. Kiểm tra 01/2004 đến 03/2024. Mỗi mẫu tự xây dựng lại xác suất và chính sách theo lịch. Đây là hai mẫu khác khoản cùng lịch và cùng thị trường, không cộng thành 486 tháng độc lập. Không khẳng định ngẫu nhiên hoặc đại diện. Dữ liệu lịch sử có thể đã được điều chỉnh sau ngày báo cáo.

extract.py lọc tuổi 0–6, còn mở, UPB gốc dương, D0–D2 ở tháng báo cáo đầu, bỏ ID biên, kiểm tra chuỗi tháng. Đích là D3+ lần đầu ở 12 tháng tiếp theo, trước khi thoát. D3+ thắng khi cùng tháng thoát, thiếu thông tin trước biến cố dẫn đến kiểm duyệt. Không coi mất dấu là âm. build.py tạo E,N,Y theo tháng × dải × trạng thái mốc 3 (tất cả, biết nhãn, D3+), A,U,V tương ứng với chỉ báo trễ nhị phân. e0,n0,y0 dùng trạng thái đầu, flow dùng tháng vào mẫu × tuổi 1–12 × dải × trạng thái đi × đích. Mất dấu loại ở bước thiếu, không phải trạng thái hấp thụ. Trạng thái 0–5 lần lượt là D0 sạch, D0 phục hồi, D1, D2, D3+, thoát. Ở bước 12 chỉ cần phân biệt còn mở với D3+ hoặc thoát.

## Phương pháp

- protocol.md là mô tả thăm dò viết trước khi tính điểm M4/M5, không phải đăng ký trước độc lập. model.py giữ nguyên hàm forecast của giai đoạn 1. Điểm logistic đóng băng trong data/score.json. Tại cuối t, c=t−độ trễ. M1 dùng 24 tháng vào mẫu c−35..c−12 đã đủ kỳ. M2 và M3 thêm ba nhóm c−5..c−3, chỉ quan sát ba bước đầu mỗi nhóm. Ước tính ca cuối kỳ bằng ca đã thấy cộng ca dự kiến trên khoản còn mở. M2 điều kiện theo dải, M3 thêm trạng thái và phục hồi, Any chỉ tách đang trễ/còn lại. M3 và Any co về tỷ lệ cùng trạng thái trên các dải với 20 quan sát giả. Cùng nhân PD từng dải M1 với tỷ số ca ước tính nhóm cũ trên số dự kiến theo M1 của nhóm cũ. Không có đầy đủ CP-LV.
- M4 dùng p2 + a(p3−p2). Đặt d=p3−p2 và y là nhãn. G là trung bình d(y−p2), C là trung bình d² trong tháng. Mức cải thiện Brier bằng 2aG−a²C. Chỉ nhận G,C của các tháng s đã đủ nhãn, s+12≤c. Từng tháng chia cho C+(0,0005)², chặn G đã chuẩn hóa trong [−2,2]. Trọng số giảm một nửa mỗi 60 tháng, nhân độ tương tự Gaussian của hướng cập nhật, log độ lớn, khoảng cách phân phối dải điểm TV và độ đồng thuận của ba nhóm nguồn. Tham số cụ thể trong experiment.py. Hệ số thô bằng (6+ΣwG')/(12+ΣwC') chặn vào [0,1]. Chặn tiếp ở (1−TV)√đồng thuận rồi làm tròn đến 0,25 gần nhất. Đồng thuận bằng trị tuyệt đối tổng ba hiệu chỉnh chia tổng các trị tuyệt đối. Không lịch sử thì khởi đầu 0,5 trước chặn. NoCap bỏ chặn thứ hai, Global bỏ trọng số tương tự. M4 chỉ đổi bước chuyển, giữ dự báo cũ của M3. Mục tiêu là Brier, không huấn luyện một bộ phân loại tháng xấu.
- M5 dùng xác suất chuyển theo từng tuổi với 24 tháng lịch kết thúc ở c. Tuổi j quan sát được từ các tháng vào mẫu c−j−23..c−j. Gộp 20 quan sát giả từ cùng trạng thái và tuổi ở mọi dải. Dự báo ngược từ tháng 12 về trạng thái ban đầu, D3+ và thoát hấp thụ. M5 có thể dùng nhiều thông tin gần đây hơn. Short dùng 6 tháng. Aligned ước lượng các chuyển đổi chỉ trên cùng 24 nhóm đã đủ kỳ như M1 rồi dùng các bước 4–12 trên trạng thái mốc 3, cùng cơ chế chuyển như M3. M5 trực tiếp không có dự báo nhóm cũ tương ứng, nên không tính đảo chiều riêng cho nó.
- Mọi lần chạy trong experiment.py đều phá nhãn chưa đủ, che các chuyển đổi sau c và xóa trạng thái tương lai tháng đích, đồng thời giữ quy mô từng dải, kiểm tra dự báo không đổi. Chỉ sử dụng kết quả chờ trong hàng đợi tại thời điểm đủ nhãn. Khi lag=3, chỉ lịch sử lùi lại còn thông tin đầu kỳ của nhóm đích đã biết. Mã tính điểm trên hồ sơ biết nhãn, tỷ lệ dự báo tháng dùng toàn bộ hồ sơ đầu vào. MAE tháng tính theo bp. Dùng số thực đầy đủ trong so sánh, ngưỡng hòa 1e−9 bp. Không định giá lợi nhuận hay tổn thất thực tế.

## Đọc kết quả

- scores.csv chứa trung bình đều theo tháng. brier_micro = Brier × 10^6, OE = ca thực tế / dự kiến gộp. harm_months đếm tháng có sai số tuyệt đối cao hơn M2, downside lấy trung bình phần tăng dương trên toàn tháng (tháng tốt tính 0), upside là phần giảm, worst là mức tăng tệ nhất. lost_vs_M1, downside1 đổi chuẩn sang M1. Dữ liệu này đo sai số dự báo. M2 là chuẩn để cô lập phần tăng do hành vi. Đây không phải định nghĩa nhân quả của chuyển giao âm.
- decisions_*.csv có từng quyết định. reversal chỉ khi M3 tốt hơn M2 trên nhóm cũ nhưng kém hơn trên nhóm mới. rescued là đảo chiều M3 mà M4 đưa về ngang/bằng hoặc tốt hơn M2. bad_in_M3_reversals trong scores.csv xét cùng tập đảo chiều M3 cho mọi mô hình. old_new.csv dùng dự báo nguồn riêng từng mô hình có bước chuyển. diagnostic.csv có ROC-AUC thăm dò dùng 1−a làm điểm báo nguy, không phải AUC vỡ nợ.
- contrasts.csv tính chênh lệch thứ nhất trừ thứ hai. Dương ở b, mae, down là có lợi cho mô hình sau. up dương là mô hình sau bỏ lỡ lợi ích. Phân vị bootstrap khối tròn theo cặp, 10.000 lần, độ dài 12/18/24. Khối giữ phụ thuộc cục bộ nhưng không khắc phục hoàn toàn thay đổi chế độ hoặc ước lượng lại mọi tham số. Không hiệu chỉnh nhiều so sánh. Nhóm rất ngắn chỉ dùng mô tả.
- timing.csv dịch vòng đúng chuỗi trọng số và so với mức trung bình thực tế. Đây là chẩn đoán hậu nghiệm, không được dùng để chọn mô hình. frontier.csv quét trọng số cố định hậu nghiệm. annual.csv báo cáo theo năm vào mẫu. weights.csv phân rã theo mức cập nhật. month_*.csv là sổ chi tiết, forecasts_*.npz có xác suất theo tháng × phương pháp × dải × trạng thái đầu.
- cross.py là kiểm tra hậu nghiệm đổi mẫu. AA là quyết định theo A và chấm trên A, AB giữ nguyên dự báo có điều kiện từ A rồi lấy cơ cấu và nhãn đích B, tương tự cho chiều ngược. Khi giữ nguồn, đánh giá cải thiện nhóm cũ vẫn thuộc nguồn đó. replication.csv báo giao hai tập tháng đảo chiều, Jaccard và tỷ trọng tổng mức hại trên giao. Không nhận diện nguyên nhân kinh tế. Các bảng switch_target.csv, source_target.csv chứa số chấm chéo và lịch đảo chiều.
