# GD10 · Cận đồng thời khi không biết lịch trả nhãn

Bản đề xuất ngày 28/12/2026, chưa qua bình duyệt. Phần mới cần phản biện nhất là mục 2–4. Mục 5 dùng lại hai bổ đề đã ghi rõ ở GD9. Mục 6 là kết quả riêng về hệ số hữu hạn. Mã số thực chỉ minh họa định lý. Chứng chỉ hữu tỉ mục 6 có thể kiểm tra độc lập.

## 1. Phát biểu và thứ tự lượng từ

Giữ [mô hình GD9, mục 1](../09/THEORY.md). Ở t, người học biết các chính sách đề nghị gì và mọi nhãn i có i+d_i≤t. Thời gian trễ nguyên d_i≥1 không được thông báo trước. Khi về nhãn có chỉ số gốc, phản hồi đầy đủ và được lưu. Hành động trên cùng đoạn [0,D_t], D_t≤m, tính theo β. Với sai số nền có hướng z, lợi ích g(a)=|z|−|z−a| và hại ℓ(a)=[−g(a)]₊. Mỗi chuyên gia có trần h=H/β, được cấp 1 mỗi lượt và luôn khóa đủ bước chưa quyết toán. Người học không có trần tích lũy, phải giữ ∑ℓ≤n với mọi tiền tố n. R_n là tổng lợi ích của chuyên gia cố định tốt nhất sau n lượt trừ tổng lợi ích người học, theo đơn vị β.

Với n≥1, lấy τ_i=min(n,i+d_i−1), I_i={i,…,τ_i} cho i≤n, và

    Γ_n(d) = max_{p∈Δ_n} ∑_{i≤n} √p(I_i),     L_n(d) = min(n,h+Γ_n(d)).

**Định lý ứng viên.** Với m≥11 và K≥2 cố định, có một thuật toán tất định dùng chung cho mọi lịch, không cần biết d hay chân trời của bộ điều khiển. Trên mọi đường đi, với mọi n,

    tổng phí thật cộng dự phòng trên các vị trí chưa quyết toán ≤ n,
    β R_n ≤ C_{m,K} β L_n(d).

Ở dòng đầu mỗi vị trí chỉ được tính một lần. Ngược lại, với từng lịch cố định và mọi người học hợp lệ, kể cả nếu biết lịch, tồn tại đầu vào có kỳ vọng regret ít nhất β L_n(d)/2000. Do đó giá trị cạnh tranh đồng thời

    inf_{A nhân quả, không nhận lịch} sup_d sup_{đầu vào hợp lệ}
          E[βR_n(A)] / (β L_n(d))

nằm giữa hai hằng dương độc lập với n,h,d. Thậm chí một A đạt cận trên cho mọi n và từng d. Tránh đặt inf riêng sau khi đã chọn d, vì như vậy có thể lập trình cứng lịch đó. Lấy sup mọi lịch và bỏ mẫu số sẽ cho bậc tuyến tính khi không nhãn nào kịp về. Cận trên dùng được với m≥1. Không tối ưu hệ số theo K hay m. Các chuyên gia có thể tự có chân trời riêng. Chứng minh không cần độ trễ độc lập với giá trị nhãn cho chiều trên.

## 2. Bài toán vector và cách cập nhật

Ở mỗi i cho một tập compact các vector khả dĩ trong ℝ^p. Sau khi thấy tập nhưng trước khi thấy F_i thật, chọn F̂_i trong tập hoặc bao lồi. Đặt e_i=F_i−F̂_i, |e_ij|≤b_ij≤B_j với b_ij đã biết khi dự đoán. Khi nhãn về, quan sát toàn bộ e_i. Mục tiêu là chặn chuẩn tổng e trên mọi tiền tố.

Gọi v_0=0. Tại đầu lượt t, đặt R bằng tổng e_i đã về, P là các i<t chưa về. Tính v=v_{t−1} riêng theo từng tọa độ j. Bỏ chỉ số j trong công thức vô hướng. Với i∈P, đặt

    a_i=v_{i−1},      q_i=1+∑_{s=i}^{t−2} (v_s−v_{s−1})²,
    H_i(v)=(v−a_i)/√(q_i+(v−v_{t−2})²+(v−a_i)²),
    v = R + ∑_{i∈P} b_i H_i(v).                                      (1)

Nếu P rỗng, đặt v=R. Chọn F̂_t cực đại hóa v·F trên tập khả dĩ. Vì thế v·e_t≤0. Cập nhật q của nhãn cũ bằng bình phương gia số vừa tính, thêm nhãn mới với neo v và q=1. Nếu nhãn về thì xóa nó khỏi P và cộng e vào R. Đây là toàn bộ thông tin cần thiết cho phần dự đoán.

Vế trái trừ vế phải (1) liên tục, không dương ở R−∑b_i và không âm ở R+∑b_i. Chia đôi theo dấu luôn giữ một nghiệm, kể cả khi hàm không đơn điệu. Có thể chọn nghiệm bằng quy tắc chia đôi cố định. Khi dùng nghiệm gần đúng, ký hiệu ρ_{t−1} là vector v trừ vế phải, η_n²=∑_{t≤n}‖ρ_{t−1}‖². Mỗi H có hệ số Lipschitz ≤2 vì là tọa độ đầu của vector (v−a,v−v_cũ,√q) chuẩn hóa, độ dài trước chuẩn hóa ≥1. Số bước chia đôi O(log(2+t max B_j)+log(1/tol)) đủ cho dung sai tuyệt đối cố định (với tol≤1). Bản Python dùng 54 bước và kiểm tra trực tiếp sai số. Phần hiệu chỉnh cần O(p|P|) bộ nhớ và O(p(1+|P|)) phép tính mỗi lần tính hàm. Bản kiểm toán còn lưu lịch sử.

## 3. Bất đẳng thức theo đường đi

Với x_0=0, Δx_k=x_k−x_{k−1}, s_k=√(1+∑_{l≤k}Δx_l²), f(x,s)=√(x²+s²), có

    |x_N| ≤ 1 + 3√(∑_{k≤N}Δx_k²)
             + ∑_{k≤N} [x_{k−1}/f(x_{k−1},s_{k−1})] Δx_k.           (2)

Chứng minh bằng cách tăng s trước, sau đó tăng x. Đặt u=Δx_k, s=s_{k−1}, r=s_k. Tăng s tốn ≤r−s. Khai triển theo x ở r, phần dư ≤u²/(2r)≤r−s do đạo hàm bậc hai ≤1/r. Khi thay đạo hàm tại r bằng đạo hàm tại s, độ chênh ≤(r−s)/r vì f(x,r)−f(x,s)≤r−s, |x|≤f(x,s), f(x,r)≥r. Nhân với |u|≤r tốn thêm ≤r−s. Cộng dồn, dùng f(0,1)=1 và s_N−1≤√∑Δx². Dạng này lấy cảm hứng từ bất đẳng thức Davis theo đường đi của Beiglböck và Siorpaes. Việc làm trơn giúp (1) liên tục.

## 4. Bổ đề sai số khi lịch ẩn

**Mệnh đề.** Với quy tắc (1), trên mọi tiền tố n,

    ‖∑_{i≤n}e_i‖₂² ≤ 2∑_{i≤n,j} b_ij + (3‖B‖₂ Γ_n + η_n)².           (3)

**Chứng minh.** Giữ nguyên các hướng thực v_0,…,v_{n−1}. Chỉ trong phân tích đặt v_n=S=∑_{i≤n} e_i. Gọi Δ_s=v_s−v_{s−1} và Q=∑_{s≤n}‖Δ_s‖². Tách từng tích ⟨e_i,v_n⟩ thành ba phần

    ⟨e_i,v_{i−1}⟩ + ⟨e_i,v_{τ_i}−v_{i−1}⟩ + ⟨e_i,v_n−v_{τ_i}⟩.

Phần đầu không dương. Cộng phần cuối được ∑_s⟨R_{s−1},Δ_s⟩ trong đó R_{s−1}=∑_{i:τ_i<s}e_i là đúng tổng nhãn đã thấy trước lượt s. Với phần giữa dùng b_ij nhân (2) cho chuỗi x_k=v_{i−1+k,j}−v_{i−1,j} kết thúc ở τ_i. Hệ số của Δ_{s,j} trong phần tuyến tính là

    ∑_{i:i≤s≤τ_i} b_ij (v_{s−1,j}−v_{i−1,j})
        / √(1+∑_{l=i}^{s−1}Δ_{l,j}²+(v_{s−1,j}−v_{i−1,j})²).

Hạng i=s bằng 0. Các i còn lại chính xác là các nhãn cũ chưa về ở s. Mẫu số khớp (1) do có cả gia số vừa tính. Cộng với phần cuối được ∑_s⟨v_{s−1}−ρ_{s−1},Δ_s⟩, chặn trên bởi (‖S‖²−Q)/2+η_n√Q. Không dùng v_n giả định trong bất cứ hệ số dự đoán nào.

Với phần căn, cho Q_j=∑_s Δ_{s,j}². Nếu Q_j>0 dùng phân phối p_s=Δ_{s,j}²/Q_j trong định nghĩa Γ_n, còn Q_j=0 thì phần tương ứng bằng 0. Suy ra

    ∑_{i,j} b_ij √(∑_{s∈I_i}Δ_{s,j}²) ≤ Γ_n ∑_j B_j√Q_j ≤ Γ_n ‖B‖₂√Q.

Tổng vế trái ban đầu là ‖S‖². Chuyển vế được

    (‖S‖²+Q)/2 ≤ ∑ b_ij + (3 Γ_n ‖B‖₂ + η_n)√Q.

Hoàn bình phương cho (3). Đây là cận xác định, không cần trao đổi kỳ vọng với cực đại hoặc giả thiết thời điểm ngừng chờ độc lập. Chọn p đều cho Γ_n≥√n, nên nếu mỗi dư nghiệm bị chặn bởi hằng, vế phải (3) là O_B(Γ_n²) với số chiều cố định. Bất cứ phân phối trên tiền tố cũng mở rộng bằng 0 nên Γ_n không giảm theo n.

**Phạm vi.** Chỉ dùng được khi thông tin đã về không biến mất, có chỉ số gốc và nhìn thấy toàn bộ vector. Không suy ra kết quả cho đồ thị không bắc cầu, phản hồi bandit hoặc giới hạn cứng số nhãn có thể lưu.

## 5. Ghép với ngân sách ở mọi tiền tố

Tại t sau khi chọn bước thật, đặt x=(bước của K chuyên gia, bước của người học). Tập vector gồm F(z)=(g_z(x),ℓ_z(x)) cho các z thực và vector 0. Tập này compact vì ảnh hằng ngoài [0,max x]. Với mục tiêu tuyến tính chỉ cần xét 0 nhân tạo và các z trong {0,x_j/2,x_j}. Khi cực đại là 0 nhân tạo mọi tọa độ bằng 0. Có thể chọn b_t=(2x,x) và ‖B‖₂=m√(5(K+1)). Đặt ε_n=max_{r≤n}‖∑_{i≤r}e_i‖∞. Theo (3), ε_n=O_{m,K}(Γ_n). Ngoài ra ω_n=1 cộng đỉnh số nhãn cũ còn treo ≤Γ_n do chọn p tập trung ở điểm đó.

Áp dụng [bổ đề chuyển GD9, mục 4](../09/THEORY.md#4-bổ-đề-chuyển-sang-ngân-sách-cứng) với vector đã chọn. Kiểm tra các điều kiện thay thế sau đây.

1. Cùng một z hoặc vector 0 cho mọi tọa độ trong một lượt, nên bảo toàn Jensen cho trộn bước, chặn phí bởi bước và Lipschitz. Các hướng v ở đây không phải biến vô hướng của bộ điều khiển ngân sách.
2. Sổ ảo của chuyên gia cập nhật bằng hại dự đoán và cắt trên ở h. Công thức cực tiểu các tổng hậu tố cho đáy không thấp hơn −2ε_n. Độ chênh dương giữa tổng phí người học gồm dự phòng và tổng hại dự đoán ≤ε_n+m(ω_n−1).
3. Đề xuất chỉ được chi nếu còn đủ tiền sau khi khóa đúng các bước chưa về. Nếu thiếu, áp dụng đợt co GD9 với bước ≤1/2. Nhãn mới về chỉ có thể giảm phí đã khóa, nên tiền khả dụng đầu lượt ≥1. Không dùng η hoặc Γ để cấp tiền.

Bổ đề GD9 cho R_n≤O_{m,K}(min(n,h+√n+ω_n+ε_n)), thu được phát biểu. Về chiều dưới, [GD9, mục 5](../09/THEORY.md#5-hai-cận-dưới-cho-cùng-lịch) cho Γ_n/π bằng dấu Gaussian và thành phần min(h,n) bằng trò chơi hai nhánh. Cả hai đối chứng dùng được khi không công bố lịch. Kết hợp cho hệ số 1/2000 đã nêu. Đây là chứng minh ghép. Nếu bổ đề chuyển hoặc cận dưới theo h của GD9 có lỗi thì kết luận đầy đủ phải sửa. Bổ đề (3) không phụ thuộc vào chúng.

**Hệ quả độc lập.** Với K chuyên gia có lợi ích trong [0,1], bỏ sổ và chạy Hedge với lợi ích dự đoán. Sau mỗi lượt đưa vector dự đoán đó cho Hedge, quyết định của lượt hiện tại do Hedge tạo từ các dự đoán cũ. Kiểm soát riêng tổng lợi ích người học bằng cách **thêm tọa độ thứ K+1** là lợi ích của hỗn hợp hiện tại vào tập vector ngay từ đầu, rồi cực đại hóa trên tập mở rộng. Khi đó tổng chênh giữa regret thật và regret trên dự đoán ≤2ε_n. Hedge có cận √(n log K/2) khi biết n bằng bổ đề Hoeffding với tốc độ √(8 log K/n), hoặc dùng chia đôi chân trời. Do vậy có cận O(√K Γ_n) với K≥2, đủ để khớp bậc khi K cố định. Trong trường hợp này có thể thay Hedge bằng thuật toán regret chuẩn bất kỳ có cận O_K(√n).

## 6. Giá của việc không biết lịch ở hệ số hữu hạn

Xét riêng trò chơi con a∈[0,1], y∈{0,1}, mất mát |a−y|, hai chuyên gia 0 và 1. Mọi hành động hợp lệ với h=0. Gọi V*(d) là giá minimax khi biết lịch trong trò chơi con. Xét

    P_T = inf_A max_{d,y} R_T(A,d,y)/V*(d),

với A dùng chung các quyết định cho các lịch sử công khai giống nhau. Do mất mát tuyến tính theo a, ngẫu nhiên hóa không cải thiện giá trị trước các chuỗi cố định. Người học không có thông tin phụ ngoài các sự kiện trả nhãn. Cận này không phải tỷ số với giá của trò chơi đầy đủ.

**Kết quả kiểm tra được bằng số hữu tỉ.** P₄=7/6. Chuẩn hóa mọi lịch bằng d_i≤T−i+1, vì các nhãn về sau T không phân biệt được. Có 24 lịch và 16 chuỗi nhãn ở T=4. Lịch sử ở t là danh sách theo i<t của (i+d_i,y_i) nếu đã thấy, hoặc ô trống. Biến a_h cho mỗi lịch sử h nằm trong [0,1]. Với c_y=max(0,2∑y_i−T) và giá mục tiêu r, đặt

    c_y + ∑_t (1−2y_t)a_{h_t} ≤ r p_d.

Giải từng lịch với p_d=1 lấy giá V*(d). Giải chung với p_d=V*(d) lấy P_T. Với trọng số u_{d,y}≥0 và ∑u p_d=1, cận dưới đối ngẫu là

    ∑ u c_y + ∑_h min(0, ∑_{d,y,t:h_t=h} u_{d,y}(1−2y_t)).

[Chứng chỉ](results/exact4.json) gồm cả hành động và trọng số cho 25 bài toán. Chạy `python rational.py` để kiểm tra từng bất đẳng thức bằng phân số, không gọi bộ giải. [Mã](rational.py) dùng thứ tự từ điển của lịch và nhãn, lịch sử đánh số theo lần xuất hiện đầu. Các giá riêng thuộc {3/4,1,5/4,3/2,2}. Hai chứng chỉ chung khớp tại 7/6. Mốc T=5 chỉ kiểm tra số thực.

**Kéo dài tới 4b lượt.** Thay lượt i bằng khối b lượt. Toàn bộ nhãn khối i chỉ tới ngay trước đầu khối i+d_i, hoặc sau chân trời. Không có phản hồi giữa khối. Với y hằng trong từng khối, mọi chính sách có thể thu về chính sách bốn lượt bằng cách lấy trung bình hành động trong khối. Regret chia b được giữ nguyên. Điều này cho cả chiều dưới khi biết lịch và chiều dưới khi không biết lịch.

Ngược lại, trên lịch khối đã biết, để xử lý chuỗi nhãn tùy ý, lấy tỷ lệ nhãn 1 trong mỗi khối làm xác suất chọn một nhãn đại diện nhị phân độc lập khi khối đó về. Dùng cùng hành động của chiến lược bốn lượt cho cả khối hiện tại. Lợi ích người học tính theo nhãn đại diện có kỳ vọng bằng lợi ích bình quân thật vì hành động chưa thấy nhãn khối hiện tại. Mất mát tốt nhất của hai chuyên gia là cực tiểu của hai hàm tuyến tính nên kỳ vọng mất mát tốt nhất trên đại diện ≤ mất mát tốt nhất trên các tỷ lệ. Do đó giá biết lịch chính xác bằng bV*(d). Lấy kỳ vọng hành động cũng cho chính sách xác định. Suy ra P_{4b}≥7/6 trên họ mọi lịch độ dài 4b. Không suy ra P_{4b}=7/6. Khác biệt hệ số này tương thích với cùng bậc minimax.

## 7. Các điểm cần thẩm định thêm

- Cận chính giữ m,K cố định, không nói tối ưu phụ thuộc K. Cận (3) có thể lớn hơn cận hiển nhiên trên mẫu ngắn.
- Không sử dụng lịch hậu nghiệm khi chọn hành động. Mã mô phỏng dùng mảng d để tạo hàng đợi sự kiện và để kiểm toán sau chạy.
- Khi độ trễ tiết lộ nhãn, không được diễn giải giá của trò chơi đối kháng như lợi thế dự báo kỳ vọng trên dữ liệu đó.
- P₄ là nghiệm tối ưu của LP riêng, không phải tỷ số thực nghiệm hay bảo đảm 7/6 cho controller.py.
