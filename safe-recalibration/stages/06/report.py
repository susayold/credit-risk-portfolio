from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor as color
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import A4
import json
from collections import Counter
for name,t in [('P','400Regular'),('B','700Bold')]:
    pm.registerFont(TTFont(name,f'/usr/share/fonts/truetype/artifacts/ibm-plex-sans/IBMPlexSans_{t}.ttf'))
pm.registerFontFamily('P',normal='P',bold='B')
W,H=A4
c=canvas.Canvas('Giai_doan_6_Tham_dinh_novelty.pdf',pagesize=A4)
c.setTitle("Thẩm định tính mới của các định lý")
c.setSubject('Phản ví dụ, đối chiếu toàn văn và giới hạn học trực tuyến')
c.setAuthor("Nghiên cứu định lượng • 28.12.2026")
L=42; R=W-L; M=R-L
ink='#142F47'; teal='#006D68'; rust='#B44926'; grey='#47637B'; mist='#EBF5F4'; light='#F3F6F8'
def box(x,y,w,h,col):
    c.setFillColor(color(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def label(x,y,s,sz=10,b='P',col=ink,right=False):
    c.setFont(b,sz);c.setFillColor(color(col));(c.drawRightString if right else c.drawString)(x,H-y,s)
def block(s,w=M,sz=11,lh=15.7,col=ink,b='P',x=L,y=None,draw=True):
    a=Paragraph(s,ParagraphStyle('a',fontName=b,fontSize=sz,leading=lh,textColor=color(col),splitLongWords=True))
    h=a.wrap(w,1000)[1]
    if draw:a.drawOn(c,x,H-y-h)
    return h
def p(s,sz=11.9,lh=18.6,sp=11,col=ink):
    global t
    t+=block(s,sz=sz,lh=lh,col=col,y=t)+sp
def head(s):
    global t
    t+=6;t+=block(s,sz=14.5,lh=19,col=teal,b='B',y=t)+6
def call(s):
    global t
    h=block(s,w=M-29,sz=11.6,lh=17.1,draw=False)+21
    box(L,t,M,h,mist);box(L,t,3,h,teal)
    block(s,w=M-29,sz=11.6,lh=17.1,x=L+15,y=t+9.4);t+=h+12
def start(n,key,title,sub):
    global t,num
    num=n;box(0,0,W,5,teal);label(L,35,'NGHIÊN CỨU TÍN DỤNG     /     '+key.upper(),9,'B',teal);label(R,35,'28.12.2026',9,'B',grey,True)
    t=53;t+=block(title,sz=23.5,lh=29.5,b='B',y=t)+7
    p(sub,11,15.2,14,grey)
def end():
    print(num,round(t), 'limit 790')
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Dự báo tín dụng với nhãn trễ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    08',9,'B',teal,True);c.showPage()
def table(rows,weights,sz=10.4,lh=14,py=7):
    global t
    for i,row in enumerate(rows):
        sizes=[M*w/sum(weights) for w in weights]
        h=max(block(a,w-16,sz,lh,b='B' if j==0 or not i else 'P',draw=False) for j,(a,w) in enumerate(zip(row,sizes)))+py*2
        box(L,t,M,h,ink if i==0 else (light if i%2 else '#E7EFF3'))
        x=L
        for j,(a,w) in enumerate(zip(row,sizes)):
            block(a,w-16,sz,lh,'#FFFFFF' if not i else ink,'B' if j==0 or not i else 'P',x,t+py-0.65);x+=w
        t+=h+1
    t+=10
def ref(url,s):return '<link href="'+url+'" color="#006D68"><u>'+s+'</u></link>'
import pandas as pd,numpy as np
def fmt(x,n=2):return ('%.*f'%(n,x)).replace('.',',')
def line(x,y,X,Y,col,lw=.6):
 c.setStrokeColor(color(col));c.setLineWidth(lw);c.line(x,H-y,X,H-Y)
def dot(x,y,col,r=3):
 c.setFillColor(color(col));c.circle(x,H-y,r,fill=1,stroke=0)
def get(s):return pd.read_csv('out/'+s+'.csv')
from pathlib import Path
idx=pd.read_csv('Doi_chieu.csv').set_index('file')
def cite(k,name):return ref(idx.loc[k+'.pdf','url'],name)
def para(s):p(s,11.6,17.3,10)
start(1,'Giai đoạn 6    /    Kết luận phản biện','Tính mới còn lại sau khi đối chiếu','Thẩm định các định lý về dự phòng khi nhãn đến trễ. Đối chiếu bằng chứng công bố, thử phản ví dụ và kiểm tra lại hiệu năng trên dữ liệu của giai đoạn 5.')
call('<b>Chưa nên nộp Q1 với tuyên bố hiện tại.</b> Phần đáng phát triển là điều kiện học được dưới ngân sách phần hại dương ở mọi mốc, khi cả lợi ích và hại đều do cùng một nhãn quyết định. Cần thẩm định độc lập xem tổ hợp này vượt tới đâu so với các kết quả đã có.')
head('Ba phát hiện thay đổi đánh giá')
table([['Phát hiện','Hệ quả đối với bài báo'],['Hai chiến lược chi sớm và chi muộn đã có tiền lệ','Braverman và cộng sự, Phụ lục B, đã chứng minh cận dưới với hai chiến lược. Giữ lại cách xây dựng riêng cho sai số dự báo và việc bảo đảm thanh khoản khi trễ.'],['Các hệ số chính của cận trên đã biết','Hệ số 1/8, 1/4 và cận thay đổi trọng số xuất hiện trong Korotin và cộng sự. Phần cần bảo vệ là cách giới hạn chi phí đổi trọng số trên sổ dự phòng.'],['Trộn đều đã an toàn','Trộn đều có MAE thấp hơn trong cả 24 cấu hình cũ. Bản học trọng số giảm phần hại trung bình trong cả 24 cấu hình đó. Đây là đánh đổi, chưa có ưu thế toàn diện.']],[36,64],10.65,14.8,7)
head('Ứng viên đóng góp hẹp hơn')
para('Trong trò chơi xác định ở trang 5, với số chính sách hữu hạn cố định và độ lớn đề xuất bị chặn, điều kiện để có regret dưới tuyến tính trong trường hợp xấu nhất là cả trần số dư tính theo số tháng ngân sách và độ trễ đều tăng chậm hơn T. Chứng minh dùng cận trên được sửa và một họ cận dưới với đề xuất không đổi.')
p('Phạm vi gồm 27 PDF, 558 trang, kể cả phụ lục và nhiều phiên bản. Đã trích xuất và rà toàn văn bằng mã, đọc sâu các phần phát biểu, giả thiết và chứng minh sát nhất. Không xem mọi trang có cùng mức thẩm định. Số trang dẫn trong báo cáo tính từ đầu từng PDF. Đây là rà soát có mục tiêu, chưa phải tổng quan hệ thống.',10.4,15,3,grey)
end()
start(2,'Ma trận thẩm định    /    Giai đoạn 5','Định lý nào nên giữ làm đóng góp?','Đánh số theo tài liệu toán học giai đoạn 5. Độ mới và tính đúng được xét riêng. Việc không tìm thấy phản ví dụ không đủ để xác lập một định lý hoặc quyền ưu tiên.')
table([['Kết quả đã nêu','Kết quả rà soát','Cách dùng'],['§1. Regret gốc ≤ βT so với nền','Đúng và đạt được khi nền chính xác, bước β luôn gây hại. Cận trên là hệ quả trực tiếp của định nghĩa.','Ví dụ mở đầu'],['§2. Bất khả thi với hai chính sách','Không thấy lỗi trong điều kiện đã nêu. Ý tưởng hai nhánh có tiền lệ rất gần. Cơ chế đồng thời phát sinh hại và lợi ích kỳ vọng là phần cần phân biệt.','Giữ sau khi thu hẹp'],['§3. Sổ có trần H và hạng H × TV','Cộng từng phần trên cùng mốc đánh giá. Hệ số H đạt đúng ở ví dụ hai lượt. Kỹ thuật nền quen thuộc.','Bổ đề hỗ trợ'],['§4. Co trọng số để giữ mọi mốc','Bảo đảm hợp lệ khi các chuyên gia có thể phát lại trên cùng dữ liệu. Trộn đều cũng an toàn. Phản ví dụ bác bỏ trộn biến thiên tùy ý.','Giữ như một cấu trúc đủ'],['§5. Cận regret căn T','Hai số hạng Hedge suy trực tiếp từ kết quả có trước. Hạng co bước và cách ghép với sổ là phần thích nghi.','Không nhận riêng bậc căn T'],['§6. Cận dưới căn dT','Đổi biến affine đưa về bài toán khối dấu của Shamir và Szlak. Hằng số có thể lấy từ moment bậc bốn.','Trích dẫn như hệ quả'],['§IV. Hai sổ dự báo giống nhau','Chi hết là điều kiện đủ cho dự báo giống nhau. Chiều đảo sai. Có kiểm tra chính xác tại lần khác đầu tiên.','Giải thích kết quả thực nghiệm']],[26,52,22],10.45,14.2,6)
head('Bốn điều không nên viết trong abstract')
para('Tránh tuyên bố lần đầu có bảo đảm an toàn và regret dưới tuyến tính, lần đầu chứng minh giới hạn chi sớm hay muộn, đã tối ưu theo mọi tham số, hoặc cải thiện độ chính xác nhất quán trên dữ liệu độc lập.')
p('TV là nửa chuẩn L1 của hiệu hai vector trọng số. Một chuyên gia ở đây là một chính sách nhân quả, tự vận hành sổ giả định của mình từ đầu chuỗi.',10.4,14.5,4,grey)
head('Thử đảo điều kiện ở §IV')
para('Chọn d = 2, β = 1, D = 0,5 và z = 0. Dù còn dư, cả hai sổ đều chọn 0,5. Trong lưới riêng gồm 6⁴ chuỗi và ba độ trễ có 2.328 trường hợp trùng dự báo dù điều kiện chi hết không thỏa. Phát biểu gốc đã phân biệt đúng hai điều kiện này.')
end()
start(3,'Đối chiếu toàn văn    /    Cận dưới','Tiền lệ gần nhất nằm ở Phụ lục B','Các liên kết màu xanh mở tài liệu gốc. Mã tệp và định vị trang chi tiết có trong bảng Doi_chieu.csv kèm gói tài liệu.')
head('Hai tương lai giống nhau ở đoạn đầu')
para(cite('Knapsack','Immorlica và cộng sự')+' (Knapsack, tr. 4 và 33–40) dùng quyết định chi ngân sách ở nửa đầu khi chưa biết mức thưởng nửa sau. Cấu trúc thông tin này cũng có trong §2 giai đoạn 5. Chỉ thay bối cảnh sang tín dụng không tạo ra tính mới đáng kể.')
para(cite('Balance','Braverman và cộng sự')+' (Balance, Thm B.1, tr. 14–15) xét hai mẫu chi cùng tổng ngân sách. Khi khoảng cách vận chuyển giữa chúng là D, có họ bài toán với regret ít nhất bậc D/T. Như vậy, với D bậc T², hai chiến lược đã đủ tạo cận tuyến tính. Phần chứng minh cũng tách hai khả năng sau cùng một tiền tố.')
head('Vì sao chưa thể viện dẫn ngay định lý đó?')
table([['Đặc điểm','Thm B.1','Bài toán đang xét'],['Chi phí','Mua có chi phí xác định, thưởng thay đổi theo thời gian.','Chi phí là phần dương của sai số tăng thêm, biết sau d tháng.'],['Quan hệ với lợi ích','Một lượt mua có thể vừa tốn tài nguyên vừa có thưởng dương.','Hại dương và lợi ích dương loại trừ nhau trên cùng kết quả.'],['Điều kiện khả thi','Tổng ngân sách và các mẫu chi của đối chứng.','Tổng phần hại qua n tháng ≤ nβ tại mọi n, kể cả khi còn nhãn chờ.']],[23,37,40],10.3,14.4,5)
para('Thm 4.1 cùng bài yêu cầu thưởng không quá một hằng số nhân chi phí. Chọn bước a dương đúng hướng, z ≥ a. Khi ấy lợi ích bằng a và hại bằng 0. Ánh xạ trực tiếp thất bại. Một cách mã hóa khác vẫn có thể quy giản bài toán.')
call('<b>Đánh giá.</b> Điểm còn lại là tạo ra hai mức lợi ích trên mỗi đơn vị hại bằng nhãn ngẫu nhiên, rồi chứng minh chính sách có đủ số dư trong lúc chờ nhãn. Cần cho thấy bước này có giá trị kỹ thuật vượt phép chuyển mô hình.')
end()
start(4,'Đối chiếu toàn văn    /    Cận trên','Phần nào rút ra từ kết quả đã có?','Ký hiệu β là mức hại cho phép mỗi tháng, H là trần số dư, d là thời gian từ quyết định tới khi nhận nhãn. Mỗi tháng nhận nhiều nhất một vector mất mát.')
head('1. Tách phần Hedge ra khỏi chứng minh')
para(cite('Adaptive_Hedging','Korotin, V’yugin và Burnaev')+' (tr. 10–13, 19–24, 36–37) đã có Corollary 1, công thức (6) và Lemma 1, công thức (A.3). Đặt xác suất trước của mỗi chuyên gia bằng 1/K, độ rộng mất mát bằng 1, tổng độ trễ theo quy ước của họ không quá T(d−1). Ta thu được các hạng dưới đây.')
call('<b>log K / η + ηT/8 + ηT(d−1)/4</b><br/>Thay đổi TV trong mỗi lần cập nhật không quá η/4. Phần cần chứng minh thêm là chi phí đổi trọng số ảnh hưởng thế nào đến sổ hại dương và phải co bước bao nhiêu.')
head('2. Cận dưới theo độ trễ')
para(cite('ShamirSupp','Shamir và Szlak')+' (ShamirSupp, A.2, Thm 3, tr. 7–8) lặp một dấu ngẫu nhiên trong mỗi khối. Đặt w = 2a/β − 1. Với y = 0 hoặc β, b = 0, sai số là β(1 ± w)/2. Trừ hằng chung và đổi thang cho đúng họ mất mát tuyến tính ấy. Cần khớp lịch nhận nhãn ở biên khối.')
head('3. Kiểm tra bằng một đường chứng minh khác')
para(cite('StateJournal','Emek và cộng sự')+' (StateJournal, Def 1, Thm 4, tr. 9–12) trả chi phí khi chuyển sang chính sách có trạng thái. Với sổ dự phòng, trên một đoạn L lượt mỗi chuyên gia dùng tối đa Lβ + H. Tạm dùng dự báo nền trong ceil(H/β) lượt sau mỗi lần đổi cho phép bám chuyên gia mới. Khoản tiết kiệm đủ bù H.')
para('Ghép hai phân phối trọng số kế tiếp để xác suất thay chuyên gia bằng TV. Nhân số lần đổi kỳ vọng với giá mỗi lần nghỉ rồi cộng cận Hedge cho cùng bậc. Điều này làm yếu tuyên bố mới về tốc độ. Lịch phản hồi và trạng thái liên tục vẫn cần đối chiếu trước khi gọi đây là hệ quả trực tiếp của Thm 4.')
head('Cận phụ thuộc dữ liệu của §5')
para('Nếu độ rộng sai số đã chuẩn hóa là r ở lượt hiện tại, bổ đề Hoeffding thay 1 bằng r² trong hạng η/8. Mỗi nhãn trễ có độ rộng r’ làm trọng số thay đổi không quá ηr’/4, nên làm tăng mất mát trộn nhiều nhất ηrr’/4. Đây là bước tinh chỉnh trực tiếp. Phần riêng là cộng đúng giá co (1−ρ) nhân tổng bước trước khi co.')
end()
start(5,'Kết quả ứng viên    /    Chiều đủ','Khi nào học được mà vẫn an toàn?','Mô hình dự báo xác suất vỡ nợ tổng hợp theo tháng. Một điểm cơ bản (bp) bằng 0,01 điểm phần trăm. Hại được đo bằng phần tăng của sai số tuyệt đối, không phải tổn thất tiền tệ.')
head('Trò chơi cần công bố rõ')
para('Ở lượt t, chọn bước a từ 0 đến D theo hướng s của đề xuất so với nền b. Đặt z = s(y − b). Sai số là |a − z|. Hại là max(0, |a − z| − |z|). Mỗi lượt, dự phòng toàn bộ a đến khi nhận nhãn y trước quyết định t+d. Nhãn ngoại sinh, phản hồi đầy đủ. Đường dự báo và nhãn thuộc [0, 10.000] bp.')
para('Đặt β &gt; 0 cố định. Mức đề xuất tối đa M cố định, 11β ≤ M ≤ 10.000. Biết T, d và H trước. Có K ≥ 2 chính sách nhân quả cố định về số lượng, có thể mô phỏng. Tại mốc n, phí q bằng hại nếu đã biết nhãn, bằng a nếu còn chờ. Tính lại từng sổ từ 0, sau mỗi lượt lấy min(H, số dư cũ + β − q). Chỉ nhận chính sách có số dư luôn không âm.')
call('<b>Phát biểu để phản biện.</b> Trong trường hợp xấu nhất trên mọi tập chính sách nói trên và mọi chuỗi ngoại sinh, tồn tại người học luôn giữ tổng hại ≤ nβ ở mọi n và có regret kỳ vọng dưới tuyến tính khi và chỉ khi<br/><b>H / (βT) → 0   và   d / T → 0.</b>')
para('Regret là tổng sai số trừ tổng sai số của chính sách cố định tốt nhất nhìn lại. Chính sách đối chứng chạy từ đầu trên sổ riêng. Chỉ bắt buộc người học tuân thủ ngân sách ở mọi mốc. Nếu M ≤ β, trần H mất vai trò. Với một tập cụ thể gồm toàn chính sách giống nhau, regret có thể bằng 0 dù H rất lớn.')
head('Chiều đủ và sửa hệ số khi H tăng')
para('Cố định mốc n. Cộng từng phần trên sổ cho tổng phí trộn ≤ nβ + H nhân tổng TV giữa các trọng số kế tiếp. Dùng Hedge trên sai số đã biết, trừ mức nhỏ nhất cùng lượt rồi chia cho R = min(M, β + H). Đặt C = 1/8 + (d − 1)/4 + H/(4β), η = √(log K / (TC)).')
para('Co bước trộn theo ρ = 1 / (1 + Hη/(4β)). Tính lồi của hại và TV ≤ η/4 cho tổng phí ≤ ρ[nβ + (n−1)Hη/4] ≤ nβ. Giá co bước tối đa RT(1−ρ). Cộng với cận trang 4 cho regret ≤ 2R√(TC log K). Dùng R ≤ M giữ hệ số bị chặn kể cả khi H tăng.')
p('Xem PROOF.md, phần A–B. H là trần số dư còn lại sau mỗi lượt của đối chứng, không phải mức hại tối đa từng tháng của người học.',10.25,14.3,3,grey)
end()
start(6,'Kết quả ứng viên    /    Chiều cần','Biết trước đề xuất vẫn có thể thất bại','Thử loại bỏ bất lợi thông tin về đề xuất tương lai. Độ lớn đề xuất bằng 11β ở mọi lượt trong ví dụ về số dư. Chỉ các nhãn còn chưa biết.')
para('<b>Nếu độ trễ lớn.</b> Trong min(d,T) lượt đầu, đặt D = β và chọn chung một nhãn 0 hoặc β bằng đồng xu công bằng, nền 0. Không có tín hiệu sớm. Sau đó đặt D = y = 0. Đối chứng 0 và D đều khả thi. Regret kỳ vọng ít nhất β min(d,T)/2. Phần này riêng với ví dụ số dư.')
para('<b>Nếu d = o(T) nhưng H ≥ cβT trên một dãy con với c &gt; 0.</b> Lấy N là phần nguyên của min(T/3, H/(3β)). Đổi đơn vị để β = 1, nền 0, D = 11. Các nhãn trong khối ngẫu nhiên độc lập có điều kiện theo nhánh. Hai chuyên gia chỉ chi khi đủ số dư, cắt bước nếu thiếu.')
table([['Khoảng','Phân phối nhãn','Chính sách so sánh'],['Khối 1, N lượt','Luôn bằng 0.','Cả hai tích lũy ngân sách.'],['Khối 2, N lượt','0 với xác suất 6/17, còn lại 11.','E yêu cầu 17/3 mỗi lượt.'],['Khối 3, N lượt','Chọn đều hai nhánh. Nhánh 0 luôn ra 0. Nhánh 1 ra 0 với xác suất 3/11, còn lại 11.','L yêu cầu 11 ở cả hai nhánh. Ngoài khối của mình, E và L đều nghỉ.'],['Sau 3N','Luôn bằng 0.','Không phát sinh lợi ích.']],[20,46,34],10.15,13.6,5)
para('Với xác suất nhãn xấu p, tỉ lệ lợi ích kỳ vọng trên hại kỳ vọng là r = 1/p − 2. Gọi I là hại kỳ vọng của người học ở khối 2. So với E ở nhánh 0 được ít nhất 5N/3 − 5I/6 − ΔE. So với L ở nhánh 1 được ít nhất 5I/6 − ΔL. Hai hạng chứa I triệt tiêu khi lấy trung bình.')
call('<b>Cận dưới sau khi hoàn nguyên đơn vị</b><br/>E[regret] ≥ β [5N/6 − (ΔE + ΔL)/2]. Với yêu cầu m, lấy Δ = r m (2√(Np(1−p)) + d). PROOF.md dùng lần cắt cuối cùng và bất đẳng thức cực đại Doob để chặn phần mất do dự phòng. Khi T = 3N, H ≥ βT và d = o(T), hệ số giới hạn của cận là 5/18.')
para('Với d = 13 và T = 19.200, cận giải tích chia cho βT là 0,22655. Mô phỏng 2.000 lần ước tính vế so sánh trước khi chặn phần mất là 0,26676 (sai số chuẩn 0,00074). Với T = 300, cận giải tích còn âm. Đây là kiểm tra phép tính của đối chứng. Không suy ra regret thực trên danh mục.')
p('Hệ số 5/18 lớn hơn 7/36 của giai đoạn 5 trên họ ví dụ khác. Chưa có chứng minh tối ưu hằng số hay khớp hai cận theo H ở miền trung gian.',10.2,14.3,2,grey)
end()
start(7,'Phản ví dụ    /    Kiểm tra dữ liệu','Phần cải thiện đến từ đâu?','Giữ nguyên bảy chính sách của giai đoạn 5, độ trễ 13 tháng và H = 12β. So sánh bổ sung ở giai đoạn 6 giữ cùng mức co ρ để tách riêng tác dụng của thay đổi trọng số.')
head('1. Một phản ví dụ chỉ cần hai lượt')
para('Chọn d = H = β = 1, cả hai nhãn bằng nền và D đủ lớn. A chọn (1, 1), B chọn (0, 2). Hai sổ đều hợp lệ. Bắt đầu bằng trọng số đều rồi chọn hẳn B cho tổng hại 0,5 + 2 = 2,5. Phần vượt 0,5 đúng bằng H nhân TV. Dùng cập nhật Hedge thật của giai đoạn 5 cho tổng 2,1179 khi bỏ co và 1,7075 khi có co. Ngân sách là 2.')
para('Trọng số cố định luôn giữ ngân sách nhờ tính lồi. Nhưng nếu y = D = β và nền bằng 0 ở mọi lượt, trộn đều hai chính sách 0 và β có regret βT/2. Vì vậy, chỉ kiểm tra an toàn chưa đủ để đánh giá khả năng học.')
head('2. Thử bỏ phần học, giữ nguyên phần co')
p('Số cấu hình mà Hedge có co tốt hơn trộn đều có cùng hệ số co',10.6,14,9,grey)
for k,n in [('MAE thấp hơn',12),('Hại trung bình thấp hơn',2),('Cả hai cùng thấp hơn',0)]:
 label(L,t+11,k,10.5,'B')
 for j in range(24):box(L+151+12.3*j,t,10.6,12,teal if j<n else '#DEE7EB')
 label(R,t+11,f'{n} / 24',10.7,'B',teal,True);t+=21
t+=5
para('Trong 10 cấu hình, cả hai chỉ số đều xấu đi. So với trộn đều gốc, chỉ thêm hệ số co đã làm giảm hại và tăng MAE ở cả 24 cấu hình. Giới hạn bước ở β mỗi tháng tốt hơn Hedge có co trên cả hai chỉ số ở 9 cấu hình.')
table([['Bondora, β = 1 bp, 127 tháng','MAE (bp)','Hại TB (bp)','Hại đỉnh (bp)'],['Trộn đều','673,2310','0,4375','2,0250'],['Trộn đều cùng ρ = 0,86953','673,2509','0,3804','1,7608'],['Hedge có co','673,2548','0,3838','1,7322'],['Giới hạn bước ở β','673,1389','0,3780','1,0000']],[43,19,18,20],10.1,13.2,4)
para('MAE của Hedge có co trừ trộn đều gốc tại Bondora là +0,02374 bp. Khoảng bootstrap khối 12 tháng từ giai đoạn 5 là [−0,03594, 0,08191]. Chỉ 11/24 khoảng của so sánh gốc loại 0, chưa chỉnh đa kiểm định. Khoảng này không áp dụng cho đối chứng cùng ρ.')
p('Sáu chuỗi gồm Bondora, EE, FI, First, C và FM, mỗi chuỗi dùng β bằng 1, 5, 10, 25. Các mẫu có chồng lấn. Đây là phân tích hậu nghiệm trên dự báo cũ, không có thêm dữ liệu tín dụng độc lập.',10.2,14.2,2,grey)
end()
start(8,'Kết luận    /    Hướng gửi bài','Còn thiếu gì để nhắm Q1?','Phần có triển vọng nhất là một ranh giới lý thuyết cho khả năng học. Độ mới của ranh giới này còn phụ thuộc vào việc quy giản giữa các mô hình.')
head('Các công trình có thể khiến phản biện bác tính mới')
table([['Nguồn và trang PDF','Điểm trùng và khác biệt cần bảo vệ'],[cite('Network','Liang và Modiano')+'<br/>Cor 1–2, tr. 5, 7','Đã có điều kiện cần và đủ với W hoặc V tăng dưới tuyến tính để regret và lượng tồn đọng cùng dưới tuyến tính. Ở đây H giới hạn đối chứng, người học không được vượt ngân sách dù chỉ một mốc.'],[cite('WindowSupp','Liakopoulos và cộng sự')+'<br/>Phụ lục, tr. 4–7, 10–16','Đã giới hạn đối chứng bằng cửa sổ. Sổ của ta cho phép dùng Lβ + H trên một đoạn L lượt và đồng thời giới hạn theo từng tiền tố.'],[cite('DBQ','Wang và cộng sự')+'<br/>Thm 1–3, tr. 1–6, 13–16','Đã có hàng đợi chặn hai phía và phần vi phạm dương. Cần phân biệt kiểm soát tổng vi phạm với việc không bao giờ vượt nβ.'],[cite('COCO','Conservative OCO')+' và '+cite('Prudent','Prudent-Banker')+'<br/>Tr. 4–9 mỗi bài','Bảo vệ theo chênh lệch với nền cho phép bù trừ. Trong mô hình đang xét, nếu sai số giảm 3 rồi tăng 3, chênh lệch ròng bằng 0 nhưng hại tích lũy bằng 3.'],[cite('Han_Yang_CP_LV','Han và Yang')+'<br/>Tr. 3–6','CP-LV là mốc ứng dụng về xác suất vỡ nợ và thay đổi chế độ. Cần đối chiếu thêm lý thuyết học trực tuyến để xác lập tính mới toán học.']],[35,65],10.35,14.2,5)
head('Tiêu chí tiếp tục')
para('<b>Về lý thuyết.</b> Ưu tiên kiểm tra một phép quy giản hoàn chỉnh từ mô hình hàng đợi hoặc chuyển chính sách. Nếu phép quy giản bao trùm cả hai chiều, hạ phát biểu thành hệ quả. Nếu còn khoảng trống, tìm hai cận khớp theo H khi d nhỏ và H/β tăng nhưng H/(βT) tiến về 0. Đây là mục tiêu nghiên cứu, chưa phải kết quả.')
para('<b>Về tín dụng.</b> Khóa giao thức trên một nguồn chưa dùng. So sánh trộn đều cùng ρ, giới hạn bước và Hedge ở cùng mức hại. Định trước mức cải thiện có ý nghĩa kinh tế và báo cáo khoảng tin cậy theo thời gian. Chỉ theo đuổi tuyên bố ứng dụng nếu có lợi ích bền vững.')
call('<b>Quyết định hiện tại</b>  •  Tiếp tục nhánh lý thuyết có điều kiện. Hoãn gửi Q1. Chưa có cơ sở tuyên bố ưu tiên tuyệt đối hoặc dự đoán xác suất nhận bài.')
p('Kiểm tra hữu hạn gồm 21.609 cấu hình chuỗi dài 4, 86.436 mốc và 160 lần thử mã cũ. Không phát hiện vi phạm bảo đảm có co. Lưới năm chính sách cũng không bắt được lỗi bỏ co ở trang 7. Thử số không thay thế chứng minh. Xem audit.py, PROOF.md và Doi_chieu.csv.',10.2,14.1,0,grey)
end()
c.save()
