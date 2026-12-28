# M6 · Bảo đảm nào có thật?

## Biến và giả định

Mỗi tháng t có N_t khoản và năm dự báo chuyên gia. Mức nền b_t là PD trung bình M2 trên đúng tập đầu vào đó. Các chuyên gia là giữ nền, chuyển 50% hoặc 100% chênh lệch từ Any, chuyển 50% hoặc 100% chênh lệch từ M3. Các giá trị dự báo theo khoản và tỷ lệ thực tế r_t đều thuộc [0,1]. Quy ước ở đây dùng bp, một bp = 0,0001. Mục tiêu là bảo vệ sai số tuyệt đối của tỷ lệ theo tháng. Quy tắc không có bảo đảm theo từng người vay, Brier, lợi nhuận, chi phí vỡ nợ hay tỷ lệ đảo chiều.

## 1. Phép chiếu và cận sắc

Với dự báo thô p_tj và trung bình u_tj, đặt s_tj = min(1, B / (10000 |u_tj − b_t|)), quy ước s=1 nếu mẫu số bằng 0. Trên từng khoản dùng q_tj = p_t0 + s_tj (p_tj − p_t0) với p_t0 là vectơ dự báo nền. Mọi dự báo đều là xác suất. Lấy trung bình trên khoản rồi trộn với trọng số không âm tổng 1 cho tỷ lệ m_t. Do đoạn [b_t−B/10000, b_t+B/10000] lồi, |m_t−b_t| ≤ B/10000.

Với e_t(m) = 10000 |m−r_t|, bất đẳng thức tam giác đảo cho e_t(m_t) − e_t(b_t) ≤ 10000 |m_t−b_t| ≤ B. Thực ra supremum vế trái trên r_t thuộc [0,1] đúng bằng 10000 |m_t−b_t| vì r_t=b_t đạt dấu bằng. Bởi vậy, giới hạn dịch chuyển là điều kiện cần và đủ để bảo đảm cận này cho mọi tỷ lệ thực. Không có dự báo khác nền nào bảo đảm luôn tốt hơn hoặc bằng nền trên mọi kết quả nếu chọn trước khi biết r_t. Kết quả này là hệ quả cơ bản, không tuyên bố định lý mới.

## 2. Hàm mất mát và thời điểm học

Đặt Δ_t(m)=e_t(m)−e_t(b_t), L_t(m)=Δ_t(m)+λ max(0,Δ_t(m)), λ≥0. L là hàm lồi theo m vì nó là max của Δ và (1+λ)Δ. Cộng lại e_t(b_t) cho thước đo được báo cáo J=MAE+λ×downside. Với các hành động đã chiếu, L nằm trong [−B,(1+λ)B]. Do đó độ rộng H=(2+λ)B. Chuẩn hóa x_tj=(L_tj+B)/H thuộc [0,1]. Hằng B cộng chung không tác động đến softmax.

Tại đầu t, chỉ có đủ nhãn của s≤t−13. Các ngày vào mẫu liên tiếp. Chọn w_tj tỷ lệ với exp(−η Σ_{s≤t−13} x_sj). Có 12 vectơ tổn thất quá khứ chưa được quan sát so với học phản hồi tức thì. Không nhận nhãn sớm cho các ca đã vỡ nợ. Trong thí nghiệm, mọi hành động được chấm khi đến hạn kể cả hành động có trọng số nhỏ. Đây là phản hồi đầy đủ có trễ. Nếu chỉ quan sát nhãn sau quyết định duyệt vay, bảo đảm này không tự áp dụng. Số tháng T phải biết trước trong cách chọn η bên dưới.

## 3. Cận regret hữu hạn

Gọi v_t là trọng số exponential weights nếu đã biết các x_s với s<t. Với K=5, khởi tạo đều, bất đẳng thức Hoeffding áp dụng cho phân phối v_t trên x_t thuộc [0,1] cho log Σ_j v_tj exp(−η x_tj) ≤ −η v_t·x_t + η²/8. Cộng theo t, cận dưới log tổng trọng số bằng số hạng của chuyên gia cố định tốt nhất, suy ra Σ v_t·x_t − min_j Σ x_tj ≤ log K/η + ηT/8.

Cho z_t là tổng các x_s bị thiếu, mỗi tọa độ trong [0,12]. Đi từ w_t tới v_t theo đường trọng số tỷ lệ w_tj exp(−u z_tj), 0≤u≤η. Đạo hàm kỳ vọng x_t theo u là âm hiệp phương sai của x_t và z_t. Cauchy–Schwarz và cận phương sai theo độ rộng cho trị tuyệt đối không quá 12/4. Do đó (w_t−v_t)·x_t ≤ 12η/4. Dùng Jensen cho L_t của dự báo trộn, đổi về bp rồi cộng lại:

    R_T = Σ L_t(m_t) − min_j Σ L_t(q̄_tj)
        ≤ H [ log(K)/η + ηT(1+2×12)/8 ].
    η = sqrt(8 log K / (25T))
    R_T ≤ H sqrt(25T log K / 2).

Đây là một trường hợp của lý thuyết Hedge có phản hồi trễ, khớp dạng cận của Korotin, V’yugin & Burnaev (2019), Corollary 1, công thức (6), với phân phối tiên nghiệm đều trên các chuỗi chuyên gia cố định. Chuyên gia cố định là cùng một quy tắc qua các tháng, có thể sinh dự báo khác nhau theo dữ liệu. Không phải chuyên gia tốt nhất thay đổi mỗi tháng, cũng không phải CP-LV hoặc mọi mô hình ngoài tập. Không cần giả định iid cho kết quả đại số này. Nếu lịch tháng có lỗ hổng hay chậm báo cáo lâu hơn, phải đổi cận số vectơ còn thiếu.

## 4. Diễn giải

B=25 bp, λ=1 là lựa chọn thí nghiệm, không phải chi phí quan sát được. Với T=219, cận trung bình khoảng 22,73 bp/tháng, rất lỏng so với regret quan sát A 1,15 và B 0,96 bp/tháng. Với T=46, cận trung bình khoảng 49,60 bp/tháng. Chỉ cận dịch chuyển là bảo đảm hữu ích trực tiếp ở từng tháng. Không thể dùng cận regret để tuyên bố đánh bại đối chứng. Xem out/certificates.csv và kiểm tra trong m6.py, audit.py.
