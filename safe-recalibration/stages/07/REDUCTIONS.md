# Đối chiếu và các phép quy giản • 28/12/2026

Tham chiếu theo tên PDF và trang vật lý. Kho PDF kèm chỉ mục riêng. Kiểm tra có mục tiêu, không chứng nhận quyền ưu tiên hoặc thay thế phản biện.

## 1. Quy giản đủ để có chiều trên của GD6

Dùng đơn vị β như PROOF.md. Chia thời gian thành khối dài b≥δ, đệm khối cuối bằng bước 0. Chính sách bỏ qua khối đầu và từ khối hai dùng phân phối cố định w_j trong từng khối để trộn các chuyên gia đang chạy, nhân bước với ρ=b/(b+h). Các chuyên gia vẫn nhận đúng dữ liệu, có lịch sử riêng và không bị khởi động lại. Bất kể mốc n, lấy toàn bộ vector q tính theo mốc ấy. Cộng sổ có trần cho mỗi đoạn dài s≤b suy ra tổng phí của từng chuyên gia không quá s+h. Tính lồi cho tổng phí người học trong bất kỳ phần đầu nào của một khối hoạt động không quá ρ(b+h)=b. Sau khối nghỉ, tới giữa khối j≥2 đã phát hành tối đa j−1 khối hoạt động, hết nhiều nhất (j−1)b≤n. Đây là an toàn cả khi chưa có nhãn, không cần thuật toán học nào đặc biệt.

Tính tổn thất khối từng chuyên gia, trừ min rồi chia mb. Tại đầu khối j đã biết toàn bộ khối j−2 vì δ≤b. Tách hai bản sao Hedge cho khối chẵn và lẻ, mỗi bản chỉ nhận phản hồi vào trước lần dùng tiếp. Với J=ceil(T/b), dùng cả khối nghỉ như một lượt ảo có mất mát được cập nhật. Cộng hai cận Hedge cho giá so với chuyên gia cố định ≤mb√(J log K) (dùng η=sqrt(16 log K/J), tổng 2 log K/η+ηJ/8). Chi phí bỏ khối đầu ≤mb, giá co ≤mT h/(b+h). Tổng cộng

    R_T/β ≤ m[b + b√(ceil(T/b) log K) + T h/(b+h)].

Nếu h=o(T), δ=o(T), lấy b=min(T,max(δ,1,ceil((h²T)^(1/3)))) cho b=o(T), h/b→0. Đã đủ để suy ra chiều học được của GD6 bằng kỹ thuật cơ bản. Cận điển hình theo h là T^(2/3) h^(1/3), kém cận GD7. Chiều bất khả thi vẫn cần ví dụ khó trong lớp tín dụng. Đây là một phép quy giản một chiều. Không quy giản được toàn bộ định lý chỉ bằng cách gọi Hedge.

## 2. Quy giản đại số về Braverman và cộng sự 2026

Pacing.pdf, tr. 7, 12–16, 18, 20–24, 26–28, 33–35. Chuẩn hóa cả chi phí và ngân sách theo m nếu cần miền [0,1]. Đặt b_t=1 trước khi chuẩn hóa và dùng hại cuối làm chi phí. Đặt S_t=−c_t, c_t là số dư sau quyết toán. Khi đó

    S_t = max(−h,S_{t−1}+l_t^E−1),  S_t ∈ [−h,0].
    f_t = 1+S_t−S_{t−1} = max(l_t^E,1−S_{t−1}−h).

Đúng là thao tác tăng chi phí ở Bổ đề 5.2. Do 1−(f_t−l_t^E) nằm trong [0,1], dãy chi phí gốc có chênh lệch cộng dồn bị chặn bởi h với một lịch không lớn hơn 1. Đây là subpacing theo định nghĩa của họ. Khẳng định này một chiều. Một lịch có thể chi ngay 2 ở lượt đầu và thỏa bán kính 1 quanh lịch 1, vẫn vi phạm ngân sách lượt đầu của ta.

Hàm thế ở công thức (8) của họ với một tài nguyên có dạng R·w + λv(Y−w·S) trừ hai số hạng chính quy hóa. Chọn S=−c, Y=P−t, thay Y bằng Y+B và entropy của biến giá bằng A v²/2 cho đúng hàm thế ở GD7. Đây là sự kế thừa trực tiếp về cấu trúc. Bản không trễ tương ứng với phần lõi của thuật toán 3 trước khi dừng. Độ trễ δ được tính bằng độ dịch cực đại trong PROOF.md chứ không cho biết chi phí sớm hơn. Chi phí thật của bước trộn có thể thấp hơn chi phí trộn tuyến tính, Jensen đủ cho bất đẳng thức một chiều.

**Ba phép áp dụng trực tiếp gặp trở ngại.**

1. Định lý 4.6 đảm bảo tổng ngân sách. Dừng khi sắp hết toàn bộ ngân sách T vẫn cho phép chi 2 ở lượt đầu. Chạy lại từ đầu với từng T=n không tạo ra một chuỗi quyết định duy nhất khả thi cho mọi n.
2. Thuật toán 5 và Định lý 5.5 kiểm soát độ lệch theo W, có hạng Vmix theo giả thiết 2.1. Xét d=1, h=1. Lặp cặp (a,z)=(1,1),(2,0) khi đủ tiền và cắt bước theo sổ ngoài chuỗi này. Sổ thực lần lượt bằng 1 rồi 0. Hại là 0 rồi 2, lợi ích +1 rồi −2. Không có phần tràn, nên f cũng bằng 0 rồi 2. Với bất kỳ α hữu hạn, ở mọi lượt lẻ cần ε≥1 cho g≤αf+ε. Tổng ε tuyến tính. Dịch lợi ích lên để không âm cũng không chữa được ánh xạ này. Ngoài ra, hành động rỗng sau dịch không còn đồng thời có thưởng và chi phí bằng 0. Do đó cận trực tiếp có thể vô dụng.
3. Cộng một hằng số vào chi phí của mọi hành động tích cực rồi điều chỉnh đường ngân sách cho khớp sẽ phải xử lý riêng hành động rỗng. Nếu hành động rỗng không bị tính phí này, những lượt bỏ qua làm giảm chi phí biến đổi nhưng không tạo ra phần tiết kiệm tương ứng trong bài toán thật. Ví dụ với ngân sách đổi thành 2 mỗi kỳ, phí đổi bằng 1+l khi hoạt động, một kỳ nghỉ rồi một kỳ hại 3 dùng 4 đơn vị mới, vẫn vi phạm ngân sách gốc 2. Không khẳng định không tồn tại mã hóa khác.

Trở ngại thực chất là biến sai số có lợi thành chi phí bằng 0, vẫn phải giữ mọi tiền tố và nhãn bị trễ. Mấu chốt thay thế là một đợt co đủ dài để tổng f của từng chuyên gia đảm bảo có giá trị tối thiểu, kết hợp với giá v bão hòa đúng cuối đợt. Điểm này cần thẩm định mới độc lập. Cận dưới theo khoảng cách ngân sách ở §6 vẫn là tiền lệ của ý tưởng chi sớm hay muộn, vì thế không nhận ý tưởng đó là mới.

## 3. Những hướng khác

- Network.pdf, Corollary 1–2. Mô hình hàng đợi cho phép tồn đọng dưới tuyến tính. Chuỗi làm tăng tồn đọng 1 rồi giảm về 0 có tồn đọng cuối 0, nhưng có thể làm vượt tiền tố đầu. Điều kiện cần và đủ có cấu trúc tương tự, chưa cung cấp giảm về cùng miền, cùng thông tin và lớp đối chứng.
- StateJournal.pdf, Definition 1, Theorem 4. Có thể bắt kịp sau khi đổi chính sách bằng cách bỏ ceil(h) bước, do giới hạn chi trên đoạn s là s+h. Cách này gợi ra giá mỗi lần đổi bậc mh và cận dạng căn hT khi h≥1. Cần kiểm tra lịch quan sát và trạng thái trước khi áp dụng định lý nguyên bản. Khi h=√T và d=1, căn hT là T^(3/4), còn cận GD7 là căn T.
- DBQ.pdf. Hàng đợi chặn và tổng vi phạm dương đã có tiền lệ. Một bảo đảm cho tổng vi phạm đến T không tự cho an toàn ở mọi tiền tố.
- Adaptive_Hedging.pdf và ShamirSupp.pdf. Phần phản hồi trễ của cận dưới là hệ quả cũ. Bài toán lợi ích và hại cùng phát sinh từ một nhãn vẫn cần phép dựng riêng ở chiều h.
- Balance.pdf, Thm B.1. Hai phương án chi có khoảng cách lớn là tiền lệ trực tiếp. Không thể gán tùy ý cả thưởng dương và hại dương cho cùng một bước trong bài toán này.

## 4. Mức độ đóng góp có thể bảo vệ

Phần mới ứng viên hẹp là cận khớp theo h,δ,T cho ràng buộc cứng ở từng tiền tố với phản hồi trễ đầy đủ và một phép điều chỉnh hàm thế bằng đợt co. Đây có thể bị đánh giá chỉ là mở rộng kỹ thuật của Pacing.pdf. Không nhận riêng cấu trúc hàm thế, thao tác điều chỉnh phí, tốc độ căn dT hay hình thức cần và đủ là phát minh. Mô hình nhãn tín dụng là một trường hợp đầy đủ thông tin, không suy rộng đến phê duyệt tín dụng có lựa chọn.
