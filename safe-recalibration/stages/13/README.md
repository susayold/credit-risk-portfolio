# GD13 · Anytime Learning with Hidden Feedback Schedules

[Bản thảo tiếng Anh](manuscript.pdf) · [LaTeX](manuscript.tex) · [Phản biện](REVIEW.md) · [Giao thức](protocol.md) · [Chứng chỉ](results/price.txt) · [Nguồn](references.csv)

29/12/2026. Bản thảo chưa bình duyệt. Định lý 1 đề xuất một chính sách chung theo mọi tiền tố T khi chưa biết lịch. Cận dưới khớp về bậc đối với m cố định từ 10 trở lên. Trò chơi hai bit riêng cho 430656/359587 ≤ P∞ ≤ π. Dữ liệu minh họa lấy từ GD10.

## Tái lập

Giữ GD08–12 trong các thư mục ngang cấp. Dùng Linux, Python 3.12 và bật assert. Trong thư mục này chạy

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
sha256sum -c SHA256SUMS
```

Để kiểm tra nhanh chứng chỉ hữu tỉ dùng python verify_price.py. Để biên dịch lại PDF dùng bash build.sh với pdfLaTeX trong bản sao riêng. Bản dựng PDF có dấu thời gian và kết quả dấu phẩy động có thể khác giữa nền tảng.

| Tệp | Công dụng |
|---|---|
| anytime.py | Stream(K,m,h).update(x,releases) trả hành động và bản ghi lượt. releases chứa các cặp chỉ số phát hành tính từ 0 và nhãn vừa về. local=False dùng nguyên mẫu sổ toàn cục. |
| reference.py | Dựng lại từ lịch sử, bộ giải SLSQP. Tham số horizon chỉ dùng để đối chiếu với GD12. |
| evaluate.py | Chạy cả hai biến thể, đối chiếu trên cùng đường trọng số và chạy tự do. first.csv, first_trace.csv.gz, first_crosscheck.csv giữ thiết kế đầu. panels.csv, trace.csv.gz, crosscheck.csv là thiết kế cuối. Các hàng fixed trùng giữa hai lần vì cùng dùng GD12. |
| attacks.py và pathwise.py | Thử phản ví dụ, phần dư Taylor, chi phí chuyển động, cực đại, thiếu tiền, tiền tố và phân phối phụ thuộc. |
| hunt.py và integerize.py | Tìm kiếm thăm dò và nắn trọng số thành số nguyên. Chạy lần lượt trong bản sao riêng nếu cần tìm lại. Nghiệm LP có thể khác. |
| hunt_ipm.py | Tìm kiếm bổ sung bằng phương pháp điểm trong. ipm.json.gz là chứng chỉ yếu hơn, không dùng cho định lý. |
| verify_price.py | Kiểm tra ten.json.gz bằng hai cách, không nhận kết quả từ nhật ký tìm kiếm. Xem price.txt cho danh sách lịch và mẫu số. |

Thay đổi sau khi quan sát gồm sổ so sánh cục bộ do hiện tượng nghỉ kéo dài, tìm kiếm theo nhóm nhỏ và quy đổi trọng số nguyên sau khi nghiệm số thực không vượt qua kiểm tra chính xác. Xem REVIEW.md. Mười bài PDF kế thừa đã lưu riêng từ GD12, không đăng lại toàn văn của bên thứ ba.
