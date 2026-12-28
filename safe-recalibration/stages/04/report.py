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
c=canvas.Canvas('Giai_doan_4_Accuracy_Safety.pdf',pagesize=A4)
c.setTitle("Điều kiện chuyển tín hiệu gây hại")
c.setSubject('Đường biên độ chính xác và mức an toàn')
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
def p(s,sz=11.7,lh=17.5,sp=10,col=ink):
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
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Rủi ro thế chấp Hoa Kỳ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    08',9,'B',teal,True);c.showPage()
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
pol=get('policies').query("sample=='C' and mode=='frozen' and period=='all'").set_index('policy')
start(1,'Giai đoạn 4   /   Quyết định nghiên cứu','Khi nào tín hiệu trễ hạn gây hại?','Hiệu chỉnh xác suất trễ hạn nghiêm trọng giữa các nhóm vay thế chấp. Thử nghiệm hồi cứu với nhãn trễ 12 tháng và kiểm soát mức tăng sai số.')
call('<b>Đáng theo tiếp nhánh kiểm soát rủi ro. Chưa đủ bằng chứng để nộp Q1.</b> Có thể giới hạn phần sai số tăng thêm ngay khi chưa có nhãn. Khả năng báo trước tháng đảo chiều còn yếu và lợi ích thực nghiệm của quy tắc mới phụ thuộc thời điểm bắt đầu.')
head('Ba kết quả trên mẫu C mới')
table([['Câu hỏi','Kết quả','Diễn giải'],['Khi nào gây hại?','75/79 tháng sai hướng','Trong 38 tháng tốt ở nhóm cũ nhưng xấu ở nhóm mới, 35 tháng sai hướng.'],['Báo trước được chưa?','AUC 0,548','Dự báo đảo chiều trên 99 tháng. Brier 0,1422, kém mốc tần suất 0,1361.'],['Giữ được ngân sách?','0,600 bp','Bình quân tích lũy lớn nhất khi dùng dự phòng chung trên Any, ngân sách 1 bp. Một tháng có thể tăng 3,40 bp.']],[28,25,47],10.6,14.7)
head('Phải phân biệt ba thước đo')
p('<b>Độ chính xác</b> đo bằng MAE giữa tỷ lệ dự báo và tỷ lệ quan sát của mỗi tháng. <b>Mức hại</b> là phần tăng dương của sai số tuyệt đối so với M2, bình quân trên mọi tháng. <b>Đảo chiều</b> đòi hỏi thêm điều kiện M3 đã giúp ích ở nhóm cũ. Mỗi tháng có trọng số bằng nhau. 1 bp bằng 0,01 điểm phần trăm.')
p('Trên C từ 01/2016 đến 03/2024, M3 giảm MAE từ 106,48 xuống 97,26 bp nhưng vẫn gây hại trong 29 tháng. Tín hiệu có ích bình quân và gây hại từng lúc có thể cùng tồn tại. Kết quả không chứng minh M3 làm tăng rủi ro kỳ vọng trên toàn danh mục.')
head('Phạm vi bằng chứng')
p('Đã ghi thiết kế thăm dò trước khi chấm C. A, B và Freddie Mac đã được xem ở giai đoạn trước. Phân tích độ bền nhãn, ngân sách tích lũy và khởi động lại được bổ sung sau khi thấy kết quả. Tất cả cần xác nhận độc lập.',10.7,15.2)
p('<b>Cách đọc.</b> Trang 2–4 trình bày dữ liệu và chứng minh. Trang 5–6 kiểm tra dự báo và đường biên. Trang 7–8 xem xét kiểm soát ngân sách và phần cần xác nhận trước khi viết bài.',10.4,14.7,4,grey)
end()
start(2,'Dữ liệu   /   Quy trình','Ba mẫu vay, một lịch kinh tế','Mẫu C bổ sung 213 tệp Fannie Mae chưa dùng. Đối chiếu SHA-256 từng tệp và mã khoản vay đủ điều kiện. C không giao với A hoặc B theo mã khoản vay.')
table([['Mẫu','Số tháng','Khoản có nhãn','D3+','Cửa sổ'],['Fannie A','219','1.230.491','9.210','01/2006 – 03/2024'],['Fannie B','219','1.227.946','9.387','01/2006 – 03/2024'],['Fannie C','219','1.232.531','9.177','01/2006 – 03/2024'],['Freddie*','46','5.117.886','Khác đích','03/2016 – 12/2019']],[19,15,22,15,29],10.2,14,6)
head('Tại đầu tháng t')
p('Nhóm đích gồm khoản vay đang mở, tuổi 0–6 tháng, D0–D2 tại báo cáo đầu. Theo dõi lần đầu D3+ trước khi thoát trong 12 tháng tiếp theo. Loại hai trường hợp C bị kiểm duyệt khỏi mẫu số kết quả. Dự báo dùng cơ cấu cả nhóm đầu vào. Bộ điểm logistic cố định học từ A năm 2000–2002, chia năm dải.')
p('M1 dùng các nhóm đủ nhãn từ t−36 đến t−13. M2 và M3 quan sát ba nhóm cũ t−6 đến t−4 tại tuổi 3, tính ca sớm và kỳ vọng còn lại. M2 dùng dải điểm. M3 tách thêm sạch, hồi phục, D1 và D2. Any chỉ phân biệt đang trễ hay không. Tất cả số liệu lịch sử dùng đến t−1 theo lịch mô phỏng.')
p('M4 trộn M2 và M3 theo lịch sử. M5 dùng ma trận chuyển trạng thái. Aligned dùng ma trận với mốc quan sát khớp M3. M6 trộn dự báo với trọng số cập nhật trễ và trần 25 bp. CP-LV cài lại theo Han và Yang, dùng 11 biến và dữ liệu vĩ mô hồi cứu. Kết quả này chỉ so sánh bản cài trên Fannie.')
head('Phép thử ở Freddie Mac có giới hạn')
p('* Bản dẫn xuất của DrellQ dùng tháng trả đầu làm chỉ số, trạng thái tuổi 12 và trễ từ ba kỳ hoặc mã liên quan ở tuổi 13–24. M2 dùng lịch sử đủ kỳ theo FICO. M3 dùng trạng thái ba nhóm trước. Dữ liệu thiếu có thể đã thành 0. Chỉ có hai đảo chiều. Không gộp với Fannie.',10.8,15.3)
p('Nguồn gồm '+ref('https://huggingface.co/datasets/yeigen/fannie-mae-loan-performance','bản sao Fannie Mae')+' và '+ref('https://github.com/DrellQ/open-sflld-risk-/tree/3dddaf7c8fb03a7473b2d782030cf20b67c72ad1','bản dẫn xuất Freddie Mac')+'. Chọn tệp có chủ đích. Chưa kiểm tra trùng người vay hay tái lập đúng phiên dữ liệu tại từng ngày phát hành.',10,14,4,grey)
head('Kiểm tra thông tin tại thời điểm dự báo')
p('Che dữ liệu tương lai khi tính dự báo M1–M5 trên C. Đổi nhãn chưa thể quan sát để kiểm tra tính bất biến của quyết định phân vị và quy tắc dự phòng ở các mốc thử. Biện pháp này không phát hiện thay đổi hồi tố của nhà cung cấp.',10.6,15)
end()
start(3,'Chứng minh   /   Sai số tỷ lệ','Điều kiện cần và đủ cho đảo chiều','Ký hiệu b là dự báo M2, f là M3, y là tỷ lệ quan sát. Đặt D = |f − b|, s là dấu của f − b và z = s(y − b). Khi D = 0 không có thay đổi.')
head('1   •   Mức hại của một bước a theo hướng s')
call('<b>g(a) = |a − z| − |z| = a − 2 clip(z, 0, a)</b><br/>Với 0 ≤ a ≤ D và τ ≥ 0, g(a) &gt; τ khi và chỉ khi a &gt; τ và z &lt; (a − τ)/2.')
p('Tách ba miền z ≤ 0, 0 &lt; z &lt; a, z ≥ a cho g lần lượt bằng a, a − 2z và −a. Phần hại h(a) = max(g(a), 0). Nếu sai hướng hoặc nền đã đúng, mọi bước dương đều gây hại. Nếu 0 &lt; z &lt; D/2, co bước về tối đa 2z sẽ tránh hại. Tại z = D/2, hai dự báo hòa.')
head('2   •   Lợi thế nguồn bị xóa khi nào?')
p('Thêm chỉ số 0 cho nhóm cũ. Khi b = k b₀ và f = k f₀ với k dương, hai nhóm cùng hướng và D = kD₀. Đặt m₀ = z₀ − D₀/2 và e = s(y − k y₀). Thế vào z − D/2 cho kết quả k m₀ + e.')
call('<b>Đảo chiều nghiêm ngặt khi và chỉ khi m₀ &gt; 0 và e &lt; −k m₀.</b><br/>Điều kiện thứ nhất đòi hỏi nhóm cũ có lợi. Điều kiện thứ hai cho biết độ lệch giữa hai nhóm đủ lớn để xóa lợi thế đó. Cả hai dùng nhãn cuối kỳ.')
head('Ví dụ trên mẫu C vào tháng 8/2020')
table([['Nhóm','M2','M3','Quan sát','Thay đổi sai số'],['Cũ','133,15','218,90','376,03','−85,75 bp'],['Mới','121,89','200,39','65,22','+78,50 bp']],[18,16,16,21,29],10.4,14,6)
p('Ở nhóm mới, M2 đã dự báo quá cao. M3 tăng tiếp nên toàn bộ bước trở thành phần sai số tăng thêm. Đã kiểm tra đẳng thức trên tất cả các tháng, gồm dấu, tỷ số và sáu ngưỡng τ. Kiểm tra số học xác nhận cách cài đặt. Khả năng dự báo được đánh giá riêng ở trang 5.',10.6,15.1)
head('Độ lớn bước quyết định mức hại khi đi đúng hướng')
p('Ví dụ b = 100, y = 120 và M3 đề xuất nâng lên 150 bp. Đi 20 bp là chính xác, đi 40 bp hòa với M2 và đi đủ 50 bp làm sai số tăng 10 bp. Nếu y chỉ là 90 bp thì mọi bước nâng đều làm sai số tăng đúng bằng độ lớn của bước.',10.6,15.2)
end()
start(4,'Kiểm định   /   Cơ chế','Sai hướng phổ biến, cú sốc lớn tập trung','Toàn bộ 219 tháng Fannie Mae và 46 tháng Freddie Mac. So sánh M3 với M2. “Cũ tốt” đếm tháng M3 có sai số tuyệt đối thấp hơn M2 ở nhóm nguồn.')
table([['Mẫu','Cũ tốt','Đích xấu','Sai hướng','Quá mức','Đảo chiều','Sai hướng khi đảo'],['A','158','83','78','5','41','37/41'],['B','137','107','100','7','34','29/34'],['C','158','79','75','4','38','35/38'],['C bỏ 2020','148','73','70','3','34','32/34'],['Freddie*','30','16','16','0','2','2/2']],[15,11,13,15,13,15,18],9.7,13.1,5)
head('Tần suất và mức độ kể hai câu chuyện khác nhau')
p('Trên C, 38/158 tháng có lợi ở nguồn chuyển thành bất lợi ở đích (24,1%). Sai hướng chiếm 94,9% tháng gây hại và 77,4% tổng mức hại. Riêng các đảo chiều, phần hại do sai hướng trừ phần do quá mức là 0,531 bp/tháng, khoảng bootstrap 95% [0,018 đến 1,204]. Trên 99 tháng cuối, khoảng này mở rộng thành [−0,300 đến 2,219].')
p('Cả năm lần tăng hơn 10 bp đều ở tháng 7–11/2020, bốn lần đầu là đảo chiều. Bỏ các nhóm vào mẫu năm 2020, mức hại bình quân giảm từ 1,565 còn 0,616 bp. Bỏ cả 2019–2021 vẫn còn 30 đảo chiều trong 183 tháng. Từ 01/2022 đến 03/2024, C không ghi nhận tháng M3 gây hại.')
head('Độ bền với nhiễu và lựa chọn mẫu')
p('Chỉ 12 trong 70 tháng có đảo chiều ở ít nhất một mẫu cùng xuất hiện trên cả A, B và C. Tám tháng chung nằm trong 2019–2021. Giữ dự báo A và thay tỷ lệ quan sát bằng C, 16/41 đảo chiều A còn nguyên. Khi tính lại dự báo trên C, số trùng A cũng bằng 16.')
p('Giữ dự báo cố định, cho phép tỷ lệ nguồn và đích lệch độc lập tới 5 bp. Có 17/38 đảo chiều C chắc chắn còn đúng, chiếm 88,0% phần hại của 38 tháng. Sai số tỷ lệ và Brier cấp khoản vay cho kết luận trái dấu về việc có hại ở 36/219 tháng.')
p('Trần 25 bp vẫn giữ nguyên 79 tháng gây hại trên C. Riêng các tháng sai hướng đóng góp 0,916 trên tổng 1,041 bp/tháng sau khi áp trần.',10.5,15,3,grey)
u=get('monthly_checked').query("sample=='C' and month>='2020-07' and month<='2020-11'")
table([['Nhóm 2020','Tháng 7','Tháng 8','Tháng 9','Tháng 10','Tháng 11'],['Hại (bp)']+[fmt(a) for a in u.new_harm]],[20,16,16,16,16,16],9.8,12.6,5)
end()
start(5,'Ngoài mẫu   /   Dự báo trước','Biết điều kiện vẫn khó báo trước','Cố định bộ ước lượng trên A từ 01/2006 đến 12/2014. Chấm 99 tháng C từ 01/2016 đến 03/2024, gồm 699.953 khoản có nhãn. Các dự báo nền vẫn cập nhật theo lịch.')
head('Ước lượng xác suất trước khi biết y')
p('Dùng các tháng tương tự theo dấu và cỡ bước, mức M2, khác biệt cơ cấu dải điểm và biến động M2 trong 12 tháng. Trọng số Gaussian trộn 10% trọng số đều. So sánh phần dư nguồn và đích của lịch sử với nửa bước hiện tại. Mốc đơn giản là tần suất sự kiện trên A. Brier thấp hơn tốt hơn.')
table([['Sự kiện','Số tháng','AUC','Brier','Mốc','Chênh lệch mốc trừ mô hình'],['Có hại','29','0,302','0,2894','0,2224','−0,0670'],['Đảo chiều','16','0,548','0,1422','0,1361','−0,0061'],['Sai hướng','27','0,315','0,2480','0,2165','−0,0316'],['Hại &gt; 10 bp','5','0,719','0,1297','0,0505','−0,0792']],[20,14,12,15,15,24],10,13.3,5)
p('Khoảng 95% cho chênh lệch Brier đảo chiều là [−0,0323 đến 0,0169]. Thử học lại từ lịch sử C đã đủ nhãn, tối thiểu 36 tháng, cho AUC 0,452 trên 171 tháng. Hai cửa sổ khác nhau. Chưa có bằng chứng bộ cảnh báo cải thiện dự báo.')
head('Từ phân phối đến bước hiệu chỉnh')
p('Gọi F là phân phối tích lũy có điều kiện của z. Đạo hàm phải theo a của kỳ vọng g là 2F(a) − 1, của kỳ vọng h là F(a/2). Cả hai hàm mục tiêu đều lồi. Tối thiểu kỳ vọng g + λh bằng cách chọn bước nhỏ nhất sao cho <b>2F(a) + λF(a/2) ≥ 1</b>. Nếu không cắt, chọn D. Đây là phân vị của hỗn hợp z và 2z. Chứng minh và cận sai số ước lượng ở THEORY.md.')
p('Với λ = 1, quy tắc chỉ điều chỉnh 19/99 tháng, gây hại ở 5 tháng. So với M3, mức hại giảm 1,814 bp [0,245 đến 4,463] nhưng MAE tăng 8,35 bp. So với M2, MAE giảm 0,866 bp [−0,962 đến 3,022]. Nghiệm đúng với phân phối giả định vẫn có thể kém khi phân phối thay đổi.')
p('Khoảng percentile ghép cặp từ 10.000 lần lấy mẫu lại theo khối tròn 12 tháng. Có thêm khối 18 và 24 tháng trong mã. Không điều chỉnh đa kiểm định. Các khoảng mang tính thăm dò do phụ thuộc thời gian và thay đổi chế độ.',10.3,14.4,4,grey)
p('Thử nghiệm tối ưu hóa dùng 250 phân phối rời rạc và duyệt các điểm gãy ở 0, z, 2z và D. Không phát hiện chênh lệch giá trị tối ưu vượt dung sai 0,00000001.',10.5,14.5,3,grey)
end()
start(6,'Đường biên   /   Mẫu C từ 2016','Độ chính xác đổi lấy mức an toàn nào?','Cả hai trục càng thấp càng tốt. Các đường mô tả co bước trên cùng 99 tháng. Điểm trên đường được tính từ tất cả điểm gãy. Nhãn đích chỉ dùng để đánh giá.')
cur=get('curves').query("sample=='C' and period=='all'")
left=L+37;top=t+24;ww=M-62;hh=182
def X(v):return left+v*ww/2.85
def Y(v):return top+(107.5-v)*hh/13
label(L,t+9,'MAE (bp)',9,'B',grey)
for a in (95,98,101,104,107):
 line(left,Y(a),left+ww,Y(a),'#D5E1E5')
 label(left-7,Y(a)+3,str(a),8.6,'P',grey,True)
for a in [0,.5,1,1.5,2,2.5]:
 label(X(a),top+hh+9,fmt(a,1),8.6,'P',grey)
label(R,top+hh+23,'Mức hại bình quân (bp)',9,'B',grey,True)
for m,col in [('Any',teal),('M3','#4273AD')]:
 a=cur[(cur.rule==m)&(cur.kind=='shrink')]
 pts=list(zip(a.risk,a.mae))
 for u,v in zip(pts,pts[1:]):line(X(u[0]),Y(u[1]),X(v[0]),Y(v[1]),col,2)
for m,name,dx,dy,col in [('M2','M2',6,-2,ink),('M3','M3',5,-6,'#4273AD'),('Any','Any',5,10,teal),('M6','M6',8,13,ink),('Any*0.5','½ Any',-35,13,teal),('Q1','Phân vị λ = 1',7,3,rust),('Aligned','Aligned',-41,4,ink)]:
 a=pol.loc[m];x=X(a.risk);y=Y(a.mae);dot(x,y,col);label(x+dx,y+dy,name,9,'B',col)
t=top+hh+31
rows=[['Dự báo','MAE','Hại TB','Đỉnh hại','Tháng xấu','TB lũy kế tối đa']]
pre=get('prefix').query("sample=='C' and mode=='frozen'").set_index('model')
for m,name in zip(['M1','M2','M3','M4','M5','M6','CP','Aligned','Any','Any*0.5','Q1'],['M1','M2','M3','M4','M5','M6','CP-LV*','Aligned','Any','½ Any','Phân vị λ = 1']):
 a=pol.loc[m];rows.append([name,fmt(a.mae),fmt(a.risk,3),fmt(a.peak),str(int(a.bad)),fmt(pre.loc[m].max_prefix,3)])
table(rows,[21,14,14,16,16,19],9.8,12.8,4.4)
p('½ Any điều chỉnh một nửa khoảng cách từ M2 đến Any. So với quy tắc phân vị, cả MAE và mức hại quan sát đều thấp hơn. Khoảng ghép cặp của hai chênh lệch đều chứa 0. Bỏ nhóm năm 2020, M3 có MAE 84,65 và hại 0,548 bp, Any đạt 85,04 và 0,423 bp.',10.4,14.2,5)
p('* CP-LV được tái dựng. Đỉnh hại lớn, cần kiểm toán riêng trước khi diễn giải. Đồ thị chỉ phóng to vùng gần đường biên. Mọi giá trị trừ số tháng đều tính theo bp.',9.7,13.5,3,grey)
end()
start(7,'Ngân sách   /   Bổ sung hậu nghiệm','Giữ giới hạn khi chưa có nhãn','Thước đo yêu cầu tổng phần hại trên t tháng đầu không vượt βt ở mọi t. Mỗi tháng tốt đóng góp 0 vào tổng. Với β = 1 bp, mức hại một tháng riêng lẻ vẫn có thể vượt 1 bp.')
head('Bài toán khi chuyển ngân sách từ A sang C')
table([['β','Bước Any học trên A','Hại trên C','MAE trên C','MAE hồi cứu tại β'],['0,25','42,79%','0,636','102,30','104,71'],['0,50','85,35%','1,306','98,17','103,14'],['1,00','100%','1,536','96,76','100,05'],['2,00','100%','1,536','96,76','96,76']],[11,23,19,19,28],10.1,13.5,4.4)
p('Cột cuối là MAE tốt nhất khi biết trước kết quả C, giới hạn trong bốn đường co hoặc áp trần cho Any và M3, theo mức hại trung bình cuối kỳ. Ví dụ với β = 0,5, hệ số hồi cứu là 34,11%. Quy tắc học từ A đạt MAE thấp hơn do vượt ngân sách.',10.6,14.8)
head('Chứng minh bằng dự phòng cho nhãn trễ')
p('Gọi R là tổng hại đã biết cộng tổng độ lớn các bước chưa có nhãn. Vì h(a) ≤ a, chọn <b>a = min(D, max(0, βt − R))</b> giữ tổng dự phòng trong βt. Khi nhãn về, thay a bằng h(a) chỉ có thể làm giảm tổng. Quy nạp từ 0 cho bảo đảm ở mọi mốc. Với mỗi nhãn chưa biết có thể bằng nền cùng lúc, đây là bước lớn nhất an toàn ngay lúc đó. Không suy ra MAE tối ưu dài hạn.',10.7,15)
head('Cùng đề xuất Any, cùng β = 1 bp trên mẫu C')
table([['Quy tắc','MAE','Hại TB','TB lũy kế tối đa','Đỉnh hại'],['Trần mỗi tháng','106,04','0,207','0,336','1,00'],['13 sổ độc lập','105,19','0,427','0,693','3,77'],['Dự phòng chung','104,65','0,346','0,600','3,40'],['Dùng nhãn một phần','105,65','0,592','0,960','16,08']],[32,15,15,22,16],10,13.3,4.6)
p('13 sổ luân phiên để mỗi lượt có nhãn của lượt trước. Dự phòng chung giảm MAE 0,532 bp [0,149 đến 0,929] so với 13 sổ. Dùng D3+ và thoát đã biết để thu hẹp khoảng nhãn cho phép giải phóng dự phòng sớm, nhưng kết quả ở C lại kém hơn. Chi tiết trong reserve.py.',10.5,14.6)
p('Trên 99 tháng, ½ Any có mức hại cuối kỳ 0,749 bp nhưng vượt 1 bp ở 19 mốc tích lũy. Trần cuối kỳ và trần tại mọi mốc dẫn đến lựa chọn khác nhau.',10.4,14.7,3,grey)
end()
start(8,'Thẩm định   /   Hướng công bố','Đóng góp nào còn có thể bảo vệ?','Đánh giá theo mức độ trùng với các công trình gần nhất và độ bền của bằng chứng. Chưa có cơ sở để gán xác suất được nhận đăng.')
head('Những phần đã có tiền lệ')
p(ref('https://papers.ssrn.com/sol3/papers.cfm?abstract_id=4558708','Fildes, Goodwin và De Baets')+' đã phân tích hướng và độ lớn điều chỉnh dự báo ở mục 6.1, Hình 2. '+ref('https://arxiv.org/abs/0912.0902','Gneiting')+' đặt dự báo điểm trong khung tối ưu hóa theo hàm mất mát. '+ref('https://arxiv.org/abs/2009.00909','Zhang và cộng sự')+' hệ thống hóa negative transfer. Khó coi điều kiện trung điểm hay quy tắc phân vị đơn lẻ là đóng góp chính.')
p(ref('https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7683053','Han và Yang')+' chọn giữ, hiệu chỉnh hoặc thay mô hình PD. '+ref('https://proceedings.mlr.press/v48/wu16.html','Wu và cộng sự')+' và '+ref('https://arxiv.org/abs/2106.11692','Yang và cộng sự')+' đã đặt ràng buộc so với chính sách nền. '+ref('https://arxiv.org/abs/2605.23351','Prudent-Banker')+' xét regret với phản hồi trễ. Các nghiên cứu về kiểm soát drift và thích nghi theo ngân sách cũng gần về động cơ. Bản thảo arXiv và SSRN có thể thay đổi.')
head('Giả thuyết đóng góp còn lại')
call('<b>Kiểm soát phần tăng sai số không bù trừ giữa các nhóm vay có nhãn trễ.</b> Nối biên đảo chiều nguồn–đích với mức dự phòng theo khoảng kết quả còn khả dĩ và bước an toàn lớn nhất tại từng quyết định. Cần đối chiếu sâu hơn với tối ưu trực tuyến có ràng buộc trước khi tuyên bố tính đầu tiên.')
head('Điều kiện để đầu tư vào bản thảo Q1')
p('<b>1. Xác nhận độc lập.</b> Khóa trước Any, β = 1 và đối chứng 13 sổ. Dùng dữ liệu khoản vay có dòng trạng thái theo tháng trên một thị trường hoặc giai đoạn chưa xem. Freddie hiện cho chênh MAE 0,20 bp [−0,09 đến 0,48] giữa hai cách quản lý ngân sách.')
p('<b>2. Bổ sung đối chứng mạnh.</b> So với điều phối mức chi theo thời gian và nhiều cách phân bổ cùng ràng buộc. Khởi động lại trong 16 cửa sổ 36 tháng chồng lấn trên C chỉ thắng 10 lần, trung bình 0,068 bp. Kiểm tra giá trị kinh tế ở mức cải thiện này.')
p('<b>3. Củng cố lý thuyết.</b> Xây cận hiệu năng so với chính sách khả thi có cùng thông tin và độ trễ. Chứng minh hiện tại bảo đảm an toàn tích lũy, chưa kiểm soát mức thiệt hại cơ hội của việc dự phòng quá nhiều.')
p('Hồ sơ kèm theo có chứng minh, dữ liệu tổng hợp, mã chạy lại, bảng theo tháng và 10 PDF với liên kết gốc. Rà soát có mục tiêu, chưa phải tổng quan hệ thống.',10,14,4,grey)
end()
c.save()
