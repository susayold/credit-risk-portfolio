# Điều kiện, định lý và chứng minh

Các tỷ lệ dùng điểm cơ bản (bp). Mỗi quan sát là một tháng vào mẫu. "Chuyển" ở đây là chuyển mức hiệu chỉnh giữa hai nhóm vay. Thuật ngữ negative transfer trong học chuyển giao thường so sánh rủi ro đích kỳ vọng. Phép đo theo tháng dưới đây là một định nghĩa thao tác về tổn hại đã xảy ra. Tần suất gây hại dương vẫn tương thích với cải thiện MAE kỳ vọng.

## 1. Ngưỡng và đảo chiều

Gọi b là tỷ lệ dự báo M2, f là đề xuất M3, D=|f−b|, s=sign(f−b), z=s(y−b), y là tỷ lệ quan sát cuối cùng. Chọn bước a thuộc [0,D] theo hướng s. Nếu D=0 thì chỉ được chọn 0 và hai sai số bằng nhau. Khi D>0,
    
    g(a)=|b+s a−y|−|b−y|=|a−z|−|z|=a−2 clip(z,0,a)
    h(a)=[g(a)]₊=[a−2[z]₊]₊.

Dòng đầu theo ba miền z≤0, 0<z<a, z≥a. Với τ≥0, g(a)>τ tương đương a>τ và z<(a−τ)/2. Hòa ở z=a/2 cho a>0. Khi z≤0 mọi a dương đều tăng sai số đúng bằng a (kể cả nền đã chính xác). Khi 0<z<D/2, chọn a≤2z đủ tránh hại. Nếu giới hạn a=min(B,D), tổng h trên tháng sai hướng đúng bằng tổng min(B,D) của các tháng đó, cho cận dưới trên tổng mọi tháng. Cận không áp dụng cho chính sách được quyền bỏ qua bước. Đây là hình học hiệu chỉnh dự báo đã có tiền lệ Fildes và cộng sự, mục 6.1.

Gọi b₀,f₀,y₀,D₀,z₀ là các đại lượng nhóm cũ, m₀=z₀−D₀/2. Nếu b=k b₀, f=k f₀ với k>0, D₀>0, đặt e=s(y−k y₀). Khai triển trực tiếp cho

    m=z−D/2=k m₀+e.
    R ⇔ m₀>0 và e<−k m₀.

R là M3 tốt hơn M2 ở nguồn nhưng kém hơn tại đích. Tỷ số k trong Fannie là dự báo M1 bình quân đích chia M1 bình quân nguồn theo cơ cấu đầu vào. Cần cùng hệ số và không có cắt xác suất làm sai đẳng thức. Kiểm tra số học dùng cả hai mức dự báo và chênh lệch. Nếu vi phạm, vẫn dùng hai phép so sánh trung điểm riêng. Đảo chiều đòi hỏi e đủ bất lợi để xóa lợi thế nguồn. Đây là mô tả hồi cứu, không định danh nguyên nhân kinh tế.

Nếu chỉ thay nhãn tổng kết trong [y₀−r₀,y₀+r₀] và [y−r,y+r] mà giữ dự báo, R bền vững với mọi thay đổi trong hình chữ nhật này khi và chỉ khi m₀>r₀ và m<−r. Thật vậy mỗi biên thay đổi nhiều nhất bằng bán kính với dấu bất lợi đạt được ở một đầu mút. Với miền tỷ lệ bị cắt ở 0 và 10000, đây vẫn là điều kiện đủ. Cột events trong robust.csv dùng q×10000/n cho mỗi nhóm và giữ nguyên mẫu số. Đây không phải khoảng tin cậy về PD tiềm ẩn.

Ở cấp khoản vay, nếu p_i là nền, d_i là thay đổi, Brier tăng trung bình C−2G với C=mean(d_i²), G=mean(d_i(y_i−p_i)), từ khai triển bình phương. Đổi dấu không nhất thiết trùng g vì các d_i khác nhau, tỷ trọng và mục tiêu khác nhau. dbrier dùng xác suất [0,1].

## 2. Bước tối ưu nếu biết phân phối

Với thông tin tại lúc chấm, b,s,D cố định. Gọi F là CDF có điều kiện của z, kể cả các điểm khối lượng. Viết g(a)=∫₀ᵃ(2·1{z≤u}−1)du và h(a)=∫₀ᵃ1{z≤u/2}du (giá trị tại đầu mút không đổi tích phân). Đổi thứ tự kỳ vọng và tích phân vì bị chặn, suy ra

    A(a)=E[g(a)]=2∫₀ᵃ F(u)du−a
    H(a)=E[h(a)]=∫₀ᵃ F(u/2)du.

Hai hàm lồi. Đạo hàm phải của J=A+λH là 2F(a)+λF(a/2)−1 với λ≥0. Chọn nghiệm nhỏ nhất có đạo hàm phải không âm, hoặc D nếu chưa cắt. Nghiệm là phân vị 1/(2+λ) của hỗn hợp z và 2z với trọng số 2/(2+λ), λ/(2+λ), chiếu vào [0,D]. Khi F(0)≥1/(2+λ), chọn 0. Mã dùng CDF thực nghiệm có trọng số, kiểm tra 250 phân phối rời rạc bằng duyệt toàn bộ điểm gãy.

Với tập tháng hữu hạn và các phân phối cho trước độc lập với hành động, tối thiểu tổng A dưới ràng buộc mean H≤β là bài toán lồi. β>0 có điểm khả thi chặt ở 0 đối với ràng buộc ngân sách, nên có đối ngẫu mạnh trên hộp. λ chung cho các tháng. Cộng hai bất đẳng thức tối ưu ở λ₁<λ₂ suy ra (λ₂−λ₁)(H₂−H₁)≤0 cho tổng rủi ro. Ở đoạn bằng có thể cần chọn giữa các nghiệm đồng tối ưu để khớp ngân sách. β=0 phải xử lý riêng. Đây là biên theo kỳ vọng nếu biết F, không bảo đảm một chuỗi thực tế tuân thủ.

Nếu sup|F̂−F|≤ε trên [0,D], sai lệch H tại a tối đa εa. Tích phân chênh lệch đạo hàm J giữa a* và â có trị tuyệt đối ≤(2+λ)ε|â−a*|. Do Ĵ(â)≤Ĵ(a*), suy ra J(â)−J(a*)≤(2+λ)εD. Không ước lượng hoặc giả định có sẵn ε nhỏ trên mẫu C.

Đường thực nghiệm với α cố định có bước αD, đổi hệ số góc ở α=z/D, 2z/D trong [0,1]. Đường trần B đổi ở B=z,2z,D nếu hợp lệ. Đoạn giữa hai nút là affine cả về MAE và mean h, còn mean h không giảm. Tại một ngân sách, nghiệm tốt nhất trên bốn đường (M3, Any × co, trần) được tìm từ các nút khả thi và nội suy chính xác điểm cắt. Không nội suy tần suất hay cực đại. Kết quả trên đích dùng nhãn và chỉ là mốc hồi cứu.

## 3. Ngân sách cứng với nhãn trễ (bổ sung hậu nghiệm)

Gọi β≥0 là mức hại bình quân cho phép từ khi bắt đầu đến từng thời điểm t=1,2,… . Lợi ích tháng tốt không bù trừ hại tháng xấu. Mỗi nhãn cũ j chưa kết thúc có khoảng khả dĩ [L_j,U_j]. Với s_j dương lấy zmin=L_j−b_j, với s_j âm lấy zmin=b_j−U_j. Hại tối đa còn khả dĩ là

    r_j(t)=[a_j−2[zmin]₊]₊.

Do h không tăng theo z, cực đại đạt ở đầu mút. Khi không dùng thông tin một phần, khoảng là [0,10000] nên r_j=a_j. Khi đã có nhãn, r_j=h_j. Không cần thông tin phân phối. Đặt R_t=sum_{j<t} r_j(t). Với nhóm mới chưa biết y, lấy

    a_t=min(D_t, [βt−R_t]₊).

Chứng minh bằng quy nạp. Ban đầu R₁=0. Giả sử R_t≤βt. Tổng dự phòng sau hành động ≤βt. Các khoảng lồng nhau nên ở bước sau R_(t+1) không vượt quá tổng đó, kể cả khi nhận nhãn. Suy ra mọi tổng h thực tế tới t ≤βt. Khi miền khả dĩ là tích Descartes của các khoảng, cực đại tổng bằng tổng cực đại, và nhóm mới có thể có y=b. Vì vậy mọi bước lớn hơn phần ngân sách trống đều có thể vi phạm ngay tại t. Bước trên lớn nhất theo hướng đề xuất với lịch sử cố định dưới thông tin đó. Không có tuyên bố tối ưu MAE toàn kỳ. Nếu có ràng buộc chung giữa các nhãn, điều kiện vẫn đủ nhưng có thể bảo thủ. Khi có sửa dữ liệu phá khoảng, bảo đảm đòi hỏi nới khoảng trước hoặc chỉ dùng nhãn cuối bất biến.

Ở tuổi j của một nhóm Fannie, đếm d ca D3+ đã xảy ra, e ca thoát sạch và l còn theo dõi. Loại ca đã kiểm duyệt, đặt N=d+e+l. Nếu theo dõi nốt l khoản thì kết quả cực biên là d/N và (d+l)/N. Nếu một số ca tương lai mất theo dõi, bỏ chúng khỏi cả tử khả dĩ và mẫu số vẫn nằm trong khoảng. Dùng khi N>0, giữ [0,1] nếu thiếu thông tin. Sau mỗi kỳ khoảng chỉ thu hẹp. Nhân 10000 khi tính. Khoảng này phụ thuộc định nghĩa biến cố, không đòi hỏi mọi trạng thái cực biên đều khả thi vật lý. Với Freddie không có luồng sớm, chỉ giữ toàn bộ bước hoặc chờ nhãn cuối.

Đối chứng cap dùng a≤β mỗi tháng. split13 cho 13 sổ riêng theo chỉ số tháng modulo 13, đến lượt tiếp theo đã nhận nhãn trước. Mỗi sổ có β cho mỗi lượt, trừ tổng h đã biết trong sổ. Cộng 13 bất đẳng thức tới đúng thời điểm hiện hành cho cùng trần βt. Quy tắc gộp dùng chung tiền dự phòng (đơn vị bp). Cả ba cùng thỏa trần bình quân lũy kế, chỉ cap tự có trần tháng β. Không suy ra bảo đảm trên mọi cửa sổ trượt, trên Brier hay từng khoản vay.
