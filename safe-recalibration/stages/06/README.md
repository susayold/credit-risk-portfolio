# Kiểm định giai đoạn 6 • 28/12/2026

Đọc PROOF.md để kiểm tra phát biểu, biến đổi và chứng minh. THEORY_GD5.md là văn bản gốc. protocol_GD5.md mô tả thiết kế cũ. Giai đoạn 6 là thẩm định lý thuyết và phân tích bổ sung sau khi đã biết kết quả. Không đăng ký trước. Doi_chieu.csv có tên tệp, URL gốc, trang PDF, kết quả chính và SHA-256 cho kho Thu_vien_GD6.zip. page_map.csv là chỉ mục tự động theo trang, không phải kết quả phân loại tính mới.

## Tái lập ngoại tuyến khi đã có thư viện

Dùng Python 3.12.16 từ thư mục đã giải nén. Để cài phụ thuộc nếu cần, dùng một môi trường riêng và chạy `python -m pip install -r requirements.txt`. Sau đó chạy

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python audit.py
    sha256sum -c SHA256SUMS

audit.py ghi lại 7 tệp CSV trong results. Không dùng tùy chọn -O vì cần chạy assert. Có thể khác chữ số cuối khi thay nền tảng. SHA256SUMS dùng để kiểm tra bản phát hành, thay đổi một byte sẽ làm khác mã kiểm tra. report.py là mã tạo bản trình bày riêng, không cần để kiểm định. Mã này dùng ReportLab cùng hai tệp IBM Plex Sans theo đường dẫn trên máy tạo. Nếu dựng PDF nơi khác, cần thay đường dẫn font. Số liệu hiển thị trong report.py được ghi theo bản kết quả lưu kèm, không tự sửa nếu thay dữ liệu.

## Bảng kết quả

- grid.csv gồm 9 tổ hợp độ trễ và trần số dư với 7^4 chuỗi mỗi tổ hợp. Mỗi chuỗi kiểm tra 4 mốc. bridge_margin là độ dư nhỏ nhất của bất đẳng thức TV. max_robust_excess là phần vượt ngân sách lớn nhất tính cả dự phòng. worst_bound và min_regret_margin kiểm tra regret cuối chuỗi. failures_unscaled chỉ áp dụng đúng 5 chuyên gia trong lưới.
- witness.csv thử 2 chuyên gia khác với lưới. raw là bỏ co, co là có co. Kiểm tra hòa hai sổ xuất ra màn hình. original.csv chạy hỗn hợp gốc ở 160 tình huống ngẫu nhiên.
- finite_exact.csv truyền khối lượng xác suất qua các trạng thái số dư rời rạc với d=1, dùng số dấu phẩy động. finite_mc.csv dùng d=13. mc và analytic ở tệp MC chia cho βT. analytic ở tệp exact chưa chia. Đây là cận so sánh thông qua 2 chuyên gia, không phải regret đo từ mô phỏng huấn luyện người học.
- comparison.csv đối chiếu 6 thuật toán trên dự báo cũ theo tháng, kiểm tra trùng gd5_summary.csv. mae_gap là MAE có co trừ trộn đều. risk_reduction là hại trộn đều trừ hại có co. lo và hi lấy từ gd5_paired.csv, đã đảo dấu cho cùng chiều với mae_gap, không ước lượng lại bootstrap. Các cột đỉnh dùng đơn vị bp.
- ablation.csv giữ cùng ρ. shrink là trộn đều có co trừ trộn đều. weight là Hedge có co trừ trộn đều có co. Kết quả âm tốt hơn cho cả mae, down và peak. Không gán khoảng tin cậy của comparison.csv cho ablation.csv. Cấu hình là 6 chuỗi nhân 4 mức ngân sách, không độc lập.
- gd5.py là mã quy tắc cũ. Ba tệp gd5_*.csv là dữ liệu tổng hợp và kết quả lưu ở giai đoạn 5. Mô hình tín dụng đầu vào không được huấn luyện lại. Các chạy lại giữ R=β+H như bản cũ. Phần kiểm tra lưới sử dụng R=min(M,β+H) trong phát biểu mới.
