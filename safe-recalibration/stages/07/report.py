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
c=canvas.Canvas('Giai_doan_7_Minimax.pdf',pagesize=A4)
c.setTitle("Cận minimax và co bước theo số dư")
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
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Dự báo tín dụng với nhãn trễ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    09',9,'B',teal,True);c.showPage()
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
def get(s):return pd.read_csv('results/'+s+'.csv')
from pathlib import Path
idx=pd.read_csv('Doi_chieu_GD7.csv').set_index('file')
def cite(k,name):return ref(idx.loc[k+'.pdf','url'],name)
import io
from reportlab.lib.utils import ImageReader
from matplotlib.mathtext import math_to_image
def eq(s,sz=15):
 global t
 f=io.BytesIO();math_to_image('$'+s+'$',f,dpi=270,format='png',color=ink)
 f.seek(0);img=ImageReader(f);w,h=img.getSize()
 scale=min((M-24)/w,sz*72/(10*270))
 box(L,t,M,h*scale+19,light);c.drawImage(img,L+(M-w*scale)/2,H-t-h*scale-9,w*scale,h*scale,mask='auto')
 t+=h*scale+28
def para(s):p(s,11.55,17.45,9)
def note(s):p(s,10.2,14.5,6,grey)
start(1,'Giai đoạn 7    /    Quyết định nghiên cứu','Cận minimax và co bước theo số dư','Hiệu chỉnh xác suất vỡ nợ khi nhãn đến trễ. Bản thẩm định gồm lập luận toán học, phép quy giản, mã thực nghiệm và kết luận về khả năng công bố.')
call('<b>Tiếp tục hướng lý thuyết. Hoãn nộp Q1.</b> Hai cận đã khớp về bậc trong bản chứng minh hiện tại. Thuật toán giữ ngân sách trên các phép thử, nhưng dữ liệu tín dụng chưa cho thấy việc co theo đợt mang lại lợi ích thực tế.')
head('Kết quả ứng viên')
eq(r'V_T=\Theta_{m,K}\!\left(\beta\min\left\{T,\ \frac{H}{\beta}+\sqrt{T\min(d,T)}\right\}\right)',16)
para('V là regret minimax, tức chênh lệch tổng sai số so với chính sách cố định tốt nhất khi người học làm tốt nhất có thể trước trường hợp xấu nhất. H là trần số dư của đối chứng, β là ngân sách hại mỗi kỳ, d là độ trễ và T là số kỳ. K và m là các hằng số được định nghĩa ở trang 2.')
table([['Vấn đề','Kết luận sau kiểm tra'],['Khớp hai cận','Cải thiện cận trên phụ thuộc căn của HT ở giai đoạn 6. Cận dưới ghép hai họ đầu vào và xử lý cả các kích thước hữu hạn.'],['Tiền lệ gần nhất','Braverman và cộng sự (2026) đã có cấu trúc hàm thế và mức phụ thuộc cộng theo độ lệch ngân sách. Khoảng trống hẹp hơn dự kiến.'],['Dữ liệu tín dụng','32 cấu hình, 3.952 lượt có lặp theo mức β. Không có đợt co nào với bảy chính sách gốc. Khi ép hai lịch chi khác nhau, 7 cấu hình có co, cả 7 giảm hại và tăng sai số.']],[27,73],10.75,15,7)
head('Phần cần được phản biện trước')
para('Kiểm tra xem bảo đảm cho mọi tiền tố với nhãn trễ có suy trực tiếp từ khuôn khổ năm 2026 qua một phép mã hóa khác hay không. Phần dễ bị phản biện nhất là mức độ mới của phép mở rộng.')
note('Bản làm việc ngày 28/12/2026. Kết quả toán học chưa qua phản biện độc lập. Tài liệu này không dự báo xác suất được nhận đăng. Các liên kết màu xanh đến bài nguồn. Chứng minh đầy đủ ở PROOF.md.')
end()
start(2,'Mô hình    /    Phạm vi của định lý','Ngân sách áp dụng ở từng tháng','Đơn vị tính trong chứng minh là β. Trong thử nghiệm, sai số được báo cáo bằng điểm cơ bản, viết tắt là bp. Một bp bằng 0,01 điểm phần trăm.')
head('Bước điều chỉnh và hại')
para('Từ dự báo nền b, đi theo hướng s bằng +1 hoặc −1. Chọn bước a trong đoạn từ 0 đến D/β, dự báo b + sβa. Cả đoạn dự báo thuộc [0, 10.000] bp. Nhãn y xuất hiện trước khi quyết định ở lượt t+d. Đặt z = s(y−b)/β. Lợi ích g và hại l bằng')
eq(r'g(a)=|z|-|a-z|,\qquad \ell(a)=\max\{0,-g(a)\}.')
para('Lượt làm tốt hơn nền không bù hại ở lượt khác. Hại là phần tăng sai số tuyệt đối. Chỉ tiêu này không đo thiệt hại tiền tệ. Để bảo đảm an toàn dù chưa biết nhãn, khóa toàn bộ a ngay lúc ra quyết định và chỉ ghi hại thực khi nhận nhãn.')
head('Hai ràng buộc khác nhau')
table([['Đối tượng','Ràng buộc'],['Người học','Tổng hại thực không vượt n sau n kỳ, với mọi n. Thuật toán đề xuất còn bảo đảm giới hạn này khi tính cả bước đang chờ nhãn. Người học được tích lũy số dư không trần.'],['Chuyên gia','Tại mỗi mốc, tính lại sổ từ 0, dùng phí q là hại đã biết hoặc toàn bộ bước còn chờ. Mỗi kỳ cập nhật c bằng min(h, c + 1 − q). Yêu cầu số dư luôn không âm. Mỗi chuyên gia có sổ riêng.']],[26,74],10.65,15,6)
para('K ≥ 2 chính sách nhân quả biết trước và mô phỏng được. Lấy trường hợp xấu nhất trên cả tập chuyên gia lẫn chuỗi ngoại sinh. Nhãn không thay đổi theo quyết định. So với một chuyên gia cố định chạy từ đầu, chọn sau khi quan sát hết chuỗi.')
call('<b>Phạm vi của phát biểu.</b> Viết h = H/β và δ = min(d,T). Giữ cố định K, β &gt; 0 và m = M/β ≥ 11 với D ≤ M ≤ 10.000 bp. Biết T, d và H. Với m ≤ 1, trần h mất vai trò. Miền 1 &lt; m &lt; 11 chưa được phân loại đầy đủ.')
note('Không suy rộng cận dưới sang một bộ bảy chuyên gia cụ thể, một mô hình phê duyệt làm thay đổi dữ liệu, hoặc bài toán chỉ quan sát kết quả của khách hàng được duyệt.')
end()
start(3,'Thuật toán    /    Co bước thích nghi','Khi nào cần giảm mức điều chỉnh?','Thuật toán xem xét đồng thời sai số tích lũy và số dư của chuyên gia. Chỉ phát lệnh co khi mức điều chỉnh đề xuất vượt số tiền có thể khóa.')
head('1. Tính trọng số từ nhãn đã trưởng thành')
para('Tại lượt t, chỉ dùng các nhãn đến k = max(0,t−δ). Gọi X là vector tổng lợi ích của K chuyên gia, U là tổng lợi ích của người học, P là tổng hại của người học và c là vector số dư sau khi quyết toán đến k. Chọn w trên đơn hình, v trong [0,1] để tối đa hóa')
eq(r'\Phi_k=w\cdot X_k-U_k+\lambda v(B+P_k-k+w\cdot c_k)-A\,\mathrm{KL}(w\Vert \mathrm{unif})-Av^2/2.',12.3)
para('Với v cố định, trọng số w là softmax của (X + λvc)/A. Có thể giải v bằng chia đôi. B chỉ dịch hàm thế. Nó không bổ sung ngân sách thật. Chọn các tham số sau.')
eq(r'\lambda=4m,\ L=\max(1,\lceil 4h\rceil),\ A=\max(2\lambda h,\sqrt{\delta T}),\ B=m\delta+L+A/\lambda.',12.6)
head('2. Phát lệnh theo số dư hiện tại')
para('Gọi u là trung bình bước của chuyên gia theo w. Số dư khả dụng bằng t trừ hại đã biết và trừ tổng bước còn chờ của các lượt trước. Mỗi kỳ luôn có ít nhất một đơn vị mới.')
table([['Trạng thái','Quyết định'],['Đủ số dư, ngoài đợt co','Dùng toàn bộ u.'],['Thiếu số dư, ngoài đợt co','Bắt đầu đợt L kỳ ngay ở lượt này. Dùng min(u, 1/2).'],['Trong đợt co','Tiếp tục cập nhật mọi nhãn, trọng số và bước u. Giới hạn mỗi bước ở 1/2. Không khởi động đợt chồng lên nhau.']],[36,64],10.7,14.7,6)
call('<b>Phần thích nghi</b> là thời điểm kích hoạt và tỷ lệ bước thực hiện so với u. Độ dài L được ấn định trước. Với h = 12, một đợt kéo dài 48 tháng. Đây là chi phí thực dụng lớn, cần kiểm tra trên những chuỗi thật sự kích hoạt.')
note('Thuật toán dùng tín hiệu trễ đầy đủ. Tính khả thi theo quy nạp vì mỗi lần nhận nhãn chỉ có thể làm giảm khoản đã khóa, và quyết định mới không vượt số dư khả dụng.')
end()
start(4,'Chứng minh    /    Cận trên','Vì sao chi phí theo H là tuyến tính?','Hai phép tính tách biệt các tháng bình thường và cả một đợt co. Mọi ký hiệu và hằng số dưới đây theo trang 2–3.')
head('Bước 1. Chuyển sổ chuyên gia sang phí giả định')
para('Sau quyết toán, đặt f bằng 1 cộng số dư trước trừ số dư sau của từng chuyên gia. f tính thêm phần ngân sách bị bỏ do tràn trần. Vì c thuộc [0,h], tổng f trên đoạn L lượt của mọi chuyên gia đều ít nhất L−h.')
eq(r'f_t=1+c_{t-1}-c_t\geq \ell_t^E,\qquad \sum_{t=s+1}^{s+L}f_t=L+c_s-c_{s+L}\geq L-h.')
head('Bước 2. Lượt bình thường')
para('Gọi F là giá trị cực đại của hàm thế, p là cặp tối ưu (w,v). Dùng chuẩn N có bình phương bằng tổng bình phương chuẩn L1 của w và giá trị v. Pinsker và A ≥ 2λh cho độ hụt hàm thế ít nhất A N²/4 so với cực đại. Mỗi gia số hàm thế là G-Lipschitz với G = m(1+2λ).')
para('So sánh hai cực đại liên tiếp cho N(p hiện tại − p trước) ≤ 2G/A. Người học trễ nhiều nhất δ cập nhật. Jensen cho gia số tại trọng số đã dùng không dương. Do vậy mỗi lượt thường làm F tăng không quá 2δG²/A.')
head('Bước 3. Cộng gộp cả đợt co')
para('Tại lúc thiếu tiền, số dư thật trước quyết định nhỏ hơn mδ, kể cả các khoản có thể hoàn. Cuối đợt số dư thật tối đa mδ+L. Nhờ B, giá v tối ưu cuối đợt bằng 1. Đánh giá hàm thế đầu và cuối đợt tại cùng cặp tối ưu cuối đợt cho')
eq(r'F_{s+L}-F_s\leq mL+\lambda\left[L/2-(L-h)\right]\leq 0.')
para('Giá phải trả của đợt cuối chưa trọn tối đa m(L−1). Chọn v = 0 và lần lượt từng chuyên gia tại mốc cuối trọn vẹn cho cận dưới đây.')
eq(r'R_T/\beta\leq\min\{mT,\ \lambda B+A\log K+2G^2\delta T/A+m(L-1)\}.',13.5)
note('Cận hữu hạn có hệ số rất lỏng, thường chỉ còn mT trên chuỗi tín dụng ngắn. Tính mới ứng viên nằm ở cách bảo đảm ngân sách và bậc tăng theo tham số. Xem PROOF.md, phần B–C.')
end()
start(5,'Chứng minh    /    Cận dưới','Hai nguồn gây regret không tránh được','Dùng hai chính sách hợp lệ. Đầu vào được chọn độc lập với ngẫu nhiên của người học. Kết quả đúng trong trường hợp xấu nhất, kể cả khi cho phép người học ngẫu nhiên hóa.')
head('1. Độ trễ che khuất một khối nhãn')
para('Nền bằng 0. Trên mỗi khối dài δ, nhãn là cùng một đồng xu công bằng 0 hoặc 1 theo đơn vị β. Các khối độc lập. Không thể thấy nhãn của khối trước khi ra hết quyết định trong khối đó. Hai đối chứng chọn 0 và 1. Đệm phần lẻ bằng bước 0. Từ moment bậc bốn của tổng các dấu ngẫu nhiên, suy ra')
eq(r'V_T/\beta\geq\frac{\delta}{2}\sqrt{\lfloor T/\delta\rfloor/3}\geq\frac{\sqrt{\delta T}}{2\sqrt{6}}.')
head('2. Chi sớm hay giữ lại khi đề xuất đã biết')
para('Đặt x = min(h,T), N là phần nguyên của x/3. Dùng độ lớn đề xuất cố định 11. Hai đối chứng chỉ chi ở khối riêng và cắt bước nếu thiếu số dư. Mỗi khối dài N. Nhãn nhận giá trị 0 hoặc 11. Sau ba khối, nhãn bằng 0 và hai chính sách nghỉ.')
table([['Khối','Phân phối và quyết định'],['Tích lũy','Nhãn 0. Cả hai đối chứng nghỉ.'],['Chi sớm','Xác suất nhãn 0 bằng 6/17. Chuyên gia E yêu cầu 17/3 mỗi kỳ.'],['Chi muộn','Tung đồng xu chọn giữa hai nhánh. Một nhánh luôn có nhãn 0. Nhánh kia có xác suất nhãn 0 bằng 3/11. Chuyên gia L yêu cầu 11 ở cả hai nhánh.']],[21,79],10.6,14.4,5)
para('So với E ở nhánh đầu và L ở nhánh kia. Khi lấy trung bình, hai số hạng chứa hại kỳ vọng của người học ở khối giữa triệt tiêu. Dùng bất đẳng thức cực đại Doob ở chân trời cố định cho sai số từ lần cắt cuối cùng. Sau khi làm tròn hằng số theo chiều bảo thủ, thu được')
eq(r'V_T/\beta\geq 5N/6-11\sqrt{N}-12\delta.')
para('Khi N ≥ 4.096 và δ ≤ N/100, cận này ít nhất N/2. Ở các miền còn lại, x không quá 111 lần căn của δT. Ghép với cận trễ cho cận dưới ít nhất 1/1.000 lần biểu thức mục tiêu trang 1.')
note('Các số 11, 12 và 1/1.000 là hằng đủ cho chứng minh. PROOF.md, phần D nêu phép tính đầy đủ. 504 cấu hình ở bounds.csv chỉ kiểm tra bất đẳng thức số, không phải 504 phép ước lượng minimax.')
end()
start(6,'Đối chiếu    /    Thử quy giản','Đâu là phần đã có tiền lệ?','Nguồn gần nhất là '+cite('Pacing','Optimally Pacing Budget Spending and Learning')+' của Braverman và cộng sự, bản arXiv ngày 08/10/2026. Số trang dẫn theo PDF lưu kèm.')
head('Một quy giản thành công ở mức điều kiện học được')
para('Chia thành các khối dài b ≥ δ. Nghỉ khối đầu, trộn bằng trọng số cố định trong từng khối sau và nhân bước với b/(b+h). Mỗi khối hoạt động dùng tối đa b kể cả phần còn chờ, được tài trợ bằng một khối ngân sách trước đó. Tách Hedge chẵn và lẻ vì khi bắt đầu khối j đã biết toàn bộ khối j−2.')
eq(r'R_T/\beta\leq m\left[b+b\sqrt{\lceil T/b\rceil\log K}+Th/(b+h)\right].',13.5)
para('Có thể chọn b tăng chậm hơn T và lớn hơn h về bậc khi h,d cùng dưới tuyến tính. Như vậy chiều đủ của giai đoạn 6 theo được bằng kỹ thuật đơn giản. Cách này chưa cho cận minimax mới. Xem REDUCTIONS.md, mục 1.')
head('Một quy giản đại số và giới hạn của nó')
table([['Tiền lệ','Ánh xạ và trở ngại'],[cite('Pacing','Braverman 2026')+'<br/>Tr. 12–16, 20','Thay độ lệch chi tích lũy bằng −c, ta thu được đúng phép tăng phí của Bổ đề 5.2. Hàm thế GD7 kế thừa công thức (8), thêm độ dịch B và chính quy hóa bậc hai cho giá.'],[cite('Pacing','Định lý 4.6 và 5.5')+'<br/>Tr. 7, 18, 23–28','Ngân sách tổng không tự giữ mọi tiền tố. Định lý 5.5 có hạng dư cho liên hệ thưởng và chi phí. Lặp (a,z) bằng (1,1) rồi (2,0), d = h = 1. Phí giả định lần lượt là 0 và 2, lợi ích là 1 và −2. Phần dư ở các lượt lẻ tăng tuyến tính.'],[cite('Network','Liang và Modiano')+'<br/>'+cite('StateJournal','Emek và cộng sự'),'Tồn đọng dưới tuyến tính vẫn có thể vượt mốc đầu. Bắt kịp chính sách sau mỗi lần đổi cho phụ thuộc căn hT, yếu khi h tăng.'],[cite('Balance','Braverman 2025')+'<br/>'+cite('ShamirSupp','Shamir và Szlak'),'Cận dưới dùng hai lịch chi và cận dưới dùng khối dấu đều có tiền lệ. Phải tách phần xây dựng riêng cho lợi ích và hại cùng phụ thuộc một nhãn.']],[30,70],10.35,14.5,6)
note('Các phản ví dụ bác bỏ một số phép áp dụng trực tiếp. Chưa loại trừ một phép mã hóa khác. Kho tài liệu có 7 PDF, gồm một bài bổ sung và 6 tệp đã lưu ở giai đoạn 6.')
end()
start(7,'Thực nghiệm    /    Dữ liệu lưu trữ','Co theo đợt chưa được dùng trên mẫu chính','Chạy lại dự báo tháng của giai đoạn 5 với β bằng 1, 5, 10, 25 bp. Bổ sung hai chuỗi Fannie A và B từ giai đoạn 3. Cả hai nhóm đều dùng bảy chuyên gia, d = 13 và h = 12.')
call('<b>0 lần kích hoạt trong 3.952 lượt.</b> Cả 32 cấu hình cho dự báo trùng với cùng bộ trọng số chỉ chặn theo số dư. Giá v luôn bằng 1. Mọi khác biệt so với phương pháp cũ đến từ những phần khác của thuật toán.')
head('Số cấu hình mà GD7 có chỉ số thấp hơn')
rows=[['Nhóm / đối chứng','MAE','Hại TB','Cả hai','Thua cả hai']]
w=get('wins')
for a,b,k in [('main','uniform','24 • Trộn đều'),('main','certified','24 • Co cố định GD5'),('main','cap','24 • Giới hạn ở β'),('main','greedy','24 • Dự phòng tham lam'),('main','hedge_clip','24 • Hedge chặn theo số dư'),('extra','uniform','8 • Trộn đều'),('extra','cap','8 • Giới hạn ở β')]:
 r=w[(w.group==a)&(w.rival==b)].iloc[0];rows.append([k]+[str(r[l])+'/'+str(r.n) for l in ['mae','down','both','dominated']])
table(rows,[42,13,14,13,18],10.35,13.7,4)
para('Trên cả 24 cấu hình chính, GD7 có MAE thấp hơn co cố định nhưng hại trung bình cao hơn. So với giới hạn bước đơn giản, GD7 thắng cả hai chỉ tiêu ở 6 cấu hình và thua cả hai ở 8 cấu hình.')
head('Bondora, β = 1 bp, 127 tháng')
data=get('metrics');rows=[['Quy tắc','MAE','Hại TB','Đỉnh hại']]
for k,name in [('adaptive','GD7'),('uniform','Trộn đều'),('certified','Co cố định GD5'),('cap','Giới hạn ở β')]:
 r=data[(data['sample']=='Bondora')&(data.beta==1)&(data.method==k)].iloc[0]
 rows.append([name]+[fmt(r[l],4) for l in ['mae','down','peak']])
table(rows,[40,21,20,19],10.3,13.3,4)
para('GD7 trừ trộn đều cho chênh lệch MAE +0,00685 bp, khoảng 95% [−0,01937, 0,03481]. Chênh lệch hại trung bình −0,01305 bp, khoảng [−0,02974, 0,00015]. Cả hai khoảng đều chứa 0.')
note('Bootstrap vòng theo khối 12 tháng, 10.000 lượt, chưa điều chỉnh đa kiểm định. Các chuỗi có chồng lấn và nhiều mức ngân sách dùng chung nhãn. Không có dữ liệu tín dụng độc lập mới.')
end()
start(8,'Thử tải    /    Quyết định Q1','Khi co thật sự xảy ra','Thử nghiệm bổ sung dùng hai lịch chi được thiết kế sau khi đã xem dữ liệu. Kết quả nhằm kiểm tra cơ chế trong tình huống thiếu tiền.')
head('Thay hai lịch chi, giữ nguyên nhãn và đề xuất')
para('Chính sách thứ nhất yêu cầu β mỗi tháng. Chính sách thứ hai nghỉ 12 tháng, yêu cầu β ở tháng 13 và 13β ở tháng 14 rồi lặp lại. Luôn cắt ở mức đề xuất thực. Hệ thống co ở 7/32 cấu hình, gồm ba mức β ở EE và bốn ở FI.')
para('So với cùng trọng số cập nhật và chỉ chặn theo số dư, cả 7 cấu hình đều giảm hại trung bình và tăng MAE. Ở FI với β = 25 bp, hại giảm từ 3,912 xuống 2,470 bp nhưng MAE tăng từ 1.571,091 lên 1.573,352 bp. Co trong 48 tháng có thể làm bỏ lỡ nhiều tháng thuận lợi.')
head('Các phép kiểm tra có thể lặp lại')
table([['Loại','Kết quả'],['Chuỗi giả lập','3.133 trường hợp, 39.128 mốc. Không có vi phạm ngân sách có tính dự phòng. 268 trường hợp kích hoạt ít nhất một đợt.'],['Kiểm tra hàm thế','14 đợt trọn vẹn trong bộ giả lập và 7 đợt trên lịch chi thay thế. Không đợt nào làm hàm thế tối đa tăng. Đợt cuối dở dang được tính riêng trong cận.'],['Thử thay nhãn tương lai','216 trường hợp ngẫu nhiên. Sau khi thay phần đuôi nhãn, các quyết định trước khi nhìn thấy nhãn đã đổi đều giữ nguyên.']],[33,67],10.7,15,6)
head('Đánh giá cho bản thảo')
para('<b>Nhánh lý thuyết.</b> Có thể phát triển nếu phản biện độc lập xác nhận cận và chưa có phép quy giản trọn vẹn từ bài năm 2026. Nên phát biểu đây là mở rộng có ràng buộc cụ thể. Chưa có căn cứ nhận quyền ưu tiên cho cấu trúc hàm thế hay bậc cộng theo H.')
para('<b>Nhánh ứng dụng.</b> Chưa đủ bằng chứng cho một bài Q1 dựa trên lợi ích tín dụng. Cần một nguồn mới có những lần thiếu tiền tự nhiên, đối chứng cùng mức hại và kiểm tra độ dài co ngắn hơn với chứng minh tương ứng.')
call('<b>Thử nghiệm bổ sung.</b> Trang 9 kiểm tra quy tắc dừng co sớm dựa trên các bước đã phát hành. Quy tắc giữ nguyên cận trên nhưng cần kiểm định ngoài mẫu.')
note('Gói kiểm định chứa mã, dự báo tổng hợp, kết quả chi tiết, chứng minh và đối chiếu. Chạy reproduce.sh để dựng lại toàn bộ CSV thực nghiệm.')
end()

start(9,'Bổ sung    /    Dừng sớm có bảo đảm','Có thể kết thúc đợt co sớm hơn','Phân tích thăm dò bổ sung sau khi đã quan sát kết quả ở trang 8. Các mốc dừng chỉ dựa trên bước đã phát hành, không cần biết sớm nhãn của tháng đang xét.')
head('Điều kiện dừng')
para('Gọi s+1 là lượt bắt đầu co. Sau k lượt trong đợt, gọi e là bước chuyên gia và a là bước thực hiện, theo đơn vị β. Kết thúc đợt ngay khi đại lượng sau không dương.')
eq(r'Q_k=\max_i\sum_{j=s+1}^{s+k}|e_{ji}-a_j|+\lambda\left(\sum_{j=s+1}^{s+k}a_j+h-k\right).',14.2)
para('Vì k ≤ L, giá tối ưu cuối đợt vẫn bằng 1. Lợi ích chênh lệch không vượt tổng khoảng cách bước nhờ tính 1-Lipschitz. Hại thực không vượt tổng a. Tổng phí giả định của từng chuyên gia ít nhất k−h. Do vậy độ tăng F không vượt Q và Q ở lượt L chắc chắn không dương. Cận minimax giữ nguyên. Chứng minh ở PROOF.md, mục F.')
head('Kết quả với hai lịch chi thay thế')
x=get('paired_stress')
rows=[['Mẫu','β','Số kỳ co','MAE 48 kỳ','Dừng sớm','Chỉ chặn']]
for _,r in x[x.triggers>0].iterrows():rows.append([r['sample'],str(int(r.beta)),str(int(r.early_length))]+[fmt(r[k],3) for k in ['adaptive_mae','early_mae','clip_mae']])
table(rows,[13,8,16,22,21,20],10.35,13.3,4.4)
para('Số tháng co cộng dồn giảm từ 336 xuống 171. MAE giảm ở cả 7 trường hợp so với co 48 kỳ. Hại trung bình thay đổi dưới 0,00005 bp từng trường hợp. So với chỉ chặn theo số dư, dừng sớm giảm hại ở cả 7 và đồng thời giảm MAE ở 3 trường hợp EE.')
call('<b>Giới hạn bằng chứng.</b> Kết quả trên 7 cấu hình đều đến từ hai mẫu con cùng nguồn. Đây là bằng chứng về cơ chế trong tình huống thiết kế trước khi chạy lại, chưa phải xác nhận hiệu quả thực tế trên dữ liệu độc lập.')
note('Bộ giả lập có 47 đợt hoàn tất khi dùng dừng sớm. Không thấy vi phạm ngân sách hoặc tăng hàm thế trong các đợt đầy đủ. Bảng paired_stress.csv tách kết quả theo từng phương pháp.')
end()
c.save()
