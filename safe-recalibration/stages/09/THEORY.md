# GD9 · Giá của một lịch trả nhãn cụ thể

Bản chứng minh đề xuất ngày 28/12/2026. Các kết quả ở đây cần phản biện độc lập. Mục 2 và phần Gaussian ở mục 5 chuyên biệt hóa ý tưởng đồ thị phản hồi của Gatmiry & Schneider, COLT 2024. Xem [đối chiếu](REVIEW.md) và [mô hình GD8](../08/THEORY.md).

## 1. Trò chơi và hai phát biểu

Chuẩn hóa tiền theo β > 0, h = H/β ≥ 0, m = M/β. Ở lượt t có đoạn hành động [0,D_t] theo hướng đã công bố, D_t ≤ m. Mỗi bước a ứng với điều chỉnh aβ. Giá trị z_t bằng sai số có dấu của dự báo nền theo hướng điều chỉnh, chia β. Lợi ích và chi phí là

    g_t(a) = |z_t| − |z_t−a|,             ℓ_t(a) = [−g_t(a)]₊ ∈ [0,a].

g lõm, ℓ lồi, cả hai 1-Lipschitz. Nhãn đầy đủ ngoại sinh i đến trước quyết định i+d_i, d_i nguyên ≥1. Có K ≥ 2 chính sách nhân quả công bố bước e_tk trước quyết định. Tại thời điểm n, sổ riêng mỗi chính sách được phát lại theo thứ tự phát hành từ c₀=0 với c_i=min(h,c_{i−1}+1−q_i). Phí q_i bằng ℓ_i(e_ik) nếu đã về và e_ik nếu còn chờ. Mọi số dư phải không âm, kể cả khi thêm bước hiện tại. Thay một dự phòng bằng chi phí thật chỉ tăng số dư. Chính sách so sánh tốt nhất là một chính sách cố định trong K chính sách chạy từ đầu.

Người học không bị trần tích lũy h. Bắt buộc ∑_{i≤n} ℓ_i(a_i) ≤ n với mọi n trên mọi đường đi. Thuật toán còn bảo đảm điều này khi thay từng phí chưa biết bằng toàn bộ bước. Đặt R_T = max_k ∑_{t≤T} (g_t(e_tk)−g_t(a_t)). Regret theo đơn vị gốc là βR_T. Cận dưới cho phép người học chỉ chịu ràng buộc thật, không nhận tín hiệu phụ về nhãn. Khi dùng thang bp với nhãn và dự báo trong [0,10000], giả sử mβ ≤ 10000. Trong thực nghiệm D thô có thể lớn hơn m, nhưng tất cả bước đã cắt ≤ m, nên có thể thu đoạn về min(D,m).

**A. Lịch đã biết.** Cố định T,d và cho người học biết trước d. Gọi V_d là inf trên người học hợp lệ của sup kỳ vọng βR_T trên chuỗi nhãn, đề xuất và bộ chính sách hợp lệ. Với m ≥ 11 và K cố định,

    I_i = [i,min(T,i+d_i−1)] ∩ ℤ,         Γ(d) = max_{p∈Δ_T} ∑_i √p(I_i),
    V_d = Θ_{m,K}( β min{T, h + Γ(d)} ).

Đây là bậc độ lớn cho từng lịch, không cho giá trị chính xác. Cận dưới dùng đầu vào ngẫu nhiên ấn định trước nên áp dụng cho cả thuật toán ngẫu nhiên. Cận trên theo từng đường đi, dùng được với m ≥ 1.

**B. Lịch chưa biết.** Chỉ cần quan sát các sự kiện nhãn tới. Với D'_i = |I_i|−1, luôn có

    C(d) = min_{U⊆[T]} ( |U| + √(T + ∑_{i∉U} D'_i) ),
    βR_T ≤ O_{m,K}( β min{T, h + C(d)} ).

Tập U dùng để đánh giá sau khi chạy. B không khẳng định đạt Γ. Các hằng số không tối ưu theo K,m và rất lớn ở cỡ mẫu thực tế.

## 2. Từ lịch tới phủ bằng chuỗi

Chuỗi C gồm các khoảng I_i đôi một rời nhau. Phân bổ α_Ci ≥ 0, bằng 0 ngoài C, ∑_C α_Ci = 1. Ta có

    Γ = min_α ∑_C ‖α_C‖₂.

Chiều ≤ do Cauchy trên mỗi chuỗi và ∑_{i∈C} p(I_i) ≤ 1. Với p tối ưu, μ_i=√p(I_i)>0. Nếu một khoảng có khối lượng 0 thì trộn thêm ε khối lượng tại điểm trong khoảng đó được ít nhất √ε, các số hạng cũ mất O(ε). Đạo hàm theo hướng từ p tới điểm j cho L_j=∑_{i:j∈I_i} 1/μ_i ≤ ∑_i μ_i=Γ. Tại mỗi j tổng độ dài màu r_i=1/(Γμ_i) của các khoảng chứa j vì thế ≤1.

Duyệt theo đầu trái. Gán mỗi I_i một tập màu độ dài r_i trong [0,1] chưa dùng bởi các khoảng trước còn hoạt động tại i. Các khoảng đó cùng chứa i nên luôn đủ chỗ. Chia [0,1] thành các mảnh màu hữu hạn có cùng danh sách khoảng. Mỗi mảnh rộng δ sinh chuỗi C và hàng α_Ci=δ/r_i trên C. Chuẩn hàng ≤ δΓ vì ∑_{i∈C} μ_i² ≤ 1. Cộng lại cho chiều ngược. Các hàng trùng chuỗi có thể gộp bằng bất đẳng thức tam giác. Với p gần tối ưu, thay Γ trong r_i bằng max_j L_j. Mọi p khả thi cho cận dưới, mọi phủ khả thi cho cận trên. Mã tính với dấu phẩy động, không chứng nhận bằng số học khoảng.

Gọi b_t số nhãn cũ đang chờ, ω = 1 + max_t b_t. Chọn p tập trung ở một điểm hoặc đều cho Γ ≥ max(ω,√T). Luôn có Γ ≤ T.

## 3. Dự đoán vector trung gian

Sau khi chọn a_t nhưng trước khi biết nhãn, đặt x=(e_t1,…,e_tK,a_t), F_t(z)=(g_z(x),ℓ_z(x)) theo từng tọa độ. Dùng bao lồi các F_t(z) và vector 0. Đường kính Euclid ≤ D₀=m√(5(K+1)). Để cực đại hóa tích vô hướng với R, chỉ cần 0 nhân tạo và các z bằng 0, x_j/2, x_j do hàm tuyến tính từng khúc và hằng bên ngoài. Mọi vector trong bao lồi giữ tính chất Jensen của lợi ích và chi phí khi a=w·e, tính Lipschitz theo bước và 0≤ℓ̂(a)≤a. Cần dùng cùng hỗn hợp cho mọi tọa độ trong một lượt.

**Biết lịch.** Duy trì R_C = ∑_{i<t} α_Ci(F_i−F̂_Ci) cho mỗi chuỗi dùng ở t. Các nhãn liên quan đều đã về do khoảng rời nhau. Chọn F̂_Ct cực đại hóa R_C·F, rồi F̂_t=∑_C α_Ct F̂_Ct. Với F_t thật, R_C·(F_t−F̂_Ct)≤0. Bình phương chuẩn tăng tối đa D₀²α_Ct². Bất đẳng thức tam giác cho

    ε = max_{n≤T} ‖∑_{t≤n}(F_t−F̂_t)‖∞ ≤ D₀ ∑_C ‖α_C‖₂.

Dùng phủ tối ưu được D₀Γ. Các lựa chọn F̂ chỉ điều khiển học. Không dùng chúng để hoàn tiền.

**Chưa biết lịch.** Tại đầu t ghi nhận nhãn vừa về, cộng sai số vector vào R nếu trước đó chưa hết hạn. Đếm q_t nhãn cũ chưa về và chưa bị loại. Tăng W_t=W_{t−1}+1+q_t từ W₀=0. Loại vĩnh viễn khỏi cập nhật R các i còn treo với t−i>2√W_t. Dùng một dự đoán cực đại hóa R·F. Phần kế toán và các chính sách vẫn nhận nhãn thật dù đã bị loại khỏi R.

Gọi J là các chỉ số hết hạn đến T. Xét tổng sai số trên một tiền tố chỉ giữ i ngoài J. Trong khai triển bình phương, ở lượt t được giữ, các chỉ số trước đã về có tổng đúng bằng R vì nhãn đã về không thể bị loại sau đó. Tổng tích chéo tương ứng không dương. Còn tối đa q_t chỉ số trước chưa về, mỗi tích ≤D₀². Suy ra ε ≤ D₀(√(2W_T)+|J|) sau khi thêm lại các chỉ số bị loại. Mỗi nhãn hết hạn ở t được đếm đúng t−i lần. Phân bổ mỗi lần đếm ở s trọng số 1/(2√W_s) cho nó cho tổng lớn hơn 1. Vậy

    |J| ≤ ∑_t q_t/(2√W_t) ≤ ∑_t (√W_t−√W_{t−1}) = √W_T.

Mỗi nhãn được đếm tối đa D'_i lần và tối đa 2√W_T+1 lần, vì chỉ lần đếm cuối có thể vượt ngưỡng. Do đó với mọi U,

    W_T ≤ T + ∑_{i∉U} D'_i + 3|U|√W_T,        √W_T ≤ 3C(d).

Cuối cùng q_t tăng tối đa 1 mỗi lượt, nên q_t(q_t+1)/2 ≤ W_t. Từ b_t ≤ q_t+|J| suy ra ω ≤ 1+(1+√2)√W_T. Cả ε và ω vì thế đều được kiểm soát, kể cả nếu nhãn còn treo sau T.

## 4. Bổ đề chuyển sang ngân sách cứng

Mọi đại lượng trong mục này đã chia β. Dùng các dự đoán F̂ của mục 3. Gọi X_n, U_n, P_n là tổng lợi ích dự đoán của từng chuyên gia, tổng lợi ích và tổng hại dự đoán của người học. Số dư ảo c_n của chuyên gia bắt đầu từ 0 và cập nhật bằng c_n=min(h,c_{n−1}+1−ℓ̂_n^E) theo tọa độ. Có thể âm. Khai triển đệ quy được cực tiểu giữa tổng tăng từ đầu và h cộng từng tổng tăng trên hậu tố, kể cả hậu tố rỗng. Mỗi tổng sai khác so với sổ đã quyết toán ≤2ε. Vì sổ thật không âm, −2ε ≤ c_n ≤ h.

Tại đầu lượt t, n=t−1. Q_n^(t) là tổng phí người học từ đầu, tính theo nhãn thật đã nhận và dự phòng đủ các khoản chưa về. Đặt

    O_t = max(0, max_{s≤t}(Q_{s−1}^(s) − P_{s−1})) ≤ ε + m(ω−1),
    b*_t = max(0, max_{j≤n,k}(−c_jk)) ≤ 2ε,      λ = 4m,
    L_t = max(1,⌈4(h+b*_t)⌉),       A_t = max(2λ max(h,b*_t), √t),
    B_t = m + O_t + L_t + b*_t + A_t/λ.

Tại t=T+1 giữ O_T và dùng √T, cập nhật các thành phần còn lại theo c_T. Cả A,B đều không giảm. Không cần biết ε hoặc ω. Cực đại hóa trên đơn hình w và v∈[0,1]

    Ψ_n^t = w·X_n − U_n + λv(P_n−n+w·c_n) − λ(1−v)B_t
            − A_t(KL(w‖đều)+v²/2),               F*_n = max Ψ_n^{n+1}.

Mọi giá trị tại điểm cố định giảm yếu khi tăng tham số. Với v cho trước, w là softmax của (X_n+λv c_n)/A_t. Dùng đạo hàm theo v và chia đôi như GD8. Khoảng hụt tại cực đại so với điểm khác ít nhất A_t N²/4 với N²=‖Δw‖₁²+|Δv|². Thật vậy, điều kiện bậc nhất và Pinsker cho A_t N²/2, tích chéo mất tối đa λ max(h,b*_t)N²/2. Dùng độ hụt ở trạng thái n với tham số t.

**Hành động.** Đề xuất u_t=w·e_t. Nếu không trong đợt co và u_t ≤ t−Q_n^(t), chọn a_t=u_t. Nếu thiếu tiền thì khởi động đợt co. Trong đợt chọn min(u_t,1/2). Tiền khả dụng ít nhất 1 theo quy nạp vì quyết toán chỉ giảm phí. Do đó tổng phí gồm dự phòng luôn ≤ t, suy ra an toàn thật trên mọi tiền tố. Mã cho phép dung sai số học 10⁻¹⁰ ở điều kiện vào và ra, đồng thời chặn theo tiền còn lại.

**Lượt thường.** Cố định tham số t. Đặt f=1+c_n−c_t=max(ℓ̂_t^E,1+c_n−h) theo tọa độ, nên 0≤f≤m. Gia số của Ψ tại cùng điểm là

    I(w,v)=w·ĝ_t^E − ĝ_t(a_t) + λv(ℓ̂_t(a_t)−w·f).

Tại cực đại cũ I≤0 do Jensen. Khi thay w,v, giữ dữ liệu và hành động đã chọn cố định, I có hằng Lipschitz ≤ G=m(1+2λ) theo N. Vậy F*_t−F*_n ≤ max_{x≥0}(Gx−A_t x²/4)=G²/A_t. Chỉ cần độ hụt cũ, kể cả nếu c_t âm sâu hơn c_n.

**Đợt co.** Bắt đầu ở r+1. Kết thúc sau k bước đầu tiên sao cho

    max_j { ∑_{i=r+1}^{r+k}|e_ij−a_i| + λ(∑_{i=r+1}^{r+k}a_i + h−c_rj−k) } ≤ 0.

Vế trái ≤ mk+λ(h+b*_{r+1}−k/2) nên dừng chậm nhất ở L_{r+1} nếu còn đủ lượt. Gọi e=r+k là cuối đợt. Khi bắt đầu thiếu tiền, r−P_r < m+O_{r+1}. Vì P không giảm, e−P_e < m+O_{e+1}+k. Suy ra với mọi w, đạo hàm theo v ở 1 của Ψ_e^{e+1} không âm do c_e≥−b*_{e+1}, L_{e+1}≥k. Cực đại cuối có v=1. Đánh giá cùng cực đại này ở hai đầu và dùng tính đơn điệu tham số. Chênh lợi ích bị chặn bởi tổng khoảng cách bước, P_e−P_r ≤ ∑a_i và c_e ≤ h. Suy ra F*_e−F*_r không vượt biểu thức dừng, tức ≤0.

**Kết luận.** F*_0≤0. Tại biên cuối cùng không nằm giữa một đợt, thử v=0 và w đặt trọn vào từng chuyên gia. Cộng các gia số, dùng ∑1/√t ≤2√T. Đổi từ lợi ích ảo sang thật tại biên tốn ≤2ε. Đuôi đợt chưa xong tốn tối đa m(L_{T+1}−1) do Lipschitz. Kết quả là

    R_T ≤ min{ mT, λB_{T+1} + A_{T+1} log K + 2G²√T + m(L_{T+1}−1) + 2ε }.

Mã kiểm tra bằng hệ số 4 bảo thủ thay cho 2. Cận là O_{m,K}(min{T,h+√T+ω+ε}). Thế mục 3 vào cho hai cận trên. Đặc biệt, một bộ điều khiển giữ sổ chung, mỗi chuỗi chỉ quản lý sai số vector.

## 5. Hai cận dưới cho cùng lịch

**Thành phần quan sát.** Dùng D_t=1, hai chuyên gia 0 và 1 (nhân bản nếu K>2). Cả hai luôn hợp lệ. Cho p tối ưu như mục 2, G_j chuẩn tắc độc lập, Z=∑√p_j G_j. Đặt σ_i là dấu của ∑_{j∈I_i}√p_j G_j, z_i=(1+σ_i)/2. Tất cả dấu đã thấy trước i chỉ phụ thuộc tọa độ j<i, vì thế dấu hiện tại công bằng có điều kiện. Lợi ích là σ_i a, người học có kỳ vọng 0. Cực đại của hai chuyên gia có kỳ vọng

    E|∑σ_i|/2 ≥ E[(∑σ_i) sign(Z)]/2 = ∑ arcsin(μ_i)/π ≥ Γ/π.

Hai hình chiếu Gaussian có tương quan μ_i, tức góc arccos μ_i. Do đối xứng quay xác suất trái dấu là góc chia π, cho đẳng thức trên. Đây là cách chứng minh cho khoảng thời gian, kế thừa ý tưởng dùng nhiễu chung trong [1].

**Thành phần số dư.** Mở rộng [GD7, D2](../07/PROOF.md) sang lịch tùy ý. Đặt x=min(h,T), N=⌊x/3⌋. Khi N>0 dùng D_t=11. Khối đầu N nhãn 0. Khối giữa N nhãn bằng 0 với xác suất p₁=6/17 và 11 trong trường hợp còn lại. Đồng xu công bằng chọn khối cuối N nhãn toàn 0 (nhánh 0) hoặc mỗi nhãn 0 với xác suất p₂=3/11 và 11 nếu khác (nhánh 1). Độc lập có điều kiện theo nhánh. Đuôi còn lại toàn 0. Hai chuyên gia chỉ hoạt động lần lượt ở khối giữa và cuối, yêu cầu m₁=17/3, m₂=11, chặn theo tiền khả dụng có dự phòng. Trước 3N không mất tiền do tràn vì h≥3N.

Trong khối hoạt động ngẫu nhiên, tỷ lệ lợi ích kỳ vọng trên chi phí kỳ vọng là r_j=1/p_j−2, bằng 5/6 và 5/3. Ta có m_j p_j=j+1. Gọi X_i chỉ báo nhãn 0 trong khối, S_k tổng đến k, a'_i bước chuyên gia. Tại lần cắt cuối k, đã trả hoặc khóa hết jN+k, kể cả hành động hiện tại. Tối đa ω bước còn chờ nên tổng đã quyết toán theo nhãn thật đến k ít nhất jN+k−m_j ω. Sau k không bị cắt. Vậy

    ∑ X_i(m_j−a'_i) ≤ m_j(S_k−p_j k) + j(k−N) + m_j ω.

Nếu không cắt thì vế trái bằng 0. Chặn sai số bởi cực đại tuyệt đối trên toàn khối rồi dùng Doob L² tới N, không cần k là thời điểm dừng. Do a'_i được chọn trước X_i, nhân kỳ vọng vế trái với r_j cho phần lợi ích mất kỳ vọng, chặn bởi Δ_j=r_j m_j(2√(N p_j(1−p_j))+ω).

Gọi I là hại kỳ vọng của người học ở khối giữa, giống nhau ở hai nhánh. Ở nhánh 0 so với chuyên gia đầu, regret kỳ vọng ≥5N/3−5I/6−Δ₁. Ở nhánh 1 so với chuyên gia sau, ngân sách tại 3N cho hại kỳ vọng khối cuối ≤3N−I, nên regret kỳ vọng ≥5N−Δ₂−5I/6−(5/3)(3N−I)=5I/6−Δ₂. Các lượt nhãn 0 ngoài khối chỉ có thể làm người học thiệt hơn. Trung bình cho

    V_d/β ≥ 5N/6−(Δ₁+Δ₂)/2 ≥ 5N/6−11√N−12ω.

Nếu x<12288 thì x≤111Γ. Nếu x≥12288, N≥4096 và x≤4N. Khi ω>N/100 thì x≤400Γ. Trong các trường hợp này dùng Γ/π. Còn lại 11/√N+12ω/N<1/3, được V_d/β≥N/2≥x/8. Lấy max với Γ/π cho cận dưới chung (x+Γ)/2000, đủ cho A. Không tuyên bố chiều dưới theo h khi 1≤m<11.

## 6. Hai phép thử phân biệt các cận

**Cùng tổng thời gian chờ.** T=n². Lịch A có n nhãn đầu trễ T, còn lại trễ 1. Lịch B trễ n+1 toàn bộ. Cùng S=∑D'_i=nT−n(n+1)/2. A có Γ=n+√(T−n), đạt bằng p đều trên T−n điểm cuối. B có Γ bậc √(Tn) do p đều cho chiều dưới và mỗi điểm thuộc tối đa n+1 khoảng cho chiều trên qua Cauchy. Chọn h=0 để thấy khác bậc minimax. Với T=256, xem [bảng số](results/pairs.csv).

**Khoảng cách giữa B và A về bảo đảm.** Với n≥2, T=n⁶, chia n² khối dài n⁴. Trong mỗi khối n² lượt đầu chờ đến ngay sau cuối khối, các lượt khác trễ 1. Nhóm lượt trễ ở khối b đóng góp ≤n²√p(khối b). Cộng các khối ≤n³. Các khoảng đơn đóng góp ≤√T=n³. Vậy n³≤Γ≤2n³. Có n⁴ lượt trễ, mỗi lượt D'_i≥n⁴−n². Nếu loại ít nhất n⁴/2 thì riêng phí loại đã bậc n⁴. Nếu loại ít hơn, căn tổng chờ còn lại cũng ít nhất bậc n⁴. Loại hết cho chiều trên. Do đó C/Γ=Θ(n)=Θ(T^{1/6}). [Bảng giải tích](results/gap.csv) tính C bằng cách sắp độ dài chờ và thử các biên nhóm bằng nhau vì mục tiêu lõm trong từng nhóm. Đây là khoảng cách giữa hai biểu thức cận, không chứng minh bất khả thi khi chưa biết lịch.

**Kiểm tra LP.** Với trò chơi hai chuyên gia 0,1 và nhãn nhị phân, giá trị thuộc [Γ/π,Γ/2]. Chiều trên riêng cho trò chơi con dùng mỗi chuỗi một chiến lược với trọng số α_i. Chiến lược giữ thế năng là trung bình của |s+∑ α_j ξ_j|/2 trên các dấu tương lai độc lập công bằng, s là tổng dấu có trọng số đã biết. Tại lượt i hai giá trị tiếp theo V₊,V₋ chênh tối đa α_i. Chọn a_i=1/2+(V₊−V₋)/(2α_i) cho α_i>0 để triệt độ lệch khỏi trung bình. Thế năng đầu ≤‖α‖₂/2. Trộn hành động theo α_Ci và cộng regret so với cùng chuyên gia tốt nhất cho chiều trên. Đây là kiểm tra con, không xác minh phần sổ hoặc hệ số h.
