# Giai đoạn 7 • 28/12/2026

- PROOF.md có mô hình, cận minimax, chứng minh và biến thể dừng sớm ở mục F.
- REDUCTIONS.md có các quy giản thành công, điều kiện bị thiếu ở những phép thử khác và nguồn gần nhất. GD6.md là bản cũ để đối chiếu. Doi_chieu_GD7.csv ghi tên PDF, nguồn, SHA-256 và các trang đối chiếu trong Thu_vien_GD7.zip.
- design.md là kế hoạch thử nội bộ, biết trước kết quả GD3 và GD5. Lịch chi thay thế trong replay.py và biến thể dừng sớm đều được thêm sau khi xem kết quả chính. Không đăng ký trước và không có tập mới. protocol_GD5.md mô tả nguồn chính.

## Cách chạy

Python 3.12.16 với các phiên bản trong requirements.txt. Sau khi cài phụ thuộc bằng `python -m pip install -r requirements.txt`, chạy từ thư mục giải nén

    bash reproduce.sh
    sha256sum -c SHA256SUMS

Có thể chạy ngoại tuyến khi đã cài đủ thư viện. Không dùng python -O vì có các kiểm tra assert. Sai khác chữ số cuối giữa các nền tảng có thể làm đổi mã SHA-256. report.py dùng thêm matplotlib 3.10.8, ReportLab và IBM Plex Sans ở đường dẫn môi trường gốc để trình bày báo cáo, không cần để tái lập CSV. Văn bản và một phần số liệu báo cáo là nội dung cố định theo lần chạy này.

## Dữ liệu, mã, đơn vị

gd5_predictions.csv và gd5.py lấy từ hồ sơ giai đoạn 6, là dự báo tháng và mã phương pháp GD5. gd3_ab.csv chuyển từ monthly.csv của GD3, lấy A và B, ghép M2 và Any theo mẫu, tháng, số khoản vay và rate, đổi rate và hai cột dự báo sang bp bằng cách nhân 10.000. Không huấn luyện lại. A và B có cùng các tháng kinh tế. Bondora có mẫu con EE, FI và First chồng lấn. FM dùng biến đại diện, không diễn giải các chuỗi là các thử nghiệm độc lập.

run.py tạo metrics.csv, actions.csv, wins.csv, bootstrap.csv. Mỗi dãy được phát lại theo thứ tự tháng có dữ liệu. solve nhận ma trận E đã tính bởi các chính sách nhân quả, z theo hướng, h trần tính theo β, d độ trễ và m bước tối đa theo β. Mã mô phỏng ngoại tuyến. Chỉ phần ra quyết định được phép dùng đến t−d, phần kiểm tra chứng minh sau cùng dùng toàn chuỗi. Giá trị mae, down, peak trong metrics và replay tính bp. prefix là tỷ lệ lớn nhất ngân sách đã trả cộng khoản khóa trên ngân sách đến từng mốc. reg, bound, u, a và available dùng đơn vị β. bound là công thức trước khi lấy min với mT, chỉ là chứng chỉ cho adaptive và early. Các lượt đối chứng khác không nhận bảo đảm regret này.

- adaptive là quy tắc chính với độ dài cố định. flat thay trọng số bằng trộn đều. clip vẫn cập nhật giá và trọng số, chỉ chặn theo tiền sẵn có. hedge_clip dùng trọng số GD5. uniform trộn đều gốc. certified co cố định GD5. cap chặn ở β và greedy dùng dự phòng tham lam.
- wins dùng ngưỡng 1e−8 bp. bootstrap là GD7 trừ đối chứng ở Bondora β=1, khối 12 tháng, khoảng bách phân vị 95%. Không điều chỉnh đa so sánh.
- stress.py tạo stress.csv gồm lưới, 216 chuỗi ngẫu nhiên, 5 chuỗi chủ đích. Các CSV alternating, rebound, delay2, delay5, delay13 là chi tiết phiên bản chính. raw_peak_excess dùng các u trước co trên đường chạy thực, không phải mô phỏng lại chính sách độc lập. max_jump là độ tăng F lớn nhất trên các đợt đầy đủ, để trống nếu không có. early_ chỉ biến thể dừng sớm.
- replay.py dùng hai chính sách lịch thay thế, tạo paired_stress.csv và paired_trace.csv. Đối chứng clip được cập nhật trên lịch sử của chính nó. early_length đếm tổng số lượt trong đợt. Không chọn tập con kích hoạt để tuyên bố cải thiện chung.
- bounds.py kiểm tra 504 bộ tham số của cận dưới, có thể lặp sau khi chặn d ở T. interior.csv thử hệ số v qua cả khoảng trong lẫn biên. Kết quả giả lập không phải ước lượng minimax.
