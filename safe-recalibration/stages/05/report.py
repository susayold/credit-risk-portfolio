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
c=canvas.Canvas('Giai_doan_5_Regret.pdf',pagesize=A4)
c.setTitle("Ngân sách rủi ro khi nhãn đến trễ")
c.setSubject('Cận regret và kiểm định độc lập trên Bondora')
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
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Dự báo tín dụng với nhãn trễ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    10',9,'B',teal,True);c.showPage()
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
stat=get('summary')
a=stat.query("sample=='Bondora' and beta==1").set_index('method')
start(1,'Giai đoạn 5    /    Quyết định nghiên cứu','Giữ ngân sách khi nhãn đến trễ','Kiểm định độc lập trên tín dụng tiêu dùng châu Âu và phân tích regret khi chuyển mức hiệu chỉnh xác suất vỡ nợ giữa các nhóm vay.')
call('<b>Chưa nên nộp Q1 theo hướng tuyên bố mô hình dự báo tốt hơn.</b> Hướng có giá trị nhất hiện nay là chứng minh khi nào có thể học từ nhiều chính sách an toàn, kèm điều kiện giải thích vì sao chúng có thể đưa ra dự báo giống hệt nhau.')
head('Kết quả chính được xác định trước')
p('Trên 315.913 khoản vay Bondora, quy tắc dự phòng chung và phương án tách 13 sổ có <b>cùng dự báo trong toàn bộ 127 tháng</b> ở ngân sách 1 bp. Mức cải thiện MAE 0,532 bp trên Fannie C ở giai đoạn 4 đã không lặp lại. Đây là hệ quả của việc luôn chi hết số dư.')
table([['Câu hỏi','Kết luận'],['Dự phòng gốc có regret nhỏ?','So với nền, cận βT có thể đạt đúng. So với hai chính sách tích lũy tùy ý, mọi thuật toán an toàn đều có thể chịu regret tuyến tính.'],['Khi nào đạt được cận tốt hơn?','Giới hạn số dư của mỗi chính sách, dùng trọng số cập nhật trễ và co bước để trả phần chi phí đổi trọng số. Khi các tham số cố định, cận tăng theo căn bậc hai của T.'],['Thuật toán có lợi trên dữ liệu mới?','MAE của bản trộn là 673,255 bp, so với 673,139 của trần từng tháng và 673,052 của dự phòng chung. Chưa có lợi thế về MAE.']],[33,67],10.7,14.7,6)
head('Cách đọc chỉ số')
p('Mỗi tháng có trọng số bằng nhau. Sai số là khoảng cách tuyệt đối giữa tỷ lệ danh mục dự báo và tỷ lệ có biến cố. Hại là phần tăng dương của sai số so với M2. Regret là tổng sai số vượt một chính sách đối chứng, có thể âm. 1 bp bằng 0,01 điểm phần trăm.')
p('Trang 2–5 trình bày bằng chứng và cận. Trang 6 đối chiếu công trình liên quan. Trang 7–10 có chứng minh chi tiết. Thử nghiệm thăm dò, chưa đăng ký độc lập hoặc phản biện.',10.4,14.6,4,grey)
p('Câu hỏi cho hướng nghiên cứu tiếp theo là cần bao nhiêu ngân sách dự phòng để học được một chính sách tốt mà vẫn giới hạn sai số tăng thêm tại từng mốc.',10.9,15.5,4,teal)
end()
start(2,'Kiểm định ngoài nguồn    /    Bondora','127 nhóm vay chưa dùng ở các giai đoạn trước','Dữ liệu vay và thanh toán tải trực tiếp từ Bondora. Lịch sử dùng từ 01/2010. Cửa sổ chấm bắt đầu 01/2013 và kết thúc 07/2023. Ảnh dữ liệu tháng 8/2024.')
table([['Mẫu','Tháng','Khoản vay','Người vay','Có biến cố'],['Tất cả','127','315.913','143.339','65.404'],['Khoản đầu tiên*','127','142.876','142.876','36.239'],['Estonia từ 2017','79','141.525','44.697','21.693'],['Phần Lan từ 2017','72','118.747','65.673','21.350']],[29,14,20,19,18],10.2,13.4,5)
p('* Khoản sớm nhất quan sát được của mỗi PartyId, kể cả lịch sử trước khi chấm. Các nhóm con chồng lấn với mẫu chính. Phần Lan thiếu bảy tháng giải ngân từ 04 đến 10/2020. Khi chấm riêng, đồng hồ học tính theo nhóm có khoản vay, do đó có thể nhận phản hồi muộn hơn lịch.',10.3,14.6)
head('Tín hiệu và mục tiêu')
p('Đích là có DefaultDate từ ngày giải ngân đến hết tháng t+12. Khoản đầu tháng có gần 13 tháng phơi nhiễm. Trường trống được xem là chưa ghi nhận biến cố trong cửa sổ. Nhãn được dùng từ đầu t+13. Đây là xác suất biến cố của nền tảng, khác D3+ ở khoản vay thế chấp.')
p('M2 dùng 24 nhóm tháng đã đủ nhãn và ca sớm ở các nhóm t−6 đến t−4. Đề xuất Any dùng thêm chỉ báo chưa ghi nhận thanh toán gốc hoặc lãi dương đến hết tháng giải ngân +3. Có 11.186 khoản như vậy trong mẫu chấm. Dùng ba nhóm địa lý. Không sử dụng lịch trả nợ sửa đổi.')
head('Kiểm tra chất lượng và giới hạn')
p('Đọc 7.936.785 giao dịch. Trong các dòng có gốc hoặc lãi dương, 14.020 dòng không khớp mã vay và bị loại. Không có ngày vỡ nợ trước giải ngân. Thay nhãn ở nửa sau chuỗi để kiểm tra các quyết định trước lúc nhãn mới có thể xuất hiện.')
p('Ảnh chụp hồi cứu có thể chứa điều chỉnh hoặc ghi nhận ngược ngày. Dữ liệu độc lập về nguồn và địa lý, cùng một phần lịch kinh tế. '+ref('https://www.bondora.com/marketing/media/LoanData.zip','Hồ sơ vay')+' và '+ref('https://www.bondora.com/marketing/media/RepaymentsData.zip','giao dịch')+' chỉ dùng để dựng bảng tổng hợp. HAMP chưa đủ chuỗi lịch sử truy xuất được để chấm cùng thiết kế.',10.2,14.5,4,grey)
end()
start(3,'Đối chứng    /    Ngân sách 1 bp','Phương pháp nào giữ được ngân sách?','Trên Bondora, mức hại bình quân tính đến từng mốc phải ≤ 1 bp. Các cột số liệu là bp, ngoại trừ cột cuối đếm số mốc vượt ngân sách của nghiên cứu.')
rows=[['Quy tắc','MAE','Hại TB','Hại đỉnh','TB lũy kế tối đa','Vượt']]
for name,m in [('M2 giữ nguyên','zero'),('Trần mỗi tháng','cap'),('Dự phòng chung','greedy'),('Tách 13 sổ','split'),('Nhận trọn hoặc bỏ','gate'),('Gradient có trễ','ogd'),('Hedge với dự phòng','ew'),('CP cùng ngân sách','cp_plus'),('Trộn đều 7 chính sách','uniform'),('Trộn có bảo đảm','certified'),('CP theo sai số ròng*','cp_native'),('Cổng ròng*','net_gate'),('Any tự do*','Any')]:
 u=a.loc[m];rows.append([name,fmt(u.mae,3),fmt(u.down,3),fmt(u.peak,2),fmt(u.prefix,3),str(int(u.breaches))])
table(rows,[32,14,13,14,16,11],9.95,13.1,4.1)
p('* Ba hàng cuối đặt mục tiêu khác. CP theo sai số ròng thực hiện phép chiếu của Bernasconi de Luca và cộng sự trên 13 chuỗi luân phiên với hàm mất mát cộng hằng số. CP thỏa ràng buộc tương đối của chính nó. Cổng ròng cho phép dùng lợi ích trước đó bù tháng xấu. Any tự do không có ràng buộc.',10.4,14.5)
head('Cùng mục tiêu mới so sánh trực tiếp')
p('CP cùng ngân sách dùng phép chiếu về nền, cập nhật gradient có trọng số và sổ phần hại dương. Dự phòng chung, 13 sổ và CP cùng ngân sách đều cho MAE 673,052 bp. So M2, dự phòng chung giảm 0,331 bp, khoảng 95% [−0,528 đến 1,173].',11,15.4)
p('Bản trộn có bảo đảm tăng MAE 0,116 bp so với trần mỗi tháng, khoảng [0,030 đến 0,203], và tăng 0,024 bp so với trộn đều, khoảng [−0,036 đến 0,082]. Khoảng thăm dò lấy lại chênh lệch đã ghi theo khối tròn 12 tháng, 10.000 lần, chưa hiệu chỉnh nhiều so sánh.',10.6,14.8)
end()
start(4,'Phát hiện hậu nghiệm    /    Cơ chế hòa','Vì sao 13 sổ lại cho cùng dự báo?','Khi không có số dư để chuyển sang tháng khác, sổ chung không tận dụng được lợi thế chia sẻ ngân sách. Ngưỡng dưới đây được tính sau khi quan sát nhãn.')
call('Khi chi hết, số tiền có thể dùng tháng này bằng <b>β cộng phần được hoàn từ quyết định cách đây 13 tháng</b>. Nếu đề xuất luôn lớn hơn hoặc bằng khoản đó, hai cách quản lý ngân sách thực hiện cùng một bước trong mọi tháng.')
head('Số tháng có dự báo khác nhau trên Bondora')
u=get('saturation').query("sample=='Bondora'")
for j,row in u.iterrows():
 y=t+12;label(L,y,'β = '+str(int(row.beta))+' bp',10.2,'B',ink)
 x0=L+80;box(x0,y-9,340,10,light);w=340*row.number_different/25
 if w:box(x0,y-9,w,10,teal)
 label(R,y,str(int(row.number_different))+' / 127',10,'B',teal,True)
 t+=21
t+=4
p('Trục thanh từ 0 đến 25 tháng. Tại β = 1, cỡ đề xuất nhỏ nhất là 9,18 bp, còn bước thực hiện lớn nhất là 5 bp. Với dữ liệu đã quan sát, điều kiện chi hết còn đúng tới β ≈ 4,088 bp. Vượt mức này chỉ có nghĩa điều kiện đủ đã mất.',10.5,14.8)
rows=[['Ngân sách','MAE sổ chung','MAE 13 sổ','Lợi thế sổ chung','Khoảng 95%']]
for B in (1,5,10,25):
 r=stat.query("sample=='Bondora' and beta==@B").set_index('method')
 q=get('paired').query("sample=='Bondora' and beta==@B and target=='greedy' and rival=='split'").iloc[0]
 rows.append([str(B)+' bp',fmt(r.loc['greedy'].mae,3),fmt(r.loc['split'].mae,3),fmt(q.delta,3),f'{fmt(q.lo12,3)} đến {fmt(q.hi12,3)}'])
table(rows,[16,20,17,19,28],9.9,13.2,4.8)
head('Đối chiếu với nguồn đã dùng')
p('Ở β = 1, Fannie C có 46/99 tháng khác nhau. Sổ chung giảm MAE 0,532 bp [0,149 đến 0,929]. Freddie có 21/46 tháng khác nhau, giảm 0,200 bp [−0,088 đến 0,481]. Hai nguồn này dùng lại dự báo từ giai đoạn 4.')
p('Riêng Estonia và Phần Lan, chênh lệch lần lượt là 0,057 và 0,222 bp. Cả hai khoảng 12 tháng đều chứa 0. Tái khởi động trên Bondora giai đoạn trước 2020 và từ 2020 cũng cho kết quả hòa ở β = 1.',10.6,15)
end()
start(5,'Kết quả lý thuyết    /    Regret','Giới hạn nào thực sự chứng minh được?','Một chuyên gia là một chính sách dự báo chạy với sổ riêng trên cùng lịch sử. Ta so với chuyên gia cố định tốt nhất sau khi quan sát toàn kỳ, kể cả khi bản thân chính sách ấy cập nhật theo thời gian.')
head('Đối với quy tắc giai đoạn 4')
p('Chọn nền luôn chính xác và đề xuất cách nền đúng β mỗi tháng. Quy tắc gốc chi hết β và mất thêm βT so với nền. Đây là cận trên đạt được. Tổng hại tuân thủ ngân sách nhưng sai số tích lũy tăng tuyến tính.')
p('Mạnh hơn, có hai chính sách khả thi được ấn định trước, một chính sách chi sớm và một chính sách chờ. Với khả năng tích lũy toàn bộ số dư, trên một họ kịch bản đối kháng, mọi người học an toàn đều có regret kỳ vọng ít nhất (7/36)βT trừ một số hạng bậc thấp hơn. Trang 7–8 nêu điều kiện chính xác.')
head('Đối với phiên bản trộn có trần số dư')
call('<b>Regret tối đa ≤ 2(β + H) √(T C log K)</b><br/>C = 1/8 + (d − 1)/4 + H/(4β). K là số chính sách, d là độ trễ phản hồi. H là trần số dư của từng chính sách. Với H/β và K cố định, bậc theo d và T khớp với cận dưới ở trang 10 khi T chia hết cho d.')
p('Thử K = 7, H = 12β, d = 13. Trọng số giảm theo sai số các tháng đã có nhãn. Khi chuyển trọng số sang một chính sách còn nhiều số dư, bản trộn có thể chi quá tay. Ta co bước về nền để bù rủi ro này. Trên Bondora, hệ số co là 0,870.')
table([['Bondora, β = 1','Tổng qua 127 tháng','Bình quân tháng'],['Regret quan sát','16,72','0,132 bp'],['Cận theo dữ liệu','528,06','4,158 bp'],['Cận lý thuyết','1.011,56','7,965 bp']],[37,33,30],10.4,13.7,5)
p('Chuyên gia tốt nhất bị giới hạn đạt MAE 673,123 bp. Cận còn rộng. Đã thử 216 chuỗi mô phỏng và kiểm tra phản ví dụ khi bỏ hệ số co. Các thử nghiệm kiểm tra cài đặt, không thay thế phản biện toán học.',10.6,15)
p('Thông số β = 1 bp được kế thừa từ giai đoạn 4 để kiểm chứng cùng giả thuyết. Không có giả định rằng 1 bp là ngưỡng phù hợp về mặt kinh tế cho danh mục châu Âu.',10.5,15,3,grey)
end()
start(6,'Tính mới    /    Quyết định nộp bài','Đóng góp còn đủ sức nhắm Q1 không?','Khuyến nghị giữ hướng lý thuyết và nghiên cứu cơ chế. Bằng chứng hiện tại chưa hỗ trợ bài báo khẳng định ưu thế dự báo hoặc khả năng áp dụng phổ quát.')
head('Tiền lệ gần nhất cần trích dẫn')
p(ref('https://ecmlpkdd-storage.s3.eu-central-1.amazonaws.com/former-websites/2021/wp-content/uploads/2021/07/sub_271.pdf','Conservative Online Convex Optimization')+' đã dùng phép chiếu quanh nền và giả tổn thất có trọng số. '+ref('https://proceedings.mlr.press/v48/wu16.html','Conservative Bandits')+' đã tích lũy ngân sách theo thời gian. Do đó, phép chiếu và sổ dự phòng riêng lẻ khó tạo đóng góp chính.')
p(ref('https://arxiv.org/abs/1902.10433','Adaptive Hedging under Delayed Feedback')+' và '+ref('https://arxiv.org/abs/2605.23351','Prudent-Banker')+' cho thấy học với trễ và bảo vệ so với nền đã được nghiên cứu. Bài thứ hai xét phản hồi bandit và regret. Ở đây ta quan sát toàn bộ sai số sau trễ và chặn tổng phần hại dương tại mọi mốc.')
p(ref('https://arxiv.org/abs/2306.08470','Bandits with Replenishable Knapsacks')+' nghiên cứu tài nguyên được bổ sung. '+ref('https://proceedings.neurips.cc/paper/2020/file/1f10c3650a3aa5912dccc5789fd515e8-Paper.pdf','Emek và cộng sự')+' nghiên cứu chi phí chuyển chính sách có trạng thái. '+ref('https://arxiv.org/abs/2510.22579','Sarkar và Sinha')+' cho cận vi phạm tích lũy xấp xỉ. Cần đối chiếu giả thiết trước khi khẳng định khác biệt về định lý.')
head('Điểm mới có thể bảo vệ sau thẩm định')
call('Một bài toán thống nhất cho hai kết quả. Nếu cho phép tích lũy không giới hạn thì có lớp đối chứng khiến regret tuyến tính là không thể tránh. Khi chặn số dư từng chuyên gia, có thể trả chi phí đổi trọng số mà vẫn giữ ngân sách mọi mốc. Điều kiện chi hết giải thích kết quả hòa ngoài nguồn.')
head('Ba điều kiện trước khi nộp')
p('<b>1.</b> Nhờ phản biện độc lập kiểm tra phép quy giản về bài toán có trạng thái và chứng minh cận dưới. <b>2.</b> Làm chặt cận theo H, thu hẹp khoảng cách giữa đối chứng có trần và chính sách gốc. <b>3.</b> Khóa thiết kế trước khi dùng một danh mục thế chấp mới có lịch D1/D2, chọn β theo tổn thất kinh tế và báo cáo cả khi các chính sách trùng nhau.',11,16)
p('Rà soát có mục tiêu, chưa phải tổng quan hệ thống. Gói tài liệu gồm 10 bài nghiên cứu và 1 hướng dẫn dữ liệu. Một số tài liệu là bản thảo. Hồ sơ này chưa xác nhận quyền ưu tiên khoa học.',10.2,14.5,3,grey)
end()
from html import escape
from pathlib import Path
import re
txt=Path('THEORY.md').read_text().splitlines()
def maths(v):
 v=escape(v).replace('₊','<sub>+</sub>').replace('**','')
 v=re.sub(r'_\{([^{}]+)\}',r'<sub>\1</sub>',v)
 v=v.replace('^{t−1}','<super>t−1</super>')
 v=re.sub(r'_([A-Za-z0-9]+)',r'<sub>\1</sub>',v)
 return v
for i,(a1,a2,name,sub) in enumerate([
 (3,29,'An toàn và đối chứng tích lũy','Đặt bài toán rồi xây hai chính sách khả thi. Cả hai đều ra quyết định theo cùng lịch thông tin.'),
 (31,52,'Cận dưới và chi phí đổi trọng số','Tiếp phần 2. Kỳ vọng dưới đây lấy trên dữ liệu giả định và ngẫu nhiên của thuật toán.'),
 (54,78,'Kiểm soát tổng hại và regret','Phân tích bản trộn với số dư bị chặn. Chọn trước T và độ trễ d cố định.'),
 (80,94,'Độ trễ và cơ chế chi hết','Giới hạn của định lý, cận dưới theo độ trễ và điều kiện để hai quy tắc dự phòng trùng nhau.')]):
 start(7+i,'Phụ lục toán học   /   '+str(i+1),name,sub)
 for ln in range(a1,a2+1):
  raw=txt[ln-1]
  if not raw or raw.startswith('## ') and ln!=90:continue
  if raw.startswith('#'):
   t+=5;t+=block(raw.strip('# '),sz=12.5,lh=16,col=teal,b='B',y=t)+6
  elif raw.startswith('    '):
   s=maths(raw.strip());h=block(s,M-20,10.6,15,draw=False)+11
   box(L,t,M,h,mist);block(s,M-20,10.6,15,ink,'B',L+10,t+5);t+=h+5
  else:p(maths(raw).replace('- Khối','• Khối'),10.85,16.1,6.7)
 if i==3:
  head('Kiểm tra số học của hai chuyên gia')
  table([['N','E mô phỏng','E lý tưởng','L mô phỏng','L lý tưởng'],['50','1,346','1,667','3,697','5,500'],['200','1,656','1,667','5,175','5,500'],['1.000','1,663','1,667','5,489','5,500'],['4.000','1,667','1,667','5,497','5,500']],[12,22,22,22,22],9.9,13,4)
  p('Mỗi cấu hình dùng 2.000 lần lặp, d = 13. Báo cáo lợi ích trung bình chia cho βN ở khối hoạt động. L xét riêng nhánh có cơ hội ở khối cuối. Cột lý tưởng giả định luôn được đi đủ bước.',10,14)
 end()
c.save()
