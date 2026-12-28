# GD8 • Nhãn về sai thứ tự và ngân sách phần hại dương

28/12/2026. Bản chứng minh đề xuất, chưa được bình duyệt. Đơn vị chuẩn hóa là β. Đọc cùng [phát biểu GD7](../07/PROOF.md). Các tập dữ liệu chỉ minh họa tính khả thi, không dùng để chứng minh minimax.

## 1. Trò chơi

Có K≥2 chuyên gia nhân quả cố định về số lượng, cùng miền hành động từng lượt [0,D_t/β], bước tối đa m=M/β cố định. Nhãn đầy đủ ngoại sinh, không phụ thuộc quyết định. Lợi ích g_t(a)=|z_t|−|z_t−a|, hại l_t(a)=max(0,−g_t(a)), với z là sai số nền theo hướng đề xuất và chia β. Mỗi nhãn i đến trước quyết định i+d_i, d_i nguyên ≥1. Quyết định t chỉ thấy các nhãn đã tới và đề xuất hiện tại. Lịch và chuỗi có thể ấn định trước, không cần tiết lộ lịch cho người học. Không có thông tin dự báo trước nhãn trong các ví dụ khó. Ở mốc n, phí của lượt i≤n là hại đã biết hoặc toàn bộ bước nếu nhãn chưa tới.

Sổ từng chuyên gia phát lại ở mỗi mốc từ 0, số dư bằng min(h, số dư trước + 1 − phí), với h=H/β. Nó luôn phải không âm. Người học cần tổng hại thật đến n không quá n với mọi n. Thuật toán còn giữ tổng phí tính cả dự phòng đến n không quá n. Người học không bị trần số dư h. Regret là tổng sai số của người học trừ tổng sai số nhỏ nhất trong K chuyên gia chạy từ đầu, không phải tổng của các cực tiểu từng lượt.

Gọi b_t là số nhãn i<t chưa về khi quyết định t, S_t=∑_{j≤t} b_j, M_t=max_{j≤t} b_j. Đếm theo hai cách được

    S_T = ∑_{i=1}^T min(d_i−1,T−i),      M_T(M_T+1)/2 ≤ S_T.

Thật vậy b_1=0 và b chỉ có thể tăng tối đa 1 mỗi lượt. Quy ước d=1 là đã biết tất cả nhãn cũ. Không tính thời gian sau T.

## 2. Định lý ứng viên

Gọi V(T,h,s) là giá trị minimax theo kỳ vọng trên lớp mọi lịch có S_T≤s, mọi chuỗi và bộ chuyên gia hợp lệ như trên. Cho 0≤s≤T(T−1)/2. Với K và m≥11 cố định, β cố định dương, M≤10.000 bp,

    V(T,h,s) = Θ_{m,K}( β min{T, h + √(T+s)} ).

Cận trên không cần biết s, lịch tương lai hay T nếu các chuyên gia có thể cung cấp online. Cận dưới đánh trên lớp lịch, không nói từng lịch riêng đều khó như vậy. Cận trên dùng được với m≥1 chặn bước chuyên gia. Miền 1<m<11 chưa giải quyết đủ chiều dưới. Cận không tối ưu theo K hay m.

### Cận dưới

Chọn lịch đều d=1+floor(s/T). Khi đó S_T≤T(d−1)≤s, d≤T và dT≥(T+s)/2. Dùng cận dưới đã kiểm tra lại ở GD7, mục D, cho cùng lớp chuyên gia, được hệ số 1/(1000√2) trước biểu thức trên. Không cần ghép hai loại đầu vào thành một. Tất cả trường hợp d=1, T=1 và h=0 đều được bao phủ.

### Cận trên khi phản hồi đến sai thứ tự

Đặt λ=4m, L=max(1,ceil(4h)). Tại đầu lượt t dùng

    A_t=max(2λh, √(t+S_t)),    B_t=m(1+M_t)+L+A_t/λ.

Đây là hai dãy không giảm. Biến c_n là vector số dư chuyên gia sau khi biết hết n nhãn, X_n là tổng lợi ích chuyên gia, P_n là tổng hại người học, U_n là tổng lợi ích người học. Dùng hàm thế GD7 nhưng trừ đi λB, một hằng không ảnh hưởng cực đại. Với tham số của lượt t và lịch sử n, đặt

    Ψ_n^t(w,v) = w·X_n−U_n + λv(P_n−n+w·c_n)
                 − A_t[KL(w||đều)+v²/2] − λ(1−v)B_t.

w thuộc đơn hình và v∈[0,1]. Với lịch sử cố định, giá trị tại mọi (w,v) không tăng khi tăng chỉ số tham số. Quy ước tại T+1 lặp lại tham số T.

**Bộ điều khiển khả thi.** Để tính cực đại ở n=t−1, đóng góp của mọi nhãn chưa thấy vào X và P được đặt bằng 0. Khi tính lại c theo thứ tự phát hành, ghi hại bằng 0 ở những vị trí còn trống, vẫn cộng ngân sách của các vị trí đó. Đây chỉ là ước lượng cho bộ điều khiển. Khi kiểm tra tiền khả dụng luôn khóa toàn bộ bước đang chờ. Không dùng số dư ước lượng để cấp tiền. Dùng cực đại ước lượng để trộn đề xuất. Nếu không đủ số dư thật có dự phòng, khởi động đợt co như GD7, mỗi bước min(u,1/2). Đợt dài L hoặc dừng theo Q ở mục F của GD7. Tính an toàn theo quy nạp vẫn đúng vì các khoản đã khóa chỉ có thể giảm khi nhãn về. Mỗi tháng có thêm một đơn vị, nên luôn đủ cho bước đã co.

**Ổn định và lỗ hổng thông tin.** Dùng N²=||Δw||₁²+|Δv|². Ánh xạ cập nhật sổ đơn điệu và 1-Lipschitz, do đó sai số lớn nhất từng tọa độ khi bỏ qua b_t khoản hại là ≤mb_t. Các sai số X và P cũng ≤mb_t. Sổ ước lượng thuộc [0,h] vì bỏ hại chỉ tăng số dư. Giữ A_t,B_t cố định. Hiệu giữa hàm thế thật và ước lượng, bỏ hằng không phụ thuộc w,v, có hệ số Lipschitz ≤J b_t với J=m(1+3λ). Phần w đóng góp m(1+λ)b_t, phần v đóng góp 2λmb_t.

Mỗi hàm có độ hụt tại cực đại ≥A_t N²/4, theo Pinsker và A_t≥2λh. Cộng hai bất đẳng thức độ hụt khi đổi chéo hai cực đại, khoảng cách giữa cực đại ước lượng và thật tại t−1 ≤2J b_t/A_t. Chỉ cần độ mạnh của hai hàm ở hai đầu, không cần giả định các nhãn về theo thứ tự.

**Lượt không co.** Đặt F_n=max Ψ_n^{n+1}. Khi chuyển từ t−1 đến t, trước hết giữ tham số t. Gia số theo dữ liệu có dạng

    I_t = w·g_t^E−g_t(a_t) + λv(l_t(a_t)−w·f_t),
    f_t=1+c_{t−1}−c_t ≥ l_t^E.

Nó là G-Lipschitz với G=m(1+2λ). Độ dịch cực đại khi thêm một quan sát thật ≤2G/A_t. Jensen cho I_t≤0 tại cặp ước lượng đã dùng. Thay tham số t bằng t+1 chỉ làm giảm hàm thế. Vì vậy

    F_t−F_{t−1} ≤ 2GJ(1+b_t)/A_t.

**Đợt co.** Nếu bắt đầu ở r+1, số dư sau quyết toán thật ở r nhỏ hơn m(1+b_{r+1}), vì chỉ có b_{r+1} phí đang chờ có thể hoàn. Sau k≤L lượt, số dư thật ≤m(1+M_{r+k})+L. Bởi cách chọn B, giá v cực đại tại cuối đợt bằng 1. Đánh giá chênh hàm thế tại cùng cực đại cuối đợt. Các tham số tăng không làm tăng hàm. Tổng phí giả định của mỗi chuyên gia ít nhất k−h do cộng triệt tiêu các c. Độ tăng F không quá

    Q_k = max_i ∑_{j=r+1}^{r+k}|e_{ji}−a_j| + λ(∑_{j=r+1}^{r+k} a_j + h−k).

Kết thúc khi Q_k≤0 hoặc tại L. Q_L≤mL+λ(h−L/2)≤0. Nếu chân trời cắt ngang đợt, trả riêng m(L−1) như GD7.

**Cộng lại.** Đặt W_t=t+S_t, W_0=0. Khi đó ∑(1+b_t)/A_t≤∑(W_t−W_{t−1})/√W_t≤2√W_T. F_0≤0. Thế v=0 và từng chuyên gia tại mốc cuối trọn vẹn, ta có

    R_T/β ≤ min{mT, λB_T + A_T log K + 4GJ√(T+S_T) + m(L−1)}.

Vì M_T≤√(2S_T), đây là cận đã nêu. Hệ số rất lỏng ở mẫu ngắn. Thế v=0 là bước bắt buộc để so với từng chuyên gia. Thay tham số trong công thức GD7 mà quên trừ λB chưa đủ để suy ra tính đơn điệu trên.

## 3. Vì sao không thể gán tốc độ này cho từng lịch

Cho T=n², h=0. Lịch A có n nhãn đầu chỉ tới sau T, phần còn lại d=1. S_T=nT−n(n+1)/2. Chọn bước 0 ở n kỳ đầu, sau đó dùng Hedge trên đề xuất của các chuyên gia thực, bỏ qua tổn thất n lượt đầu. Vì h=0 nên mỗi chuyên gia bước ≤1. Regret ≤mn+O(√T) trong đơn vị β, tức O(√T). Cận dưới Ω(√T) có từ đồng xu độc lập ở từng lượt ngay cả khi cho thêm phản hồi tức thì.

Lịch B có d=n+1. Đếm trực tiếp cũng cho S_T=nT−n(n+1)/2, nhưng cận dưới khối dấu là Ω(T^(3/4)). Như vậy bằng nhau chính xác về tổng số lượt chờ vẫn có thể khác bậc minimax. Mô típ bỏ qua một số phản hồi rất trễ đã xuất hiện ở Zimmert và Seldin (2020).

**Mở rộng nếu biết trước tập bỏ J.** Chạy bộ điều khiển ảo với z=m trên các lượt J và d=1 cho các nhãn giả đó, người học thật chọn 0 ở J. Đầu vào chuyên gia vẫn là chuỗi lời khuyên gốc. Tại J, hại ảo bằng 0 cho cả chuyên gia và bộ điều khiển. Ở lượt khác sao chép bước ảo. Không sử dụng nhãn thật chưa về để sinh lời khuyên. Mọi sổ chuyên gia ảo vẫn khả thi, phí thật người học không vượt phí dự phòng ảo. Sai lệch regret mỗi lượt bỏ ≤2m. Do chứng minh chỉ dùng tính khả thi của dòng đề xuất, được cận cộng 2m|J| với S tính sau khi bỏ độ trễ ở J. Đây là biến thể biết trước tập bỏ, không tuyên bố thích nghi tối ưu nếu không biết lịch.

## 4. Ranh giới kiểm chứng

Phần khớp cận là chứng minh đề xuất. Thử số chỉ kiểm tra triển khai. Không có kiểm định bình duyệt ngoài nhóm. Tính mới hẹp nhất là giới hạn nhiễu trạng thái sau khi phát lại sổ có lỗ trống và ghép nó với chứng chỉ co từng đợt, không phải bậc căn tổng trễ riêng lẻ.
