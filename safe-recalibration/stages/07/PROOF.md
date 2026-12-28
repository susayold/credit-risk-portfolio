# Giai đoạn 7 • Cận minimax và co bước theo số dư

Bản chứng minh làm việc, 28/12/2026. Chưa qua phản biện độc lập. Phần C dùng ý tưởng hàm thế kết hợp của Braverman, Liu, Mao, Schneider và Xue (2026), arXiv:2610.11074v1, công thức (8), Bổ đề 4.1–4.3, 5.2. Xem REDUCTIONS.md để tách phần đã có và phần điều chỉnh.

## A. Trò chơi và phát biểu

Giữ định nghĩa của GD6.md. T nguyên dương, độ trễ nguyên d≥1, trần số dư H≥0 và β>0 biết trước. Đơn vị dưới đây là β, h=H/β, m=M/β, δ=min(d,T). Mọi độ lớn và sai số trong chứng minh được chia cho β. K≥2 và m≥11 là hằng số, M≤10.000 bp. Với b dự báo nền, s hướng ±1, z=s(y−b)/β, chọn 0≤a≤D/β≤m. Dự báo b+sβa luôn trong miền. Lợi ích g(a)=|z|−|a−z| và hại l(a)=max(0,−g(a)). Ta có g lõm, l lồi, 0≤l(a)≤a, |g(a)|≤m, |g(a)−g(a')|≤m. Phí hại chỉ cộng phần làm tệ hơn. Mỗi y_t được biết trước khi chọn ở t+d. Không có phản hồi về nhãn tương lai trong các ví dụ khó. Chuỗi ngoại sinh cố định, không thay đổi do hành động.

K chính sách được công bố trước, mô phỏng được, cùng miền hành động tại mỗi lượt. Tại mốc n, phí q_i(n) của quyết định i≤n bằng l_i nếu i≤n−d, bằng a_i nếu còn chờ. Mỗi chuyên gia phải có sổ c_0=0, c_i=min(h,c_{i−1}+1−q_i(n)) luôn không âm khi tính lại theo từng mốc n. Người học chỉ cần tổng hại thật đến n không vượt n cho mọi n trên mọi đường đi. Thuật toán ở đây thỏa cả điều kiện mạnh hơn ∑q_i(n)≤n. Người học không chịu trần h. Khi d>T, quy ước δ=T không đổi tập nhãn thấy trước mỗi quyết định.

Gọi V là inf trên thuật toán an toàn biết tập chuyên gia, sup trên các tập hợp lệ và chuỗi đầu vào của kỳ vọng tổng sai số thuật toán trừ tổng sai số của chuyên gia cố định tốt nhất chạy từ đầu, tính lại theo bp. Với θ=min(T,h+√(δT)), ta có

    β θ / 1000 ≤ V ≤ C(m,K) β θ.

C chỉ phụ thuộc m và K. Đây là kết quả về bậc đồng đều theo h,d,T. Không khẳng định tối ưu hệ số, tối ưu theo số chuyên gia, hoặc cận dưới cho từng tập chuyên gia cụ thể. Nếu m≤1, h không còn cần thiết. Chưa giải quyết toàn bộ 1<m<11. Cận trên bên dưới dùng được với mọi m≥1 chặn trên bước của các chuyên gia.

## B. Quy tắc online và tính khả thi

Dùng chỉ số bắt đầu ở 1. Ký hiệu e_t là vector bước của chuyên gia. Viết g_t^E và l_t^E cho hai vector lợi ích và hại. Trong phân tích, tính sổ sau khi mọi nhãn đã biết, c_0=0, c_t=min(h,c_{t−1}+1−l_t^E) theo từng tọa độ. Do phí khi quyết toán chỉ giảm và phép cập nhật đơn điệu, c_t∈[0,h]^K. Đặt

    f_t = 1 + c_{t−1} − c_t = max(l_t^E, 1+c_{t−1}−h).
    l_t^E ≤ f_t ≤ m,  ∑_{j=s+1}^{s+k} f_j = k + c_s − c_{s+k} ≥ k−h.

Mọi bất đẳng thức vector hiểu theo tọa độ. f là chi phí giả định kể cả phần ngân sách bị bỏ do tràn trần. Thuật toán chỉ tính các biến sau đến thời điểm k=max(0,t−δ) tại lượt t.

    X_k = ∑_{i≤k} g_i^E,   U_k = ∑_{i≤k} g_i(a_i),   P_k = ∑_{i≤k} l_i(a_i)
    λ=4m, L=max(1,ceil(4h)), A=max(2λh,√(δT)), B=mδ+L+A/λ.
    Φ_k(w,v)=w·X_k−U_k+λv(B+P_k−k+w·c_k)−A KL(w||đều)−A v²/2.

w thuộc đơn hình, v∈[0,1], KL là phân kỳ tương đối với phân phối đều dùng log tự nhiên. B chỉ là hằng số dịch trong hàm thế. Không cấp thêm ngân sách thật. Gọi p_k=(w_k,v_k) là cực đại duy nhất và F_k=Φ_k(p_k).

1. Tính u_t=w_k·e_t. Tiền có thể sử dụng bây giờ là b_t^*=t−P_k−∑_{i=k+1}^{t−1} a_i. Ở đây b_t^* không phải dự báo nền.
2. Nếu ngoài đợt co và u_t>b_t^*, khởi động một đợt dài L lượt kể cả lượt này. Trong đợt, chọn a_t=min(u_t,1/2). Ngoài đợt, chọn a_t=u_t. Không khởi động chồng đợt. Nếu T kết thúc, dừng ngay.
3. Hệ số co khi u_t>0 là a_t/u_t. Thời điểm bắt đầu phụ thuộc dữ liệu và cường độ phụ thuộc u_t. Độ dài L đã cố định trước. Vẫn cập nhật chuyên gia và nhãn trong suốt đợt.

Tính khả thi theo quy nạp. Trước mỗi lượt, các khoản cũ chỉ có thể giảm khi được quyết toán. Thêm ngân sách 1 nên b_t^*≥1. Cả hai cách chọn không vượt b_t^*. Điều này chứng minh được cả ràng buộc tính phí dự phòng tại mọi mốc.

Tính p_k bằng một chiều. Với v cố định, w=softmax((X_k+λv c_k)/A). Đạo hàm theo v sau khi tối đa hóa w là λ(B+P_k−k+w·c_k)−Av, đạo hàm tiếp theo là λ² Var_w(c_k)/A−A<0 do A≥2λh. Kiểm tra hai đầu, nếu cần chia đôi. Mã dùng 48 lần chia đôi và dung sai 1e−10 cho kiểm tra kích hoạt, chặn thêm theo số dư khi sai khác ở mức làm tròn. Định lý xét số học chính xác. Thời gian cập nhật sau khi đã có e_t là O(K log(1/ε)) để đạt độ chính xác vô hướng ε, kèm bộ nhớ cho hàng đợi nhãn.

## C. Chứng minh cận trên

**C1. Độ ổn định.** Dùng chuẩn N(Δp)²=||Δw||₁²+|Δv|². Với mọi p, khai triển tại p_k, điều kiện tối ưu bậc một, Pinsker và bất đẳng thức 2ab≤a²+b² cho

    F_k−Φ_k(p) ≥ A KL(w||w_k)+A(Δv)²/2−λΔv Δw·c_k
                 ≥ (A−λh)N(Δp)²/2 ≥ A N(Δp)²/4.

Tọa độ w_k dương nhờ entropy. Đặt J_t=Φ_t−Φ_{t−1}. Ta có

    J_t(w,v)=w·g_t^E−g_t(a_t)+λv(l_t(a_t)−w·f_t).

Hàm này G-Lipschitz theo N với G=m(1+2λ), vì phần w có hệ số tối đa m(1+λ), phần v tối đa λm. Cộng hai bất đẳng thức độ cong tại t và t−1 cho hai cực đại chéo,

    (A/2) N(p_t−p_{t−1})² ≤ J_t(p_t)−J_t(p_{t−1}) ≤ G N(p_t−p_{t−1}).

Do đó N(p_t−p_k)≤2δG/A. Tại lượt ngoài đợt co, Jensen cho J_t(p_k)≤0 đồng thời ở cả hai thành phần. Suy ra

    F_t−F_{t−1} ≤ J_t(p_t) ≤ 2δG²/A.

Lưu ý p_t trong bất đẳng thức là đại lượng hậu nghiệm. Quyết định chỉ dùng p_k. Lập luận ổn định cho mọi bước, kể cả các bước đang co.

**C2. Đợt co trọn vẹn.** Giả sử bắt đầu tại lượt s+1 và kết thúc ở s+L≤T. Do thiếu tiền lúc phát lệnh, b^*_{s+1}<u_{s+1}≤m. Tối đa δ−1 khoản đang khóa, mỗi khoản có thể hoàn nhiều nhất m. Số dư thật s−P_s nhỏ hơn mδ. Sau L lượt nó không vượt mδ+L, vì thu thêm mỗi lượt 1 và phí không âm. Vậy B+P_{s+L}−(s+L)≥A/λ. Với mọi w, đạo hàm theo v ở v=1 không âm, nên v_{s+L}=1. Gọi w'=w_{s+L}.

    F_{s+L}−F_s ≤ Φ_{s+L}(w',1)−Φ_s(w',1)
                ≤ mL + λ[L/2−(L−h)] ≤ 0.

Bước giữa dùng chênh lệch lợi ích mỗi lượt ≤m trên cùng đoạn, tổng hại thực ≤L/2 và chặn dưới phí giả định cho bất kỳ w' cố định. Bước cuối dùng L≥4h, λ=4m. Không dùng điều kiện lợi ích tỷ lệ với hại cùng lượt. Đây là bước quan trọng để thay cơ chế dừng khi hết tiền.

**C3. Kết thúc.** F_0≤λB. Bỏ qua đợt cuối nếu không trọn, có không quá L−1 lượt đó. Ở mốc ngay trước đợt thiếu, hoặc tại T khi không có đợt thiếu, thế v=0 và w là vector đơn vị của từng chuyên gia. Trả tối đa m mỗi lượt còn lại. Ta được

    R_T / β ≤ λB + A log K + 2G² δT/A + m min(T,L−1).

Cũng luôn có R_T/β≤mT. Do δ≤√(δT), L≤4h+1, √(δT)≤A≤2λh+√(δT), hai cận kết hợp cho kết luận ở A. Ví dụ chọn C=m+λ(m+5)+(2λ+1)(1+log K)+2G²+4m là đủ. Hệ số này rất lỏng khi T ngắn. Ở Bondora cận tiệm cận với các hằng đầy đủ vượt cận tầm thường mT. Giá trị của kết quả nằm ở bậc tăng.

## D. Cận dưới không tiệm cận

Tất cả ví dụ đặt nền 0, hướng dương, đơn vị β. Mỗi phân phối trên đầu vào độc lập với ngẫu nhiên người học. Nếu kỳ vọng chung đạt cận dưới thì tồn tại một chuỗi cố định đạt ít nhất mức ấy theo kỳ vọng riêng của người học. Dùng hai chuyên gia và bổ sung bản sao nếu K lớn hơn 2. Các chuyên gia được định nghĩa cho mọi lịch sử bằng cách cắt yêu cầu tại D/β và số dư khả dụng của sổ có trần.

**D1. Trễ.** Lấy n=floor(T/δ) khối dài δ. Trong từng khối, D/β=1, y/β là cùng một đồng xu công bằng 0 hoặc 1, độc lập giữa các khối. Phần dư D=y=0. Không ai biết đồng xu trước khi xong khối. Hai chuyên gia chọn 0 và 1 ở phần khối, khả thi cả khi h=0. Với S tổng n dấu độc lập, regret kỳ vọng ≥δ E|S|/2. Dùng E S²=n, E S⁴≤3n² và Hölder cho E|S|≥√(n/3), nên

    V/β ≥ δ√(n/3)/2 ≥ √(δT)/(2√6).

Đây là phép đổi biến từ cận dưới dùng khối dấu trong Shamir và Szlak, A.2. Không nhận riêng phần này là mới.

**D2. Số dư.** Đặt x=min(h,T), N=floor(x/3). Khi N>0 dùng lại họ GD6 với độ lớn đề xuất 11 cố định. Nghỉ N lượt đầu với nhãn 0. Khối giữa N lượt có nhãn 0 với xác suất p_E=6/17 và 11 nếu không. Chọn nhánh cuối bằng một đồng xu công bằng. Khối cuối N lượt có nhãn luôn bằng 0 ở nhánh 0. Ở nhánh 1 nó bằng 0 với xác suất p_L=3/11 và 11 nếu không. Nhãn ngẫu nhiên độc lập có điều kiện theo nhánh. Sau 3N nhãn luôn 0. E chỉ hoạt động ở khối giữa với yêu cầu m_E=17/3 và L' chỉ ở khối cuối với m_L=11 trong cả hai nhánh. Không cắt do tràn vì h≥3N, nhưng có thể thiếu tiền do dự phòng.

Trong khối có xác suất 0 là p, mỗi hành động có hại kỳ vọng pa và lợi ích kỳ vọng (1−2p)a. Tỉ lệ r_E=5/6 và r_L=5/3. Nếu đủ tiền, lợi ích kỳ vọng lần lượt 5N/3 và 5N (L' ở nhánh 1). Với j=1,2 khối nghỉ trước đó, m_j p_j=j+1. Phần mất kỳ vọng do thiếu tiền bị chặn bởi

    Δ_j = r_j m_j (2√(N p_j(1−p_j)) + δ).

Thật vậy, gọi X_i là chỉ báo nhãn 0 và S_k tổng k chỉ báo trong khối. Tại k là lần cắt cuối, toàn bộ jN+k đồng đã trả hoặc đang khóa, còn tối đa m_j δ đồng chưa quyết toán. Sau đó không còn bị cắt. Nếu có lần cắt, ta có

    ∑ X_i(m_j−a_i) ≤ m_j(S_k−p_j k)+j(k−N)+m_j δ
                   ≤ m_j max_{l≤N}|S_l−p_j l|+m_j δ.

Nếu không cắt vế trái bằng 0. Doob L² tại N cho kỳ vọng cực đại ≤2√(N p_j(1−p_j)). Từng a_i biết trước X_i nên kỳ vọng vế trái bằng p_j ∑ E(m_j−a_i). Nhân r_j cho kết quả. Không giả định lần cắt cuối là thời điểm dừng.

Gọi I là hại kỳ vọng của người học ở khối giữa, giống nhau giữa hai nhánh. Nhánh 0 so với E có regret ít nhất 5N/3−Δ_E−5I/6. Nhánh 1 còn nhiều nhất 3N−I hại kỳ vọng ở khối cuối nhờ ngân sách cứng tại 3N. So với L' được ít nhất 5N−Δ_L−5I/6−(5/3)(3N−I)=5I/6−Δ_L. Các lượt đệm không tạo lợi ích. So với chuyên gia cố định tốt nhất nhìn lại chỉ làm tăng regret. Lấy trung bình,

    V/β ≥ 5N/6−(Δ_E+Δ_L)/2 ≥ 5N/6−11√N−12δ.

**D3. Ghép hai miền.** Viết S=√(δT). Nếu x<12.288 (mười hai nghìn hai trăm tám mươi tám) thì x≤111S vì x≤T. Nếu x≥12.288 thì N≥4096 và x≤4N. Khi δ>N/100 ta có S>√(3/100)N, nên x≤24S. Trong hai trường hợp này D1 cho V/β≥(x+S)/1000. Trường hợp còn lại, 11/√N+12δ/N≤11/64+0,12<1/3. D2 cho V/β≥N/2≥x/8. Lấy max với D1 cũng được ít nhất (x+S)/1000. Vì θ≤x+S, hoàn tất chứng minh.

## E. Giới hạn diễn giải

Khi h xấp xỉ √(δT), hai nguồn khó có cùng bậc. Đây là điểm đổi bậc của cận xấu nhất chứ không phải quy tắc chọn trần tối ưu trên dữ liệu. Khi h và d cùng o(T), cận trên chia T tiến về 0. Nếu một trong hai không là o(T), tồn tại dãy con có cận dưới tuyến tính. Kết quả này củng cố phát biểu GD6 cho đúng lớp đối chứng. Không kết luận cho mô hình thay đổi quyết định phê duyệt khoản vay, nhãn có chọn lọc, cắt cụt dữ liệu hoặc so với chuyên gia động nhìn trước tương lai.

## F. Biến thể dừng sớm có chứng chỉ, bổ sung hậu nghiệm

Gọi s+1 là thời điểm kích hoạt. Ở cuối lượt s+k trong đợt, không cần biết nhãn mới, tính

    Q_k = max_i ∑_{j=s+1}^{s+k} |e_{ji}−a_j| + λ(∑_{j=s+1}^{s+k} a_j + h − k).

Dừng co sau lượt đầu tiên có Q_k≤0. Q_L≤mL+λ(L/2+h−L)≤0 nên luôn có k≤L nếu chân trời còn đủ dài. Các tổng dùng hành động đã phát hành của cả chuyên gia lẫn người học. Không dùng nhãn tương lai. Mọi quyết định trước khi dừng vẫn có a≤1/2 nên an toàn. Chỉ số k phụ thuộc lịch sử, nhưng lập luận sau đúng trên từng đường đi.

Vì k≤L, vẫn có B+P_{s+k}−(s+k)≥A/λ như ở C2. Giá cực đại ở s+k bằng 1. Với cùng w cuối đợt, tổng chênh lợi ích của chuyên gia trộn và người học không vượt max_i ∑|e_{ji}−a_j| bởi tính 1-Lipschitz của g. Tổng hại của người học không quá ∑a_j và tổng phí giả định của từng chuyên gia ít nhất k−h. Thế vào C2 cho

    F_{s+k}−F_s ≤ Q_k ≤ 0.

Lập luận ở C1 và C3 giữ nguyên, nên cùng cận minimax. Nếu T ngắt đợt trước khi điều kiện thỏa, trả giá m(L−1) như trước. Mã run.py với mode='early' lưu tổng chênh từng chuyên gia, dùng O(K) bộ nhớ bổ sung. Đây là biến thể xây dựng sau khi thấy đợt 48 tháng quá dài. Không kết luận ưu thế ngoài mẫu từ phép phát lại.
