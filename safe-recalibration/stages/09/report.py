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
c=canvas.Canvas('report.pdf',pagesize=A4)
c.setTitle("Minimax cho từng lịch trả nhãn")
c.setSubject('Giai đoạn 9, bảo đảm ngân sách và nhãn bất thường')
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
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Dự báo tín dụng với nhãn trễ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    05',9,'B',teal,True);c.showPage()
def table(rows,weights,sz=10.9,lh=15,py=8):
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
idx=pd.read_csv('references.csv').set_index('file')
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
def para(s):p(s,12.15,18.65,11)
def note(s):p(s,10.85,15.5,8,grey)
start(1,'Giai đoạn 9    /    Kết luận','Khi nào một lịch trả nhãn khó học?','Hiệu chỉnh dự báo rủi ro tín dụng dưới ngân sách hại tích lũy. Bản nghiên cứu ngày 28/12/2026, chưa qua phản biện độc lập.')
call('<b>Đáng tiếp tục theo hướng lý thuyết. Chưa nên nộp Q1.</b> Bản chứng minh mới đưa ra hai cận cùng bậc cho mỗi lịch đã biết. Khi lịch chưa biết, quy tắc thích nghi giữ an toàn nhưng mức cải thiện sai số trên dữ liệu tín dụng còn chưa rõ.')
head('Hai lịch có cùng tổng thời gian chờ')
para('Xét 256 lượt với tổng cộng 3.960 lượt chờ. Lịch A chỉ giữ 16 nhãn đầu đến hết kỳ. Lịch B trả mọi nhãn sau 17 lượt. Chỉ số độ khó Γ của B lớn gấp khoảng 2,09 lần A. Con số này so sánh độ phức tạp, không dự đoán tỷ lệ MAE hay regret thực tế.')
for s,val,col in [('A    Trễ dồn ở đầu',31.492,teal),('B    Trễ đều',65.968,rust)]:
 label(L,t+14,s,10.8,'B');box(L+132,t,315,19,light);box(L+132,t,val*315/70,19,col);label(R,t+14,fmt(val,3),11,'B',ink,True);t+=32
t+=10
head('Ba kết luận cần phân biệt')
table([['Câu hỏi','Kết quả GD9'],['Biết lịch từ đầu','Đề xuất bậc minimax cho từng lịch, tính cả trần số dư của chuyên gia và ngân sách ở mọi tiền tố.'],['Chỉ biết nhãn khi tới','Bộ học bỏ cập nhật quá cũ. Sổ thật vẫn giữ toàn bộ khoản chờ tới khi quyết toán. Cận riêng có thể lỏng hơn.'],['Cải thiện dự báo','Trong thử nghiệm chính, MAE giảm 0,00045 bp, hại trung bình tăng 0,00082 bp. Khoảng 95% cho chênh MAE chứa 0.']],[29,71])
note('Đơn vị bp là điểm cơ bản, bằng 0,01 điểm phần trăm. Hại là phần tăng dương của sai số tuyệt đối so với dự báo nền. Regret so với một chính sách cố định tốt nhất khi nhìn lại toàn kỳ.')
note('Đọc cùng THEORY.md để kiểm tra các bất đẳng thức, REVIEW.md để xem phản biện, và results/ để đối chiếu số liệu.')
end()
start(2,'Giai đoạn 9    /    Định lý','Độ khó của lịch đã biết','Có K chính sách nhân quả. Mỗi kỳ được cấp β. Người học được tích lũy, còn mỗi chính sách đối chứng chỉ có thể giữ số dư đến H. Đặt h = H/β.')
eq(r'I_i=\{i,\ldots,\min(T,i+d_i-1)\},\qquad \Gamma(d)=\max_{p\in\Delta_T}\sum_i\sqrt{p(I_i)}',13.3)
para('Nhãn i đến trước quyết định i + d<sub>i</sub>. Khoảng I ghi các lượt mà nhãn đó còn bị giữ. p là cách phân bổ tổng khối lượng 1 trên T lượt. Γ tối đa hóa tổng căn khối lượng nằm trong từng khoảng.')
eq(r'V_d=\Theta_{m,K}\left(\beta\min\{T,\,h+\Gamma(d)\}\right)',16)
para('V là regret kỳ vọng trong trường hợp xấu nhất sau khi chọn chiến lược tốt nhất. Cố định K ≥ 2, bước tối đa m ≥ 11 theo đơn vị β, quan sát đầy đủ khi nhãn về. Trường hợp m nhỏ hơn 11 còn thiếu chiều dưới theo h.')
head('Vì sao hai cận khớp nhau?')
table([['Bước','Lập luận'],['1   Hình học','Tô các khoảng chồng nhau bằng màu rời nhau. Mỗi màu tạo ra một chuỗi luôn có phản hồi trước bước tiếp. Giá phủ tối ưu bằng Γ.'],['2   Cận trên','Mỗi chuỗi dự đoán đồng thời lợi ích và hại. Tổng sai số ở mọi tiền tố có bậc Γ. Một sổ chung xử lý chênh lệch giữa dự đoán và tiền thật.'],['3   Cận dưới','Dùng dấu Gaussian trên các khoảng để buộc regret ít nhất βΓ/π. Một trò chơi hai nhánh buộc trả thêm theo h khi h đủ lớn so với Γ. Lấy cận lớn hơn.']],[25,75],10.5,14,6)
call('Đã giải bằng quy hoạch tuyến tính cả 120 lịch phân biệt ở T = 5 trong trò chơi nhị phân. Tỷ số giá trị tính được trên Γ nằm từ 0,3918 tới 0,5000, phù hợp với khoảng [1/π, 1/2]. Phép thử chỉ bao phủ trò chơi con.')
note('Công thức Γ là chuyên biệt hóa giá phủ chuỗi trong Gatmiry &amp; Schneider (2024). Thuật toán biết lịch chỉ dùng làm mốc khi dự kiến được thời gian trả nhãn.')
end()
start(3,'Giai đoạn 9    /    Thuật toán','Khi nhãn về muộn bất thường','Hai luồng xử lý tách biệt giúp bộ học ngừng chờ thông tin cũ mà vẫn giữ tiền cho rủi ro chưa quan sát.')
head('Ba thao tác ở mỗi kỳ')
para('<b>1. Quyết toán.</b> Với mỗi nhãn về, thay khoản dự phòng bằng phần hại thực. Cập nhật sai số vector nếu quan sát này chưa bị loại khỏi phần học.')
para('<b>2. Kiểm tra tuổi.</b> Đếm q nhãn cũ chưa về và còn theo dõi. Tăng W thêm 1 + q. Ngừng dùng cho học những nhãn có tuổi vượt hai lần căn W. Các nhãn ấy vẫn nằm trong sổ quyết toán.')
para('<b>3. Ra quyết định.</b> Trộn đề xuất theo lợi ích và số dư ảo. Khi thiếu tiền thật, co bước còn tối đa nửa đơn vị đến khi đạt điều kiện dừng. Dự đoán vector cho lượt vừa chọn mà chưa xem nhãn.')
head('Cận không cần biết lịch trước')
eq(r'C(d)=\min_{U\subseteq [T]}\left\{|U|+\sqrt{T+\sum_{i\notin U}(|I_i|-1)}\right\}',14)
para('Regret được chặn trên theo bậc β min(T, h + C). U là tập tốt nhất nếu chọn sau khi thấy cả lịch. Thuật toán không cần biết U. Số quan sát bị loại tối đa bằng căn W cuối kỳ.')
call('<b>Điểm còn mở.</b> Với T = n⁶, chia n² khối dài n⁴, cho n² nhãn đầu mỗi khối chờ đến sau khối và các nhãn khác về ngay lượt sau. Khi đó Γ có bậc n³ còn C có bậc n⁴. Khoảng cách này nằm ở hai biểu thức bảo đảm. Chưa có cận dưới buộc mọi thuật toán thích nghi chịu khoảng cách đó.')
head('Số nhãn đang chờ trong thử nghiệm rải rác')
tr=get('trace');tr=tr[(tr.method=='adaptive')&(tr.schedule=='sparse')]
for k in [0,10,20]:
 yy=t+89-4*k
 line(L+24,yy,R,yy,'#CEDBE1');label(L+16,yy+3,str(k),9,'P',grey,True)
for key,col in [('pending',rust),('tracked',teal)]:
 vals=tr[key].to_numpy()
 for j in range(1,len(vals)):
  x0=L+24+(M-24)*(j-1)/239
  line(x0,t+89-4*vals[j-1],x0+(M-24)/239,t+89-4*vals[j],col,1.55)
label(L+24,t+106,'2005',9,'P',grey);label(R,t+106,'2024',9,'P',grey,True)
label(L+119,t+106,'Sổ dự phòng',10,'B',rust);label(L+259,t+106,'Phần học',10,'B',teal)
t+=119
note('Kiểm tra bổ sung sau phân tích chính gồm 12 chuỗi giả lập dùng sát ngân sách. Tất cả 88 đợt co đều kết thúc. Kiểm tra lại từng khoản dự phòng từ nhãn đã về cho kết quả khớp. Không có đợt co nào trong hai mẫu tín dụng.')
end()
start(4,'Giai đoạn 9    /    Kiểm định','Lợi ích về sai số còn rất nhỏ','SBA 7(a) có 1.073.636 hồ sơ trong 240 tháng kiểm định. LendingClub có 262.992 hồ sơ trong 24 tháng. Dùng lại bảng đếm GD8, trọng số bằng nhau theo tháng. Lịch trễ đều là giả lập.')
head('SBA • 12 nhãn trễ rải rác • β = 1 bp')
rows=[['Phương pháp','MAE','Hại TB','Hại đỉnh','Regret']]
data=get('metrics');sub=data[(data.schedule=='sparse')&(data.beta==1)].set_index('method')
for key,title in [('zero','Nền'),('cap','Trần mỗi tháng'),('equal','Trộn đều'),('gd8','GD8'),('schedule','Biết lịch'),('keep','Giữ mọi nhãn'),('adaptive','Thích nghi')]:
 r=sub.loc[key];rows.append([title,fmt(r.mae,5),fmt(r.down,5),fmt(r.peak,4),fmt(r.regret,3)])
table(rows,[33,19,17,16,15],10.3,13,4.6)
note('Đơn vị bp. Regret là tổng toàn kỳ. Lịch nền 13 tháng, cứ 20 tháng kéo một nhãn tới 180 tháng. Bộ học cho 6 nhãn hết hạn, đỉnh số nhãn theo dõi giảm từ 21 xuống 18. Tiền vẫn khóa cho cả 21 khi cần.')
head('Ảnh hưởng riêng của quy tắc hết hạn')
table([['Thích nghi trừ giữ mọi nhãn','Chênh lệch','Khoảng 95% • khối 12 tháng'],['MAE, rải rác','−0,000447','[−0,001771, +0,000636]'],['Hại trung bình, rải rác','+0,000824','[+0,000002, +0,002125]'],['MAE, dồn đầu kỳ','−0,003445','[−0,008581, −0,000012]']],[40,21,39],10,13,5)
para('Với khối 24 tháng, khoảng MAE khi trễ dồn chạm 0. Hại trung bình tăng ở cả hai lịch tại β = 1. Không có cơ sở kết luận cải thiện ổn định. Cả 196 dòng so sánh đều tôn trọng ngân sách tích lũy, dù hại một tháng có thể vượt β.')
note('Bootstrap tròn 10.000 lần trên chênh lệch đã chạy, không hiệu chỉnh đa kiểm định. Mẫu LendingClub không có nhãn kiểm định kịp về trong kỳ. Chỉ kiểm tra khả năng vận hành khi thiếu phản hồi.')
end()
start(5,'Giai đoạn 9    /    Thẩm định','Đóng góp nào đáng bảo vệ?','Đối chiếu theo định lý và thử quy giản. Các liên kết tới PDF ở cột trái. Bốn bản lưu riêng có mã SHA-256 trong references.csv.')
table([['Nguồn','Tiền lệ gần nhất và tác động'],[cite('Temporal','Gatmiry &amp; Schneider')+'<br/>COLT 2024','Định lý 3, 4, 14 và 15 cho phủ chuỗi và tính tối ưu trên đồ thị bắc cầu. Γ đứng riêng có giá trị giải thích trong bài toán này, khó bảo vệ như phát hiện mới.'],[cite('Skipping','Zimmert &amp; Seldin')+'<br/>AISTATS 2020','Thuật toán 2 và định lý 2 đã dùng lượng phản hồi còn treo để bỏ qua các quan sát quá trễ.'],[cite('Reduction','Ryabchenko và cộng sự')+'<br/>2026, bản v2','Định lý G.1 và hệ quả G.2 cho cận kiểu C trong tối ưu lồi. Tính mới của ngưỡng tuổi riêng lẻ thấp.'],[cite('Pacing','Braverman và cộng sự')+'<br/>2026, bản v1','Điều tiết chi tiêu có tiền lệ. Giả thiết 2.1 gặp trở ngại khi lợi ích dương và phí bằng 0 kéo dài. Một phép đổi biến khác vẫn có thể thu hẹp đóng góp.']],[34,66],10.6,14.3,7)
head('Điểm nên đặt ở trung tâm bản thảo')
para('Bổ đề ở mục 4 của THEORY.md chuyển sai số vector cộng dồn trên mọi tiền tố thành cận regret trong khi người học vẫn giữ đủ tiền. Nút khó nằm ở sổ ảo có thể âm và mức chênh giữa tiền đang khóa với chi phí dự đoán. Trên thử nghiệm chính, số dư ảo từng xuống khoảng −5,73 đơn vị.')
head('Một phản ví dụ ngắn')
para('Cho hai chính sách đi lần lượt (1, 1) và (0, 2). Nếu mỗi bước đều gây hại bằng chính độ dài của nó, từng chính sách đều hợp lệ. Đổi từ chính sách đầu sang chính sách sau làm tổng hại thành 3 khi ngân sách chỉ là 2. Vì vậy cần kiểm soát trực tiếp ngân sách khi thay đổi trọng số.')
call('<b>Điều kiện để cân nhắc Q1.</b> Phản biện độc lập bổ đề chuyển và phép quy giản về điều tiết chi tiêu. Ưu tiên khép khoảng cách khi chưa biết lịch. Nếu theo hướng ứng dụng, cần dữ liệu có thời điểm nhận nhãn thực, kiểm định ngoài mẫu mới và đủ tình huống ngân sách ràng buộc.')
note('Đối chiếu có mục tiêu chưa xác nhận quyền ưu tiên. Cận lý thuyết có hằng số lớn, chưa phù hợp để định mức ngân sách vận hành. Tất cả dữ liệu phát lại mang tính nghiên cứu.')
end()
c.save()
