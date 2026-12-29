# GD21 · Phản biện trước khi nộp JMLR

29/12/2026 · Bản thảo 35 trang · 16 kết quả đánh số · 21 tài liệu trích dẫn

**Khuyến nghị hiện tại là sửa lớn trước khi gửi.** Giữ JMLR làm mục tiêu. Bản thảo đủ cụ thể để gửi cho một nhà nghiên cứu online learning đọc. Chưa có người phản biện bên ngoài, chưa xác minh ưu tiên học thuật trên toàn bộ văn liệu và chưa đủ thông tin tác giả để nộp. Kết quả dưới đây là kiểm tra nội bộ có AI hỗ trợ. Việc độc lập nằm ở cách suy luận và mã kiểm thử. Không có đánh giá của JMLR.

## 1. Thử bác bỏ phép quy giản GD20

Bài toán sửa đề xuất dùng lợi ích g(a)=|z|−|z−a|, phí ℓ(a)=max(0,−g(a)). Dự phòng bằng cả hành động khi chưa có nhãn. Tại mỗi lượt đề xuất v có thể tiêu vượt thu nhập. Đánh giá người sửa bằng phần lợi ích mất so với chính v. Bài toán chuyên gia có chuẩn so sánh khác.

### Cách cũ có lỗi vòng lặp xác suất không?

Trong GD20, trung bình b̄ được xác định bởi các bit ảo đã gán xác suất trước hành động. Chỉ sau khi quan sát nhãn mới đặt q=ℓ(a)/b̄, quy ước 0 nếu b̄=0. Cố định đường dữ liệu thật rồi mới điền các q chưa quan sát. Phân phối tích cuối cùng không làm đổi biên của các tọa độ cũ. Từng hành động nhị phân độc lập với bit của chính lượt đó dưới luật ảo này. Dù các nhãn thật tương quan với lịch trễ, chứng minh không cần chúng độc lập. Ở nhánh chịu phí, bất đẳng thức còn lại cần 2q≤1+v/m, suy từ q≤v/m≤1. Chưa tìm thấy lỗi dưới giả thiết đã ghi.

Mã mới tính lại từng biên từ phân phối tích cuối trên 6.564 đường đến bốn lượt, có trung bình bằng 0, nhãn chưa về, ngoài miền và về đảo thứ tự. Mã dùng phân số chính xác và không gọi bộ giải GD20.

### Chứng minh mới chỉ cần một bit

Gọi b là hành động của chính sách nhị phân khi đề xuất luôn là m. Đặt δ=m−b. Thực hiện a=max(0,v−δ). Khi nhãn về, báo bit X=1 nếu g(a)<0, ngược lại báo 0. Với nhãn chưa về, chỉ điền bit khi phân tích sau cùng.

* Khi chưa có nhãn, a≤b. Khi có nhãn, ℓ(a)≤Xb. Từng khoản dự phòng và từng khoản phí thật đều được chặn.
* Nếu X=0, tính Lipschitz cho g(v)−g(a)≤δ. Nếu X=1 thì a>2 max(z,0) và v−a=δ. Trên đoạn này lợi ích giảm đúng một đơn vị cho mỗi đơn vị hành động. Do đó g(v)−g(a)=−δ.
* Cộng theo từng đường thật cho g(v)−g(a)≤(1−2X)δ ở mỗi lượt và giữ đủ ngân sách ở từng tiền tố. Chiều ngược lại do các đề xuất m và nhãn 0,m là tập con của trò chơi thật.
* Khử ngẫu nhiên trong trò chơi nhị phân bằng trung bình theo hạt giống trên cùng lịch sử ngoại sinh. Phí và lợi ích là tuyến tính khi cố định các bit. Mô phỏng lại đường riêng của mỗi hạt giống trước khi lấy trung bình. Phép biến đổi không cần biết lịch tương lai.

Vì thế với **cùng thông tin ban đầu**, một chính sách đáp ứng đồng thời các cận cho cả họ lịch trong trò chơi thật tồn tại khi và chỉ khi điều tương tự đúng trong trò chơi nhị phân. Điều này không chứng minh có một chính sách đạt đúng mọi giá trị tối ưu riêng khi biết lịch. Một bit vẫn phải đi cùng chỉ số lượt và thời điểm trả nhãn. Bản thân việc tìm chính sách nhị phân tối ưu có thể cần cây lịch sử lớn.

### Tính duy nhất có điều kiện và phản ví dụ

Nếu đòi cả ba bất đẳng thức trên từng lượt với một bit, z=m ép a≥v−δ. Nếu a>0 thì z=0 buộc bit xấu, suy ra a≤v−δ. Khi a=0 cận dưới buộc v≤δ. Hành động được xác định duy nhất trong lớp phép biến đổi cục bộ này. Điều này không cho tính duy nhất của chính sách minimax.

Ví dụ m=3, v=b=2. Hành động đúng bằng 1.

| Biến thể bị bác bỏ | Chứng cứ |
|---|---|
| Chơi min(v,b) | z=0 cho chênh lệch 0, bit xấu đòi ≤−1 |
| Chơi vb/m rồi gán bit cứng | z=0 cho −2/3, vẫn lớn hơn −1. GD20 dùng xác suất mềm nên tránh được lỗi này |
| Luôn bỏ lượt | z=3 cho chênh lệch 2, vượt 1 |
| Mở rộng cho mọi lợi ích lõm Lipschitz | Giữ hai cực ±a và thêm kết quả có lợi ích −a/2. Phí 1/2 ép bit xấu nhưng mất lợi ích −1/2>−1 |

### Kiểm tra định lượng

| Phép thử | Kết quả |
|---|---|
| 59.590 hành động ứng viên, kể cả hành động lớn hơn đề xuất | 2.316 cặp đề xuất và hành động nhị phân trên các lưới, mỗi cặp chỉ có một nghiệm |
| 174.138 kiểm tra theo nhãn trên lưới | Đạt bất đẳng thức cục bộ |
| 153 lịch rút gọn, T từ 1 đến 5, m thuộc 2, 2,5 và 3 | 2.896.794 đường và 3.475.602 cạnh đạt cả điều kiện thu phí lẫn lợi ích |
| Bellman hữu tỉ với nhãn về ngay lượt sau | 30 giá trị, cả 15 trường hợp giao với LP GD20 đều trùng từng phân số |
| Projected gradient với T=9 | 1.536 đường nhị phân đạt kiểm tra cận động và bất đẳng thức theo giá |

Các đường dài dùng một quy tắc nhị phân tiêu tối đa số dư và sáu cặp đầu vào mỗi lượt. Bộ thử không liệt kê mọi chính sách. Với m=3, T=10, Bellman cho 2053025790762277/376321804140750 ≈ 5,45550581. Đây là giá trị hữu hạn, khác c₃T≈1,0102. Thuật toán projected gradient cho chi phí lớn nhất 18,3041 khi m=3, T=9, trong khi tối ưu là 5,2276. Cùng bậc tiệm cận không bảo đảm số nhỏ ở chân trời ngắn.

## 2. Tính mới nhìn từ các công trình gần nhất

Tra cứu ngày 29/12/2026 theo nhóm bài toán temporal feedback graphs, arbitrary delays, delayed OCO, replenishable knapsacks, conservative learning, hard prefix constraints, constrained approachability, absolute loss, dynamic regret và budget pacing. Đối chiếu phát biểu hoặc chứng minh liên quan trong các PDF. Hồ sơ riêng có 28 PDF, gồm 21 bài được dẫn và 7 bài để đối chiếu hoặc lưu từ GD20. Phạm vi đọc thay đổi theo tài liệu, không coi toàn bộ 28 bài là đã được kiểm từng dòng. Bảng references.csv lưu phiên bản, vị trí và mã băm. Một số tài liệu năm 2026 là preprint. Không tìm thấy phát biểu trùng khít trong nhóm này không chứng minh ưu tiên toàn cầu.

| Nguồn và điểm đối chiếu | Có thể khôi phục được gì | Phần còn phải chứng minh |
|---|---|---|
| [Gatmiry–Schneider 2024](https://proceedings.mlr.press/v247/gatmiry24b.html), ĐL 3, 4, 15 và §4 | Với lịch biết trước, bỏ lượt ngoại tuyến và dùng order cover đã cho cận trên không ngân sách đến hệ số 2. Xem §2 bản thảo | Một chính sách nhân quả dùng chung, cận dưới chặn riêng từng khoảng theo k, sổ dự phòng |
| [Li–Li 2026](https://arxiv.org/abs/2612.33697v1), ĐL 1, 3 | Mô phỏng qua tổng biến phân và hiện tượng đảo hướng trên đồ thị cố định. Có cùng ý tưởng so sánh thông tin | Phải xử lý lịch không báo trước, quan sát tồn tại sau khi về và hành động bị ràng buộc theo lịch sử. Kết quả tổng quát trên đồ thị không tự suy ra ba miền |
| [Ryabchenko–Attias–Roy](https://arxiv.org/abs/2602.02634v2), ĐL 5.2 và Hệ quả G.2 | Quy giản thành regret kèm phạt chuyển động. Mô hình này là đối thủ trực tiếp cho phần không ngân sách | Ví dụ khối ở §2 chỉ tách được cận bỏ lượt theo tổng độ trễ. Chưa loại trừ chọn thuật toán cơ sở tinh hơn ở ĐL 5.2 |
| [Capacity-constrained OCO](https://arxiv.org/abs/2606.11711v2), §3,5 và [scheduling](https://arxiv.org/abs/2503.19856v2) | Giới hạn số phản hồi có thể theo dõi, đặt trọng số khi trễ | h ở đây là tiền chuyên gia được giữ lại. Hai bài toán có thể độc lập thay đổi hai loại giới hạn |
| [Braverman và cộng sự 2025](https://arxiv.org/abs/2503.14796v1), [2026](https://arxiv.org/abs/2610.11074v1), giả thiết 2.1, ĐL 4.6, 5.5 | Tái tạo được subpacing trên sổ cố định và ý tưởng bước ngẫu nhiên. Với K cố định và m cách xa 2, một số bậc trùng nhau | Định lý 4.6 có phần dư theo điều kiện, Định lý 5.5 đòi pacing mạnh hơn. Các MĐ 12 và 14 chỉ bác phép đổi trực tiếp. MĐ 16 chỉ cản cộng hai cận riêng, vẫn có thể bù trừ bằng lợi vượt chuẩn |
| [Wu và cộng sự](https://proceedings.mlr.press/v48/wu16.html), [conservative OCO](https://doi.org/10.1007/978-3-030-86486-6_2), [Prudent-Banker](https://arxiv.org/abs/2605.23351v1) | An toàn so với chính sách nền và học có phản hồi trễ | Cộng lợi nhuận có thể bù lỗ trước khi kiểm tra. Ở đây điểm tốt chỉ giải phóng dự phòng. Chuỗi lợi ích +1,−1 cân bằng nhưng phí dương bằng 1 |
| [Sarkar–Sinha 2026](https://proceedings.mlr.press/v306/sarkar26c.html), ĐL 2, [Supantha–Sinha](https://proceedings.mlr.press/v313/supantha26a.html), ĐL 14, [Liakopoulos và cộng sự](https://proceedings.mlr.press/v97/liakopoulos19a.html) | Ràng buộc dài hạn, cumulative constraint violation hoặc lớp so sánh khả thi theo cửa sổ | Phí (0,2) hợp lệ khi trữ được một tín dụng, nhưng tổng phần dương của phí trừ một bằng 1. Ngược lại cận vi phạm dưới tuyến tính có thể cho phép bội chi ở tiền tố đầu |
| [Bernasconi và cộng sự](https://arxiv.org/abs/2306.08470v1), ĐL 4.1 | Tiêu thụ tài nguyên có hoàn lại trong bài toán bandit | Bảo đảm cạnh tranh nhân trong trường hợp đối kháng không trực tiếp cho cận regret cộng với hoàn phí chưa biết |
| [Rakhlin–Sridharan–Tewari](https://jmlr.org/papers/v16/rakhlin15a.html), ĐL 8 và MĐ 9 | Bỏ mất mát Lipschitz khỏi một cận độ phức tạp tuần tự | Cần giữ đồng thời phí thật, dự phòng và chênh lệch lợi ích, đồng thời chuyển nguyên chính sách khi lịch chưa biết |
| [Fournier và cộng sự](https://arxiv.org/abs/1712.00781v1), ĐL 3 và [Zinkevich 2003](https://www.cs.cmu.edu/~maz/publications/ICML03.pdf), ĐL 2 | Hệ số dẫn đầu khi nhãn về ngay xuất hiện từ một bài toán phản hồi tĩnh, rồi dùng projected ascent cho sai số O(√T) | Sai số phụ thuộc từng lịch ẩn, mô phỏng một bit, và ràng buộc lúc phát hành vẫn cần lập luận riêng |

### Hai phép quy giản làm giảm mức novelty

**Order cover.** Đặt U(S) là cực đại tổng căn khối lượng các khoảng giữ lại. Đổi min–max trên trọng số giữ mềm rồi làm tròn tại 1/2 cho Γₖ ≤ min_S(T−|S|+√k U(S)) ≤ 2Γₖ. Đây là lý do không quảng bá cận trên ngoại tuyến như đóng góp trung tâm. Nếu nhân thẳng √k vào toàn Γ₁ còn có thể sai bậc, như ví dụ T=n⁴ ở §2.

**Hệ số sửa đề xuất.** Với xác suất bit xấu q, chọn b để tối thiểu (1−2q)(m−b) với qb≤1. Miền khó là 1/m≤q≤1/2, cực đại tại q=1/√(2m). Giá trị là (√m−√2)². Để có cận hữu hạn khi nhãn về ngay, dùng projected ascent với bước 1/√T trên [0,m]. So sánh với chuỗi giá m cho đến lượt n rồi bằng 0. Tổng dịch chuyển tối đa m. Cận dynamic regret cộng điều kiện ở lần bỏ lượt cuối cho sai số O(√T). Đây là một quy giản thực sự cho trường hợp riêng, không có bằng chứng Zinkevich đã phát biểu trò chơi này.

### Phần đáng nhấn mạnh nhất

Với k=floor(log₂ K), m=2+ε, ứng viên đóng góp chính là cận hai phía đồng thời theo từng lịch

    Γₖ(d) + min{ε²T, ε h √k, ε^(3/2) √(hT)}.

Một chính sách không cần biết T hay lịch đạt cận này bằng hành động hữu tỉ và ngân sách đúng từng tiền tố. Trường hợp K=2, h=T^(3/4), ε=T^(−1/8) và nhãn về ngay cho bậc T^(5/8), tách khỏi T^(3/4) của một số cận chuyển đổi trực tiếp. Phép quy giản một bit nên là kết quả phụ có phát biểu chính xác. Không gắn nhãn “đầu tiên”, không tuyên bố loại trừ toàn bộ hướng pacing.

## 3. Đánh giá như một người phản biện khó tính

**Tính đúng.** Chưa phát hiện phản ví dụ cho phát biểu gốc trong phạm vi mô hình. Tệp AUDIT.md có từng kết quả, số dòng GD20, điều kiện biên và các bước dùng chung. GD21 thêm kiểm tra entropy theo pha cho phần hậu nghiệm của Bổ đề 3. Việc lấy kỳ vọng năng lượng sau khi chặn theo mức Γ tránh giả định sai rằng độ trễ độc lập với nhãn. Hai hướng cận trên vẫn cùng dựa vào kiểm soát dịch chuyển và so sánh tiền tố. Nếu một bổ đề chung sai thì sự trùng nhau của hai hướng không cứu được kết luận.

**Mức đóng góp.** Ứng viên mạnh nhất là Định lý 2 kết hợp 10 và 13. Rủi ro lớn nhất là người đọc tìm ra quy giản đồng thời từ một phương pháp pacing và một cận drift tinh hơn. Không dùng Mệnh đề 16 như định lý bất khả thi với mọi thuật toán. Tính đa thức theo số bit không đồng nghĩa triển khai nhanh trong mọi trường hợp.

**Ưu tiên đọc độc lập.** Đề nghị người đọc tự dựng lại ba điểm trước khi xem lời giải của tác giả.

1. Bổ đề 7 và 9, nhất là khoảng bị kiểm duyệt ở biên pha và hai bước sau khi năng lượng đạt ngưỡng.
2. Định lý 10, thứ tự cập nhật trọng số trước hoàn phí, sai lệch giữa giá khi phát hành và lúc trả theo lô, cùng phép triệt tiêu ở miền giữa.
3. Định lý 13, độ dài mẫu số sau khởi động lại và độ chính xác của giá dùng trong quyết định rời rạc.

**Quyết định nộp.** Nên gửi bản này cho người đọc chuyên môn trước. Đây là khuyến nghị khoa học của đợt rà soát. Hồ sơ còn thiếu tên thật, địa chỉ và email liên hệ, xác nhận tác giả, công bố trùng lặp, tài trợ nếu có và kiểm tra xung đột của những người được đề cử. Hướng dẫn JMLR ở https://www.jmlr.org/author-info.html lưu ý bài trên 35 trang có thể khó tìm người phản biện. Bản hiện tại 35 trang kể cả phụ lục, cần đếm lại sau khi thêm thông tin thật. Không có tệp nào được gửi cho tạp chí hay người phản biện.

## 4. Tái lập và giới hạn

Ngày chạy lại GD21, năm script của GD16–GD20 đều trả mã 0 trong bản sao riêng. Các bảng thời gian cũ được tính lại từ dữ liệu lưu, không chạy lại benchmark phần cứng. GD21 dùng Python chuẩn, kiểm tra chính xác bằng số nguyên và phân số. Thử nghiệm projected gradient là kiểm tra bổ sung sau kế hoạch ban đầu. Xem README.md để tái lập. Không có đợt đánh giá tín dụng ngoài mẫu mới. Không sử dụng những kết quả trên để kết luận hiệu quả cho vay thực tế.
