# Giai đoạn 1 · M1, M2, M3

Thử nghiệm thăm dò đến tháng vào mẫu 03/2024. Không ghi lên GitHub. Không kèm dữ liệu cấp khoản vay, token hoặc bản sao các tệp thuộc repo của bạn.

## Chạy lại phần chính mà không tải dữ liệu

Dùng Python 3.12, môi trường riêng. Chạy từ thư mục đã giải nén.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python replay.py
```

Nếu môi trường đã có các thư viện tương thích thì lệnh cuối chạy ngoại tuyến. Lệnh này tái tính từng dự báo từ bảng đếm, kiểm tra đối chiếu sổ kết quả tháng, sau đó tạo khoảng bootstrap. Chạy thêm `python summarize.py` để lập lại các bảng so sánh từ sổ tháng.

## Chạy từ đầu

1. Chỉ tải nguồn khi bạn có quyền dùng. Cần bash, curl, kết nối mạng, vài GB đĩa và RAM đủ cho bốn tiến trình. Dùng `bash run.sh`. Nếu nền tảng bị chặn, đặt các tệp Parquet tương ứng tại raw/<key>.pq theo manifest.json. Băm SHA-256 bắt buộc khớp. Phần dữ liệu thô và cache tạo ra chỉ dùng cục bộ. Không đẩy chúng lên GitHub.
2. Để kiểm tra riêng Freddie Mac, tạo thư mục repo, lấy đúng bốn tệp từ bản checkout của susayold/credit-risk-parameter-modeling tại 34312e263bd808971caf3759241a8ecb4b2c8176. Ví dụ, nếu thư mục Git cục bộ là ../credit-risk-parameter-modeling, chạy đoạn dưới. Không có bốn tệp thì run.sh chỉ chạy phần Fannie Mae. Kết quả Freddie Mac đã tính nằm trong results/github_*.csv.

```bash
mkdir -p repo
for fn in portfolio.py measures.json portfolio.json protocol_zenodo.md; do
  git -C ../credit-risk-parameter-modeling show "34312e263bd808971caf3759241a8ecb4b2c8176:$fn" > "repo/$fn"
done
python github_check.py
```

github_check.py kiểm tra bốn Git blob, gọi portfolio.build, so khớp toàn bộ portfolio.json và dùng portfolio.migration. Với từng quý đích 2020Q4 và 2021Q2, dùng tuổi 4–11. G1 giữ tỷ lệ chạm D3+ tháng sau từ tuổi 1–6 của quý mẫu trước trong bộ. G2 dùng tỷ lệ chung ba tuổi ngay trước trong cùng quý. G3 phân theo D0/D1/D2, chuẩn hóa theo số khoản đang mở ở đầu bước. Bỏ đích không quan sát khi tính lỗi. Đây là kiểm tra theo tuổi, không tái hiện lịch công bố. Không nhận diện được lần D3+ đầu tiên từ bảng gộp.

## Nguồn và định nghĩa

- Bản công khai của bên thứ ba https://huggingface.co/datasets/yeigen/fannie-mae-loan-performance, mã phiên bản và SHA-256 từng phần trong manifest.json. Không phải trích xuất trực tiếp từ Fannie Mae. Định nghĩa gốc https://capitalmarkets.fanniemae.com/credit-risk-transfer/fannie-mae-single-family-loan-performance-data và https://capitalmarkets.fanniemae.com/media/861/display. Kiểm tra hàm băm chỉ xác minh sự khớp với bản sao này. Không hàm ý mẫu đại diện hay quyền tái phân phối.
- Mẫu có chủ đích. Từ 2000Q1 đến 2019Q2 chọn part 0 và 10. Từ 2019Q3 đến 2024Q1 chọn part 0, phần ở giữa và phần áp chót vì cách sắp xếp theo tháng thay đổi. Quyết định dựa trên độ phủ tháng trước khi chạy mô hình. Không nhân rộng ra toàn thị trường. So sánh theo giai đoạn có thể lẫn ảnh hưởng bố trí tệp.
- extract.py bỏ ID đầu/cuối từng phần, kiểm tra ID liền mạch và không trùng trong mẫu. Mốc 0 là tháng báo cáo đầu, tuổi 0–6, UPB gốc dương, D0–D2, không mã thoát. Dùng UPB gốc thay số dư hiện hành và thêm FICO, LTV, DTI, kỳ hạn ở nguồn mới. D3+ là mã trễ hạn số từ 3. Mã 01 hoặc mã thoát khác cạnh tranh, D3+ thắng khi cùng tháng. Thiếu tháng/trạng thái không rõ trước biến cố thì dừng, trừ khi có mã thoát. Chỉ chấm nhãn biết rõ, không gán mất dấu bằng 0. Không suy diễn D3+ là tổn thất hay vỡ nợ kế toán.
- Mô phỏng thông tin cuối tháng, giả sử đặc trưng đầu vào sẵn có. Đây là một phiên bản lịch sử, không có tệp đúng ngày phát hành. Thử lag3 là lùi ba tháng phần thông tin lịch sử. Bản ghi gốc của nhóm đích vẫn được biết. Đích là chạm D3+ ở các tháng 1–12 trước khi thoát.
- design.md ghi cấu hình pilot trước khi tính điểm, không phải đăng ký nghiên cứu độc lập. Brier là thước đo chính theo đề cương cập nhật. Phân tích bổ sung sau khi xem kết quả nằm ở robust.py, ages.py, support.py. Khoảng 95% phân vị với 10.000 lần lấy khối tròn ghép cặp theo tháng. Không hiệu chỉnh đa kiểm định hay bảo đảm khi có thay đổi cấu trúc. Hai nửa mẫu dùng chung mô hình xếp hạng và cú sốc lịch.
- model.py học logistic trên 2000–2002, cố định năm nhóm điểm, tính tỷ lệ M1 theo 24 tháng đủ nhãn với cộng 0,5 trên mẫu số cộng 1. M2 ước tính rủi ro tháng còn lại từ nhóm cùng dải còn mở ở mốc k. M3 chia thêm trạng thái, co với 20 quan sát giả theo tỷ lệ cùng trạng thái trên các dải. Cả hai tính số ca đã biết cộng số ca dự kiến trên phần còn mở, chia tổng không mất dấu đến k. Không gán nhãn tương lai cho khoản đang mở. Tỷ số giữa tổng ca ước tính và số ca theo M1 ở nhóm cũ nhân với M1 từng dải của nhóm mới. M1 ở đây là chuẩn tính lại tại mốc dự báo, không phải dự báo lưu tại ngày mở khoản cũ. M2 chính dùng việc đã chạm D3+ tính tới mốc, không dùng toàn bộ thời điểm. Không phải thuật toán CP-LV. Không ước lượng chi phí lợi nhuận.
- Tại t, train gồm t−35 đến t−12. Nhóm cũ gồm t−5 đến t−3, mỗi tháng chỉ lộ 3 bước. Đích là tháng t. Kiểm tra 243 mốc bằng cách phá nhãn chưa đủ kỳ, thay đổi phân bổ trạng thái tương lai tháng đích và so dự báo. Phép thử này không xác minh lịch chỉnh sửa dữ liệu của bên cung cấp.

## Đọc kết quả

- quality.csv, coverage.csv, score.json, states.csv ghi loại mẫu, độ phủ, hệ số và số ca theo trạng thái tại mốc ba tháng. counts.npz có ba mảng số lượng [291 tháng, 5 dải, 7 trạng thái] theo thứ tự ở states.csv, gồm tất cả, biết nhãn và số ca. Tháng t=0 là 01/2000.
- monthly.csv chứa sổ dự báo. case=main là chính. pd là xác suất trung bình, rate là thực tế, old là nhóm cũ, bs là Brier, ll là log loss, exp là số ca dự báo trong mẫu biết nhãn. Hậu tố 1–3 là mô hình. Oracle_old dùng kết quả cuối của nhóm cũ để tách lỗi sau thí nghiệm, không được dùng dự báo. decomposition.csv ghi MSE theo bp bình phương, có thành phần tương tác.
- metrics.csv, deltas.csv ghi điểm và hiệu quả. Chênh lệch dương là mô hình thứ hai tốt hơn. BS_micro bằng 10^6 lần chênh lệch Brier. MAE tính theo bp, 1 bp = 0,01 điểm phần trăm. PooledBS cân theo khoản, BS trung bình đều qua tháng. O/E gộp số ca. calibration.csv ước lượng logistic gộp từ các ô tháng và dải. AUC gộp khác AUC bình quân nội tháng.
- age_tests.csv, ages_monthly.csv so các mốc, D1 riêng, D2 riêng, any là chỉ có/không trễ ở mốc, late gộp D1/D2 nhưng tách phục hồi, status bỏ phục hồi. Mỗi khoảng tuổi lấy một nhóm mỗi tháng theo thời gian thực đã quan sát. Các biến thể dùng tỷ trọng trên khoản có nhãn khi chấm nên MAE có thể lệch ở chữ số thứ 5. Không so old khi thời gian quan sát khác nhau như thể cùng đích. fixed tái chuẩn hóa trên các dải hiện diện, xem thêm support.csv cho các tháng có đủ năm dải.
- robustness.csv, extra_monthly.csv so cách chia dải, chuẩn hóa và hồi quy ridge theo cửa sổ mở rộng. R2 và R3 học phần sai lệch tỷ lệ nhóm mới trên các tháng đã đủ kỳ, tối thiểu 60 tháng. R2 dùng mức M1, M2 và gia số D3+/thoát từng tháng 1–3. R3 thêm tỷ trọng D1, D2 và đã phục hồi. repo dùng dạng phân tầng của github với UPB gốc, không thay thế bằng dữ liệu Freddie. support.csv có thêm kiểm tra gộp dải dưới 500 vào dải đông nhất, và dùng ngũ phân vị động. bands.csv là sổ gộp theo 5 dải.
