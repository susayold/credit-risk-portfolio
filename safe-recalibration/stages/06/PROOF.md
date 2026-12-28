# Hồ sơ phản biện toán học • Giai đoạn 6
Ngày thẩm định 28/12/2026. Bản lập luận để phản biện, chưa phải kết quả qua bình duyệt. Cách đánh số §1–6 theo THEORY_GD5.md. Tài liệu nguồn và số trang trong Doi_chieu.csv.

## A. Phạm vi và phát biểu đã sửa

Mỗi tháng công bố b_t, s_t ∈ {−1,1}, D_t ∈ [0,M]. Một bước a ∈ [0,D_t] cho dự báo b_t+s_t a. Toàn bộ đoạn nằm trong [0,10000] bp. Sau d tháng biết đầy đủ y_t của cùng danh mục, không phụ thuộc hành động, biết trước khi ra quyết định t+d. Đặt z_t=s_t(y_t−b_t), l_t(a)=|a−z_t|, h_t(a)=[l_t(a)−l_t(0)]₊=[a−2[z_t]₊]₊, G_t(a)=l_t(0)−l_t(a). Mọi thuật toán phải giữ ∑_{t≤n}h_t(a_t)≤nβ với mọi n, trên mỗi đường đi. Các chính sách đối chứng là hữu hạn, công bố trước, có thể tính hành động hiện tại và mô phỏng lịch sử ảo của từng chính sách. Không có tín hiệu sớm tương quan với nhãn trong các ví dụ cận dưới. Quan sát b,d,D đúng lúc. Không cho phép thay đổi phân phối khoản vay theo quyết định. Cố định β>0 và M≥11β, M≤10000. T,d,H được biết trước. Giữ K≥2 cố định.

Ở mốc n đặt q_t(n)=h_t(a_t) nếu t≤n−d, bằng a_t nếu không. Với từng chuyên gia, phát lại c_0(n)=0 và c_t(n)=min(H,c_{t−1}(n)+β−q_t(n)) ở mọi t≤n. Ta yêu cầu c_t(n)≥0. Chi phí thực không vượt q và các khoản chưa biết giảm khi quyết toán. Ràng buộc riêng cho chuyên gia hẹp hơn yêu cầu an toàn của người học.

**Mệnh đề ứng viên GD6**. Xét regret xấu nhất theo mọi tập gồm K chuyên gia như trên và mọi chuỗi ngoại sinh, so với một chuyên gia cố định tốt nhất chạy từ đầu với sổ của chính nó. Lấy kỳ vọng nếu ngẫu nhiên. Với quy ước no-regret là phần dương của regret xấu nhất chia T tiến về 0, điều kiện cần và đủ là

    H_T / (β T) → 0    và    d_T / T → 0.

H_T có thể được thay bằng min(H_T,βT), d_T bằng min(d_T,T). Kết luận không nói mọi tập hai chuyên gia đều khó, cũng không nói chỉ có một thuật toán đạt được. Hệ số 11 là điều kiện đủ cho họ cận dưới, chưa chứng minh tối ưu. Nếu M≤β, sổ trở nên thừa và H_T/(βT)→0 không còn là điều kiện cần. Cận minimax khớp theo H ở mọi miền chưa được chứng minh.

## B. Chứng minh chiều đủ và phần đã có tiền lệ

Ở mốc n, viết q_t và c_t thành vector theo K chuyên gia cho cùng một n. Do q_t ≤ β·1+c_{t−1}−c_t, với w_t thuộc đơn hình,

    ∑_{t≤n} w_t·q_t ≤ βn + ∑_{t<n}(w_{t+1}−w_t)·c_t − w_n·c_n
                         ≤ βn + H ∑_{t<n} TV(w_{t+1},w_t).

TV là nửa chuẩn L1. Đây là cộng từng phần rồi tối đa hóa trên hộp [0,H]. Phải cố định n trong cả phép tính. Khi dùng sổ tại thời điểm phát hành từng quyết định mà không tính lại, các khoản hoàn không còn cùng một véc-tơ. Hệ số H là chặt cho bất đẳng thức này. Chọn d=β=H=1, z=0, hai chuyên gia (1,1) và (0,2). Với w_1=(1/2,1/2), w_2=(0,1), tổng phí 2,5 bằng 2+H TV. Dùng Hedge có η dương thì w_2 của chuyên gia thứ hai vượt 1/2, tổng phí cũng vượt 2. Ví dụ này bác bỏ tính an toàn mặc định của trộn biến thiên. Trộn cố định luôn an toàn do tính lồi.

**Sửa hệ số khi H tăng.** Đặt R=min(M,β+H). Nếu D≡0, regret bằng 0. Trong các trường hợp đang xét R>0. Mỗi mất mát theo chuyên gia có độ rộng ≤ R do cùng hướng và 1-Lipschitz. Chuẩn hóa x_ti=(l_t(a_ti)−min_j l_t(a_tj))/R. Tính w_ti ∝ exp(−η∑_{u≤t−d}x_ui). Dùng Korotin và cộng sự, arXiv:1902.10433, Cor. 1 (6) với chuyên gia cố định, xác suất trước 1/K và độ rộng chuẩn hóa 1. Số nhãn trước đó còn thiếu mỗi lượt ≤d−1. Cận tổng mất mát hỗn hợp tuyến tính so với chuyên gia tốt nhất là

    R[log K / η + ηT/8 + ηT(d−1)/4].

Từ Lemma 1 (A.3), khi thấy một vector mới, TV≤η/4. Độc lập với trích dẫn, có thể chứng minh bằng cách lấy đạo hàm xác suất một tập chỉ số dọc đường cập nhật mũ. Đạo hàm là hiệp phương sai đổi dấu giữa chỉ báo và mất mát, trị tuyệt đối ≤1/4. Cận Hedge chuẩn thu được bằng telescoping log-normalizer cộng bổ đề Hoeffding rồi bù ≤η/4 cho mỗi cập nhật bị thiếu. Các hạng vừa nêu là kết quả chuẩn.

Đặt u_t=∑w_ti a_ti, ρ=1/(1+Hη/(4β)), a_t=ρu_t. Khi đã quyết toán, h_t(a_t)≤ρ∑w_ti h_t(a_ti) do lồi, h_t(0)=0. Khi chưa quyết toán, tính tuyến tính cho đẳng thức tương ứng. Do đó ∑q_t^mix(n)≤ρ(nβ+(n−1)Hη/4)≤nβ. Giá của co bước về MAE tối đa (1−ρ)∑u_t≤RT Hη/(4β). Tính lồi l chuyển cận hỗn hợp tuyến tính sang dự báo trộn. Với C=1/8+(d−1)/4+H/(4β), η=√(log K/(TC)),

    R_T ≤ 2 min(M,β+H) √(TC log K).

Cận chia T tiến về 0 theo chiều đủ. Không dùng β+H làm hệ số duy nhất khi H tăng. Đây là cải thiện riêng trong phân tích, không mô tả việc đã huấn luyện thuật toán khác trên dữ liệu mới.

## C. Chiều cần với đề xuất cố định và cận hữu hạn

### Độ trễ
Nếu d/T không tiến về 0, chọn d'=min(d,T). Ở d' lượt đầu D=β, b=0, y là cùng một đồng xu 0 hoặc β với xác suất bằng nhau. Các lượt còn lại D=y=0. Chuyên gia luôn chọn 0 và chuyên gia chọn đủ D đều khả thi ngay ở H=0. Trước khi đồng xu được tiết lộ, mọi người học mất trung bình β/2 mỗi lượt, đối chứng tốt nhất mất 0. Cận βd'/2 đủ để chứng minh chiều cần d. Khi d chia T, lặp đồng xu riêng từng khối cho hệ quả GD5. Qua w=2a/β−1, l_t=β(1±w)/2, bài toán chính là khối dấu của Shamir và Szlak, phụ lục A.2, định lý 3, khác quy ước nhận nhãn có thể một lượt. Theo Khintchine hoặc tính moment bậc bốn thu được cùng bậc. Không tính phần này là định lý mới.

### Số dư
Giờ giả sử d=o(T) nhưng H/(βT) không tiến về 0. Xét dãy con H≥cβT với c>0. Lấy N=min(⌊T/3⌋,⌊H/(3β)⌋)=Ω(T) trên dãy con. Trên toàn bộ chuỗi giữ b=0, s=1, D=11β cố định ngay cả khi người học biết lịch đề xuất tương lai. Khi hết 3N, đặt y=0. Nền 0 có thể tịnh tiến đồng thời với y và đoạn dự báo nếu có đủ miền. Tạm chuẩn hóa β=1.

- N lượt đầu y=0. Ở khối hai gồm N lượt, y=0 độc lập với p_E=6/17, ngược lại y=11.
- Đồng xu công bằng độc lập chọn khối ba. Nhánh 0 cho y=0 mọi lượt. Nhánh 1 cho y=0 độc lập với p_L=3/11, ngược lại y=11.
- E chỉ hoạt động ở khối 2, đòi m_E=17/3. L chỉ hoạt động ở khối 3, đòi m_L=11. Cả hai lấy min của yêu cầu và số dư có thể dùng sau dự phòng. Không chuyên gia nào biết nhánh trước. Chúng được xác định cho mọi lịch sử bằng cách cắt ở D và số dư. Trong ba khối, H/β≥3N nên trần không cắt số dư. Sau đó bỏ qua mọi đề xuất.

Một bước a trước nhãn cho hại pa và lợi ích (1−2p)a theo kỳ vọng có điều kiện. Đặt r=1/p−2, nên r_E=5/6, r_L=5/3. Nếu luôn đi đủ, kỳ vọng lợi ích của E là 5N/3, của L ở nhánh 1 là 5N. Sau đây là sai số vì có lúc thiếu ngân sách.

**Bổ đề hữu hạn.** Chuyên gia hoạt động sau jN lượt nghỉ, j=1 hoặc 2, m p=j+1. Gọi X_i chỉ báo y=0, S_k=∑_{i≤k}X_i. Tại lượt cuối k có a_k<m, toàn bộ ngân sách jN+k đã được chi hoặc khóa, phần chưa quyết toán không quá md. Nếu không cắt, thiếu hụt bằng 0. Do không cắt sau k,

    ∑_{i=1}^N X_i(m−a_i) = m S_k − ∑_{i≤k}X_i a_i
      ≤ m(S_k−pk) + j(k−N) + md
      ≤ m max_{0≤s≤N}|S_s−ps| + md.

Việc chọn k cuối cùng có thể nhìn tương lai, do đó không áp dụng dừng tùy ý tại k. Dùng bất đẳng thức cực đại L² của Doob cho martingale S_s−ps tại chân trời tất định N. Kỳ vọng cực đại tuyệt đối ≤2√(Np(1−p)). Vì từng a_i dự đoán được trước X_i, kỳ vọng vế trái bằng p∑E(m−a_i). Nhân với r cho phần lợi ích mất do cắt có kỳ vọng tối đa

    Δ_j = r_j m_j (2√(Np_j(1−p_j)) + d).

**So sánh.** Đặt I là kỳ vọng hại người học trong khối 2, giống nhau giữa hai nhánh. Lợi ích những khối y=0 không dương. Nhánh 0 so với E cho regret kỳ vọng ≥5N/3−Δ_E−5I/6. Nhánh 1 có thể dùng tối đa 3N−I hại kỳ vọng trong khối 3 vì ngân sách phải giữ ngay ở 3N. So với L, regret kỳ vọng ≥5N−Δ_L−5I/6−(5/3)(3N−I)=5I/6−Δ_L. Chuyên gia cố định tốt nhất nhìn lại chỉ mạnh hơn đối chứng được chỉ định theo nhánh. Lấy trung bình và hoàn nguyên đơn vị,

    E R_T ≥ β [ 5N/6 − (Δ_E+Δ_L)/2 ].

Do d=o(T) và N=Ω(T), vế phải tuyến tính trên dãy con. Trên toàn bộ T=3N, hệ số tiệm cận là 5/18 so với 7/36 ở GD5, dưới họ đối chứng mới. Không nói 5/18 là hằng số minimax tối ưu. Từ trung bình trên phân phối đầu vào độc lập với người học, suy ra tồn tại chuỗi cố định cho cận kỳ vọng theo ngẫu nhiên người học. Có thể thêm bản sao chính sách để đạt K>2. Điều này kết thúc chiều cần.

## D. Kiểm tra phép quy giản và giới hạn tính mới
1. Biểu diễn tồn kho cho một chuỗi q khả thi. Tại từng lượt bơm β, bỏ phần tràn, phục vụ q_t và để số dư c_t. Ghép từng đơn vị chi với một đơn vị bơm tại hoặc trước lượt đó. Bỏ toàn bộ đơn vị cuối cùng không dùng. Lượng bơm còn lại v_t thuộc [0,β], ∑v=∑q và mọi chênh lệch tiền tố nằm trong [0,H]. Khoảng cách vận chuyển một chiều (EMD) không quá HT. Vì thế đối chứng bị chặn có quan hệ chặt với pacing trong Braverman và cộng sự, §3–4. Nhưng khi a>0,z≥a thì G=a trong khi h=0, vi phạm giả thiết G≤αh cho mọi α hữu hạn của Thm 4.1. Khi z≤0 thì G=−a. Dịch hoặc tái mã hóa phần thưởng có thể làm đổi chi phí, hành động rỗng hay chuẩn đối chứng. Chưa loại trừ mọi quy giản khác.
2. Chuyển chính sách ở thời điểm s. Tổng q của một chuyên gia trên bất kỳ đoạn dài L đến một mốc cố định ≤Lβ+H. Nếu nghỉ ⌈H/β⌉ lượt sau mỗi lần đổi, người học tiết kiệm đủ để bám chính sách đích trên đoạn sau đó, thậm chí khi phớt lờ mọi khoản hoàn từ trước lần đổi. Chi phí tối đa M⌈H/β⌉ cho mỗi lần. Đây là một phép bắt kịp trạng thái theo tinh thần Emek và cộng sự. Ghép cực đại phân phối chỉ số liên tiếp sẽ đổi với xác suất TV cho đường ngoại sinh cố định. Cộng phí và cận Hedge cho cùng bậc. Có thể lấy trung bình các đường đi do tính lồi và tín hiệu ngoại sinh. Định lý gốc về Dd-MDP cần so lại miền trạng thái và lịch phản hồi. Bằng chứng trên khiến tuyên bố bậc regret hoàn toàn mới rất yếu.
3. Cận dưới Braverman B.1 có mua với chi cố định và thưởng độc lập, trong GD6 lợi ích dương và hại dương không thể đồng thời trên một hiện thực. Thay bằng ngẫu nhiên Bernoulli giữ tỉ lệ ở kỳ vọng, nhưng cần thêm bổ đề thanh khoản khi phải an toàn trên mọi tiền tố. Đó là sự điều chỉnh kỹ thuật có thể nêu, chưa chứng minh quyền ưu tiên.
4. Khi trộn đều, cố định w và không co, cận an toàn giữ nguyên. Với hai chuyên gia 0 và β và mọi y=β, b=0, D=β, trộn đều mất βT/2 so với chuyên gia tốt nhất. Vì vậy an toàn không suy ra regret nhỏ. Chiều ngược lại, không thể áp cận regret của hỗn hợp về quy tắc gốc vì đối chứng và thuật toán đều khác.
5. Điều kiện chi hết ở GD5 chỉ đủ cho hai sổ trùng dự báo. Chọn d=2, β=1, D=1/2 mọi lượt, z=0. Không dùng hết nhưng dự báo vẫn trùng. Điều kiện chính xác nếu chưa có sai khác trước đó là D không vượt tiền dùng được của sổ hiện hành, hoặc các sổ khác không dư. Chứng minh vì hai bước là min(D,x) và min(D,x+y), với y≥0 là dư ở các sổ còn lại.
