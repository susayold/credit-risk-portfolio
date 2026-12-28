# Chứng minh giai đoạn 5

Bản lập luận nghiên cứu, chưa phản biện. Chỉ xét dự báo theo tháng với phản hồi đầy đủ có trễ. Các chính sách quan sát cùng một dòng ngoại sinh, không thay đổi y, M2 hay Any. Không tự áp dụng cho quyết định cấp vốn làm thay đổi nhãn.

## I. Trò chơi và ký hiệu

Tháng t, biết b_t (nền) và p_t (đề xuất) tính bằng bp, chọn a_t trong [0,D_t], D_t=|p_t−b_t| theo hướng s_t=sign(p_t−b_t) (quy ước +1 nếu bằng nhau). Giá trị dự báo b_t+s_t a_t. Nhãn y_t tiết lộ đầu t+d, d=13, nên d−1 quyết định trước còn chờ. Đặt z_t=s_t(y_t−b_t). Sai số l_t(a)=|a−z_t| lồi, 1-Lipschitz. Mức hại so nền

    h_t(a) = [l_t(a)−l_t(0)]₊ = [a−2[z_t]₊]₊,     0 ≤ h_t(a) ≤ a.

Đẳng thức từ phân ba miền z≤0, 0<z<a và z≥a. An toàn nghĩa là ∑_{t≤n} h_t(a_t) ≤ nβ với mọi n, β>0. Regret R_T bằng tổng l thực hiện trừ tổng l nhỏ nhất của một thành viên cố định trong tập so sánh, mỗi thành viên có lịch sử ảo của riêng nó và chính sách đã xác định trước. Có thể âm. Tính theo tổng bp qua các tháng, chia T để so với MAE.

Tại cuối quyết định thứ n, chi phí thận trọng q_t(n)=h_t(a_t) khi t≤n−d, bằng a_t nếu chưa nhận nhãn. Khi n tăng, q_t(n) không tăng. Dự phòng chung của giai đoạn 4 chọn min(D_n, βn−∑_{t<n} q_t(n)). Số dư không âm bằng quy nạp. Do đó mọi tổng h đều an toàn. Số dư chưa sử dụng có thể tích lũy vô hạn theo T.

## II. Cận cho quy tắc gốc và giới hạn bất khả thi

### 1. Cận chính xác với lớp bảo thủ nhất

Nếu chỉ so với nền, ∑(l_t−l_t(0))≤∑h_t≤βT. Chọn D_t=β, y_t=b_t mọi t. Dự phòng gốc chi β mỗi tháng, h=β, nền bằng 0. Regret bằng đúng βT, ngay cả khi có nền trong tập so sánh gồm nhiều chuyên gia. Nếu mọi đề xuất giới hạn bởi M thì regret với bất kỳ chính sách cùng hướng nào ≤∑D_t≤MT do Lipschitz. Kết luận về bậc tuyến tính là chặt trong trường hợp xấu nhất ở β cố định.

### 2. Bất kỳ thuật toán nào cũng có thể thua tuyến tính trước hai chính sách tích lũy không giới hạn

Giả sử d cố định, T=3N, 11β nằm trong miền dự báo. Chọn b=0, s=+1 và kịch bản ngẫu nhiên được rút trước, độc lập với ngẫu nhiên của người học. Chỉ tiết lộ D của hiện tại và các nhãn đủ tuổi. Nếu lộ lịch đề xuất tương lai, lập luận này không còn nguyên vẹn.

- Khối 1 có N bước D=y=0.
- Khối 2 có N bước D=5β. Độc lập mỗi bước, y=0 với xác suất 1/3, y=D nếu ngược lại.
- Khối 3 dùng đồng xu công bằng độc lập. Nhánh 0 có D=y=0. Nhánh 1 có N bước D=11β, y=0 với xác suất 1/4, y=D nếu ngược lại, độc lập.

Hai chính sách nhân quả E và L được chỉ định trước. E chỉ dùng dự phòng chung tối đa ở khối 2. L chỉ dùng ở khối 3. Chúng giữ toàn bộ tín dụng tích lũy từ lúc bắt đầu. Cả hai luôn an toàn và không biết nhánh tương lai.

**Bổ đề dung lượng.** Ở khối hoạt động có D=mβ, xác suất xấu p, sau kN tháng tiết kiệm, k=1 hoặc 2. Giả sử thử toàn bước. Ngay sau quyết định r trong khối, tổng chi tính theo β không quá m(S_r+d), S_r là số kết quả xấu trong r bước, kể cả kết quả đang chờ. Điều này do nhiều nhất d khoản chưa quyết toán. Khoảng cách từ kN+r đến mpr ít nhất N/3 cho (m,p,k)=(5,1/3,1), và N/4 cho (11,1/4,2). Khi md≤N/8, xác suất có lần vượt ngân sách ≤ N exp(−2(N/(8m))²/N) nhờ Hoeffding cho từng tổng Bernoulli rồi lấy hợp. Trước lần bị cắt đầu tiên, lịch sử hai quy tắc trùng. Tổn thất lợi ích kỳ vọng vì cắt do đó là o(βN). Cận xác suất chỉ dùng cho tiệm cận.

Gọi lợi ích là sai số nền trừ sai số dùng hành động. Với xác suất xấu p, bước a cho lợi ích kỳ vọng (1−2p)a và hại kỳ vọng pa, vì a được chọn trước kết quả. E có lợi ích kỳ vọng 5βN/3−o(βN), L ở nhánh 1 có 11βN/2−o(βN).

Gọi I là hại kỳ vọng của người học ở khối 2, giống nhau có điều kiện theo từng nhánh. Lợi ích kỳ vọng cũng là I. Nhánh 0 regret kỳ vọng ít nhất 5βN/3−I−o(βN) khi so E. Nhánh 1 tổng hại kỳ vọng còn được chi ≤3βN−I, nên tổng lợi ích kỳ vọng không quá I+2(3βN−I). So với L, regret kỳ vọng ít nhất I−βN/2−o(βN). Lấy trung bình hai nhánh và so với chuyên gia tốt nhất sau cùng,

    E R_T ≥ (7/12)βN − o(βN) = (7/36)βT − o(βT).

Tồn tại chuỗi ngoại sinh đạt ít nhất mức trung bình theo ngẫu nhiên của người học. Đây là bất khả thi đối với lớp đủ giàu chứa E,L, không phải khẳng định cho mọi cặp cụ thể như greedy và split13. Mô phỏng lower_mc.csv chỉ kiểm tra lợi ích hai chuyên gia, không phải chứng minh cận dưới.

## III. Trường hợp có thể đạt regret dưới tuyến tính

### 3. Giới hạn số dư của từng chuyên gia

Cho K≥2 chính sách nhân quả cùng hướng. Mỗi chuyên gia chạy với trần số dư H≥0, đặt R=β+H. Ở quyết định n, phát lại sổ ảo từ c₀=0, lần lượt c_t=min(H,c_{t−1}+β−q_t(n)) cho t<n. Giới hạn bước mới ở c_{n−1}+β. Cập nhật vì có nhãn mới chỉ có thể tăng số dư tính lại. Quy nạp cho c_t(n) thuộc [0,H] với mọi t≤n, kể cả sau quyết định n. Giới hạn này áp dụng cho số dư có thể sử dụng, khác với trần từng bước. Bước luôn ≤R. H=12β, K=7 ở thí nghiệm. So sánh với tập đã bị giới hạn, không bao gồm quy tắc giai đoạn 4 không giới hạn nói chung.

Cố định mốc n. Viết c_t là vector số dư K chuyên gia phát lại cùng bộ thông tin tại n. Có q_t(n) ≤ β·1 + c_{t−1}−c_t theo từng tọa độ. Với mọi phân phối w_t trên K chuyên gia, cộng từng phần cho

    ∑_{t≤n} w_t·q_t(n) ≤ nβ + ∑_{t<n}(w_{t+1}−w_t)·c_t − w_n·c_n
                        ≤ nβ + H∑_{t<n} TV(w_{t+1},w_t).

TV là nửa chuẩn L1. Bất đẳng thức cuối dùng c_t trong [0,H] và tổng thay đổi trọng số bằng 0. Phải giữ n cố định khi cộng. Cộng các sổ tại ngày phát hành khác nhau sẽ bỏ quên hoàn dự phòng.

### 4. Học với phản hồi trễ và an toàn ở mọi mốc

Chuẩn hóa x_ti=(l_t(a_ti)−min_j l_t(a_tj))/R thuộc [0,1]. Biết T để chọn η. Dùng w_ti tỷ lệ exp(−η∑_{u≤t−d} x_ui), khởi tạo đều. Với một cập nhật bởi x có độ rộng r, xét đường w(v) tỷ lệ w_i exp(−v x_i). Đạo hàm xác suất của tập bất kỳ A là −Cov(1_A,x), trị tuyệt đối ≤r/4 theo Cauchy–Schwarz và cận phương sai theo độ rộng. Lấy supremum trên A cho TV(w_t,w_{t+1})≤ηr/4≤η/4 vì mỗi bước nhận tối đa một vector.

Chọn ρ=1/(1+Hη/(4β)), thực hiện a_t=ρ w_t·a_t(experts). Vì h lồi, h(0)=0, và khoản chưa biết bị tính đúng bằng bước, q_t^mix(n)≤ρ w_t·q_t(n). Mục 3 cho tổng tới n không quá ρ(nβ+(n−1)Hη/4)≤nβ. Bảo đảm tất định cho mọi chuỗi và mọi n≤T. Không đòi phân phối ổn định hay độc lập qua các tháng. Yêu cầu quan sát được tổn thất mọi chuyên gia, không có thay đổi nhãn sau quyết toán.

**Vì sao cần hiệu chỉnh trọng số?** d=1, β=H=1, hai hành động của chuyên gia 1 là (1,1), chuyên gia 2 là (0,2), z=0 cả hai lượt. Mỗi chuyên gia an toàn. Hỗn hợp đều lượt đầu chi 0,5. Sau đó Hedge tăng trọng số chuyên gia 2 lên trên 0,5, chi lượt sau trên 1,5. Tổng vượt 2. Đây là phản ví dụ cho việc tự động kế thừa an toàn, không khẳng định chỉ có cách co ρ.

### 5. Regret

Gọi v_t là trọng số khi thấy hết x trước t. Với r_t=max_i x_ti−min_i x_ti, áp dụng bổ đề Hoeffding cho log tổng trọng số qua từng cập nhật và cận dưới tổng bằng số hạng lớn nhất cho

    ∑ v_t·x_t − min_i∑ x_ti ≤ log(K)/η + (η/8)∑ r_t².

Cụ thể, W_t=∑ exp(−η∑_{j<t}x_ji), log(W_{t+1}/W_t)≤−η v_t·x_t+η²r_t²/8, W₁=K, log W_{T+1}≥−η min_i∑x_ti. Để đi từ w_t đến v_t thêm d−1 vector trở xuống. Bởi cận TV vừa chứng minh,

    (w_t−v_t)·x_t ≤ (η/4)r_t ∑_{j=max(1,t−d+1)}^{t−1} r_j.

Đặt u_t=∑ w_ti a_ti. Do l lồi và 1-Lipschitz, l_t(ρu_t)≤∑ w_ti l_t(a_ti)+(1−ρ)u_t. Hoàn nguyên đơn vị cho cận phụ thuộc dữ liệu

    R_T ≤ R[log(K)/η + η∑r_t²/8 + (η/4)∑_t r_t∑_{j=max(1,t−d+1)}^{t−1}r_j] + (1−ρ)∑u_t.

Dùng u_t≤R, r_t≤1 và 1−ρ≤Hη/(4β), đặt C=1/8+(d−1)/4+H/(4β), η=√(log K/(TC)). Khi đó

    R_T ≤ 2(β+H)√(TC log K).

Với β,H,d,K cố định, limsup R_T/T≤0 vì có thể tốt hơn chuyên gia cố định. Bảo đảm về an toàn áp dụng đến từng n, cận regret tối ưu hóa tại T đã biết. Mọi kết quả này áp dụng cho phiên bản trộn. Không chuyển cận đó sang quy tắc gốc. Với chính sách so sánh bên ngoài, phải cộng chênh lệch giữa tổn thất tốt nhất trong lớp bị giới hạn và tổn thất của chính sách ngoài.

### 6. Cận dưới theo độ trễ trong lớp bị giới hạn

Bổ sung lý thuyết sau thiết kế. Cho T=md, hai chuyên gia luôn chọn 0 hoặc β (đều an toàn kể cả H=0). Mỗi khối d lượt có D=β và cùng y=b hoặc b+β theo đồng xu công bằng riêng của khối. Chỉ có nhãn cuối trễ d, không có tín hiệu ngoài về đồng xu. Không lượt nào trong khối biết đồng xu trước khi hành động, nên mọi chiến lược có kỳ vọng mất βT/2. Gọi S tổng m dấu độc lập ±1. Chuyên gia tốt nhất mất βT/2−βd|S|/2. Bằng Hölder, E|S|≥(E S²)^(3/2)/(E S⁴)^(1/2)≥√(m/3) vì E S⁴=3m²−2m. Do đó

    E R_T ≥ β√(dT)/(2√3).

Hai phía khớp bậc theo T và d khi H/β và K cố định, d chia T. Chưa có kết luận tối ưu theo H hoặc K. Đây là chuyên biệt hóa ý tưởng khối phản hồi trễ đã có trong tài liệu.

## IV. Cơ chế hòa giữa sổ chung và sổ tách (hậu nghiệm)

Mỗi bước đã chi a được hoàn a−h(a)=min(a,2[z]₊) khi nhãn đến. Gọi u_t=β nếu t≤d, còn lại u_t=β+min(u_{t−d},2[z_{t−d}]₊). Nếu D_t≥u_t mọi t, cả hai chính sách đều chọn u_t, không còn phần dư sau mỗi quyết định. Chứng minh quy nạp vì sổ chung và sổ theo t modulo d đều nhận cùng β và cùng khoản hoàn. Đây là điều kiện cần và đủ để cả hai luôn dùng hết số dư, chỉ là điều kiện đủ để dự báo trùng nhau.

Trước thời điểm đầu tiên hai chính sách khác nhau, số dư dùng được của sổ chung bằng số dư của sổ đang tới lượt cộng số dư các sổ khác. Bước khác đầu tiên vì vậy phải lớn hơn ở sổ chung. Chưa có kết luận về dấu cải thiện MAE. Vì u_t liên tục tăng theo β, ngưỡng chi hết tính được bằng chia đôi. Nó dùng cả nhãn, không dùng để chọn β triển khai.
