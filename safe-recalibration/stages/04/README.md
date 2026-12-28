# Giai đoạn 4 • Khi nào chuyển mức hiệu chỉnh gây hại?

## Chạy ngoại tuyến

Python 3.12.16 trên Linux, Bash, phiên bản trong requirements.txt. Giải nén vào thư mục riêng, cài phụ thuộc và chạy

    python -m pip install -r requirements.txt
    bash run.sh

Không bật Python -O vì có kiểm tra bằng assert. Mã tạo lại phân tích từ bảng đếm, dự báo và chỉ số ở data, ghi đè các bảng trùng tên trong out. Kiểm tra bản giải nén gốc bằng sha256sum -c SHA256SUMS trước khi chạy. Việc so băm sau khi chạy lại đòi hỏi cùng phiên bản thư viện và môi trường số học.

- protocol.md ghi thiết kế ban đầu, không phải đăng ký độc lập. Làm rõ cách triển khai trong decision.py. Dùng phần dư có hướng của lịch sử tính bằng bp và ngưỡng nửa bước hiện tại, không chia phần dư cho độ lớn bước. Có kiểm tra khối 12, 18, 24 tháng. Mẫu C được lấy trước khi chấm theo lựa chọn tệp ở data/C.json. A và B dùng chung lịch và hệ số điểm với C. FM và FM_alt là hai đích trên cùng nguồn Freddie. Các kiểm tra độ bền nhãn, thay đổi thời điểm khởi động, bảng so sánh cùng trần, phân tích dự phòng và đối chứng 13 sổ là thăm dò bổ sung.
- THEORY.md ghi điều kiện và chứng minh. datasets.py khôi phục bảng theo tháng, kiểm tra dự báo cũ và Brier. mathcheck.py kiểm tra ngưỡng và nghiệm phân vị. decision.py tính cảnh báo, bước quyết định, khoảng bootstrap và các đường co hoặc trần liên tục. run.py chấm ngoài mẫu và đối chiếu chéo. reserve.py kiểm tra ngân sách bình quân đến từng mốc. restart.py chạy lại với 16 cửa sổ 36 tháng chồng lấn.
- Thiết kế chính frozen dùng A từ 01/2006 đến 12/2014 để học phân phối, chấm từ 01/2016. Đối chứng local dùng lịch sử riêng đến t−13, tối thiểu 36 tháng đã chín. Với FM, tuổi 12 chứ không phải thời điểm cho vay. Các tháng đầu thiếu thay đổi 12 tháng gán bằng 0. Không có suy luận về lợi nhuận, người bị từ chối cho vay hay tác động nhân quả.
- Các đoạn văn trong report.py được biên soạn theo kết quả lần chạy này, không tự thay toàn bộ số liệu khi đổi dữ liệu. Tái dựng PDF tùy chọn cần ReportLab và phông IBM Plex Sans Regular/Bold theo đường dẫn ở đầu tệp. Bản PDF đã kết xuất được cung cấp riêng.

## Đọc đầu ra

Mở out/monthly_checked.csv để xem từng tháng đã kiểm tra. Các trường rate, M1–M6, Any, CP, Aligned, old2, old3, old_actual, D, z, zs, shock, source_margin, target_margin, new_harm đều tính bằng bp. new_harm là thay đổi có dấu, phần dương mới là hại. old_gain dương khi tốt hơn. dbrier là thay đổi Brier cá nhân, bs_delta_micro là dbrier nhân một triệu. n là số nhãn đích và source_n là số nhãn nguồn. Cột C, G là các hạng của Brier. Các tệp gốc trong data/ và out/month_C1.csv, out/cp_C.csv dùng xác suất 0–1.

- diagnostics.csv, mechanism_ci.csv, cross.csv, overlap.csv và robust.csv mô tả cơ chế. estimate ở mechanism_ci là sai hướng trừ quá mức trên tất cả các tháng trong cửa sổ, bằng chênh tỷ lệ hoặc bp. cross giữ dự báo và thay kết quả đúng tháng, chỉ để thử độ nhạy.
- warnings.csv cho Brier cảnh báo. estimate dương là tốt hơn mốc. scores_* cho xác suất, kích thước bước L theo λ, ngày lịch sử cuối. actions_* cho dự báo tỷ lệ. Q1 ở đây là λ=1, độc lập với xếp hạng tạp chí. Any*0.5 áp nửa bước từ M2 tới Any.
- policies.csv, paired.csv, prefix.csv và same_cap.csv có sai số, rủi ro, so sánh từng cặp (đối chứng trừ quy tắc phân vị λ=1), trần tích lũy và cùng trần bước. Tháng trọng số đều. tail5 là trung bình ceil(5% × số tháng) mức hại lớn nhất, J=MAE+risk. prefix tính từ lúc bắt đầu chấm. All trong diagnostics gồm 219 tháng Fannie. All trong policies/frozen chỉ gồm 99 tháng Fannie. ex2020 loại theo tháng vào nhóm, khoảng kết quả vẫn có thể chạm 2020.
- curves.csv là điểm gãy chính xác trong từng đường. efficient_policies.csv chỉ lọc các điểm hữu hạn trong policies. hindsight.csv tối ưu hồi cứu riêng bốn đường. fixed.csv chọn trên A. budget.csv chấm quy tắc đã khóa trên từng mẫu.
- reserve.csv, reserve_paired.csv, reserve_monthly.csv cho mức dự phòng, hiệu quả và sổ từng tháng. estimate dương là MAE của đối chứng ref trừ MAE phương pháp style. delayed dùng một sổ chung, split13 chia theo tháng modulo 13, partial thu hẹp theo nhãn một phần và cap giới hạn bước từng tháng. restart.csv cho các lần khởi động lại. Bootstrap lấy lại chuỗi chênh lệch đã ghi, không huấn luyện lại hay tái chạy sổ trong mỗi lần lấy mẫu. Các trường hợp lặp lại giữa cấu hình không phải mẫu độc lập.

## Nguồn và tái dựng

Đọc PHASE3_source_notes.md như tài liệu lịch sử của giai đoạn 3, các tên tệp và lệnh trong đó áp dụng cho bộ mã giai đoạn 3. Lệnh dành cho giai đoạn 4 là bash fresh.sh nếu có quyền truy cập các nguồn, mạng, curl, RAM và dung lượng cho dữ liệu thô. Lệnh này dựng lại A/B/C, ảnh Freddie, CP-LV và chạy phần chính. Giữ hệ số điểm cố định data/score.json và chỉ số vĩ mô data/msi.csv. Có thể gặp lỗi nếu chủ nguồn thay tệp. Quy trình tải theo băm dùng phiên bản ở data/*.json. Không phát hành lại dữ liệu cấp khoản vay, mã định danh hay tệp tải thô. Bản kèm theo chỉ có bảng tổng hợp, dự báo và thông tin kiểm toán. data/audit_ids.txt có thứ tự C, A, B với số ID đủ điều kiện toàn kỳ, tính duy nhất và số trùng C ở hai dòng cuối. Các đối chiếu trong giai đoạn này chạy từ bảng giai đoạn 3 ở A, B và Freddie, tải và dựng lại C từ đầu. Chưa thử lại toàn bộ quá trình tải A/B và Freddie trong cùng một lệnh fresh.sh.
