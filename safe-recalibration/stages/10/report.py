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
c.setTitle("Minimax khi chưa biết lịch trả nhãn")
c.setSubject('Giai đoạn 10, giá thông tin về lịch và ngân sách an toàn')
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
start(1,'Giai đoạn 10    /    Kết luận','Phải trả giá bao nhiêu khi chưa biết lịch?','Học trực tuyến an toàn với nhãn về sai thứ tự. Đánh giá phương pháp, giới hạn thông tin và hai nguồn tài chính mới. Bản nghiên cứu chưa qua phản biện độc lập.')
call('<b>Kết quả lý thuyết mạnh hơn GD9.</b> Một quy tắc dùng chung mọi lịch có cận regret cùng bậc với khi biết trước lịch. Trong trò chơi nhị phân bốn lượt, giá trị tối ưu vẫn tăng đúng 1/6 theo tiêu chuẩn cạnh tranh tệ nhất. Hai kết luận này tương thích.')
head('Khi chỉ thấy nhãn đã về')
eq(r'R_n^{\rm original}\ \leq\ C_{m,K}\,\beta\min\{n,\ h+\Gamma_n(d)\}',16)
para('Regret là tổng sai số vượt quá chính sách cố định tốt nhất nhìn lại toàn kỳ. Mỗi lượt được cấp ngân sách β. Mỗi chuyên gia có trần số dư h tính theo β. Γ đo cấu trúc các khoảng chờ. Chỉ số này dùng để phân tích sau khi chạy.')
head('Ba mức độ bằng chứng')
table([['Phát hiện','Bằng chứng và giới hạn'],['Cùng bậc minimax','Bản chứng minh theo từng đường đi, ghép bổ đề vector mới với kết quả GD9. Cố định số chuyên gia K và bước tối đa m ≥ 11.'],['Hệ số 7/6','Kiểm tra hai chiều bằng phân số trên 24 lịch. Ở độ dài chia hết cho bốn có cận dưới 7/6 cho trò chơi con.'],['Giá trị thực nghiệm','SBA 504 cho MAE cao hơn GD9 khoảng 0,0017 bp ở so sánh chính. Trên CFPB, hai phương pháp có cùng MAE tại β = 1.']],[31,69])
call('<b>Quyết định.</b> Nên phát triển bản thảo nhắm Q1 theo hướng lý thuyết. Chưa nên nộp ngay. Bằng chứng thực nghiệm hiện chưa ủng hộ tuyên bố tăng độ chính xác trong tín dụng.')
note('Đọc THEORY.md để kiểm tra lập luận, REVIEW.md để đối chiếu tiền lệ. Mã nguồn và kết quả nằm trong stages/10 của nhánh research/safe-recalibration.')
end()
start(2,'Giai đoạn 10    /    Chứng minh','Một quy tắc dùng chung mọi lịch','Sau mỗi quyết định, bộ học dự đoán đồng thời lợi ích và hại của người học cùng các chuyên gia. Khi nhãn về, bộ học mới biết sai số của dự đoán vector.')
head('Phương trình hiệu chỉnh')
eq(r'v=R+\sum_{i\in P} b_i\frac{v-a_i}{\sqrt{q_i+(v-v_{\rm old})^2+(v-a_i)^2}}',14)
para('Tính riêng từng tọa độ. R là tổng sai số đã biết, P là tập nhãn cũ đang treo, a là hướng dự đoán khi phát hành nhãn, b là độ rộng tọa độ. q bắt đầu từ 1 rồi cộng bình phương các thay đổi của hướng. Hai đầu đoạn R cộng trừ tổng b luôn kẹp một nghiệm.')
para('Chọn vector dự đoán có tích vô hướng lớn nhất với v trong tập cho phép. Cơ chế giữ tiền vẫn dự phòng toàn bộ bước đến khi có nhãn thật. Phần dự đoán không được phép cấp thêm tiền.')
head('Tại sao điều này khép khoảng cách của GD9?')
table([['Bước','Lập luận'],['1   Tách sai số','Trước khi nhãn về, chặn gia số hướng trên khoảng chờ bằng bất đẳng thức theo đường đi đã làm trơn. Sau khi về, sai số nằm trong R.'],['2   Khử tích chéo','Hệ số của gia số trong phần tuyến tính đúng bằng v nhờ phương trình trên. Tổng tích tương ứng viết được thành chênh các bình phương.'],['3   Thu được Γ','Chuẩn hóa bình phương gia số thành phân phối trên các lượt. Định nghĩa Γ chặn tổng căn khối lượng các khoảng. Ghép với bổ đề sổ chung GD9.']],[29,71],10.8,14,6)
eq(r'\Gamma_n(d)=\max_{p\in\Delta_n}\sum_{i=1}^n\sqrt{p(\{i,\ldots,\min(n,i+d_i-1)\})}',13)
note('Cận yêu cầu quan sát đầy đủ khi nhãn về và lưu được mọi nhãn treo. Không bao phủ giới hạn bộ nhớ cứng hoặc chỉ thấy kết quả của hành động đã chọn. Hằng số còn lớn.')
end()
start(3,'Giai đoạn 10    /    Giá thông tin','Khi nào biết lịch giúp ích?','Xét trò chơi con với nhãn 0 hoặc 1, dự báo trong [0, 1], hai chuyên gia cố định 0 và 1. Giá cạnh tranh là tỷ số tệ nhất so với chiến lược tối ưu biết riêng từng lịch.')
call('<b>Bằng chứng chính xác ở T = 4.</b> Một chiến lược dùng chung các lịch sử quan sát giống nhau cần trả ít nhất 7/6 lần giá biết lịch trong trường hợp xấu nhất. Một chiến lược khả thi đạt đúng mức này.')
rows=[['Số lượt','Lịch','Cặp lịch và nhãn','Biến hành động','Tỷ số']]
for r in get('lp').itertuples():
 rows.append([str(r.T),str(r.schedules),str(r.paths),str(r.variables),fmt(r.ratio,5)])
table(rows,[16,13,26,25,20],10.9,14,5.5)
note('Các dòng tính bằng quy hoạch tuyến tính. Riêng T = 4 đã kiểm tra lại bằng phân số với 24 chứng chỉ biết lịch và một chứng chỉ chung. Có thể chạy python rational.py mà không cần tối ưu lại.')
head('Từ bốn lượt sang chuỗi dài')
para('Thay mỗi lượt bằng b lượt, giữ lại toàn bộ nhãn của một khối tới đầu khối được chỉ định. Nếu nhãn giống nhau trong khối, lấy trung bình các hành động sẽ thu về một quyết định trong trò chơi bốn lượt.')
para('Với nhãn khác nhau trong khối, lấy mẫu một nhãn đại diện khi khối được trả. Tính tuyến tính theo hành động và tính lõm của mất mát chuyên gia tốt nhất cho thấy giá biết lịch tăng đúng b lần.')
eq(r'P_4=7/6,\qquad P_{4b}\geq 7/6\quad (b=1,2,\ldots)',14)
note('Chưa có đẳng thức tổng quát cho 4b. Tỷ số này không đo lợi ích của thuật toán GD10 cụ thể, không phải tỷ lệ tăng MAE của mô hình tín dụng.')
end()
start(4,'Giai đoạn 10    /    Dữ liệu','Kết quả trên hai nguồn mới','SBA 504 gồm 142.743 hồ sơ kiểm định trong 276 tháng. CFPB gồm 40.622 khiếu nại thế chấp kiểm định trong 640 ngày. Mỗi kỳ có trọng số bằng nhau.')
head('MAE khi ngân sách mỗi kỳ bằng 1')
x=get('metrics');x=x[x.beta==1].pivot(index='method',columns='panel',values='mae')
rows=[['Phương pháp','SBA chặn 3 • bp','SBA đầy đủ • bp','CFPB • giờ lịch']]
for k,name in [('zero','Nền'),('cap','Trần mỗi kỳ'),('equal','Trộn đều'),('gd8','GD8'),('adaptive','GD9 thích nghi'),('gd10','GD10')]:
 rows.append([name]+[fmt(x.loc[k,col],5) for col in ['SBA3','SBAall','CFPB']])
table(rows,[29,24,25,22],10.6,14,5.3)
note('Hai cột SBA dùng cùng hồ sơ. Cột đầu chặn số charge-off ở 3 trước khi chia cho số giải ngân tháng. Nhãn về sau 12–37 kỳ. Cột thứ hai dùng tỷ lệ đầy đủ qua hết tháng t+36. CFPB đo số ngày lịch để chuyển ít nhất một nửa nhóm khiếu nại, quy đổi sang giờ.')
head('So sánh chính trên SBA chặn 3')
table([['GD10 trừ GD9','Chênh • bp','Khoảng 95% • khối 12 tháng'],['MAE','+0,001704','[−0,004910, +0,009162]'],['Hại trung bình','+0,007869','[+0,000165, +0,016901]']],[33,24,43],10.8,14,6)
para('Khi dùng khối 36 tháng, khoảng của cả hai chỉ số đều chứa 0. Quy tắc trần mỗi kỳ đạt MAE thấp nhất trên cả hai đích SBA ở β = 1. Không thấy cải thiện ổn định của GD10 so với GD9.')
call('Không vượt ngân sách trong 84 cấu hình. Trên dữ liệu thật không có đợt co bước. Trên 12 tình huống ép cạn tiền tổng hợp, cả 88 đợt co đều kết thúc. Chín phép thay nhãn và lịch chưa biết không làm thay đổi quyết định đã phát hành.')
note('Bootstrap tròn 10.000 lần. Ngày sự kiện SBA và ngày chuyển CFPB lấy từ hồ sơ hồi cứu, không xác nhận thời điểm dữ liệu vào hệ thống học.')
end()
start(5,'Giai đoạn 10    /    Phản biện','Phần nào có thể bảo vệ khi nộp bài?','Đối chiếu có mục tiêu. Liên kết ở cột trái dẫn tới PDF. Bảy tài liệu được lưu riêng kèm SHA-256 và vị trí đối chiếu trong references.csv.')
table([['Công trình','Kết quả đối chiếu'],[cite('Temporal','Gatmiry &amp; Schneider')+' · 2024','Giá phủ và bậc Γ khi đồ thị được công bố đã có. Hai lịch ba lượt cho thấy cam kết phân bổ chuỗi tối ưu từ đầu có thể bất khả thi khi lịch ẩn.'],[cite('Pacing','Braverman và cộng sự')+' · 2026','Phép chỉnh chi phí và cấu trúc hàm thế có tiền lệ. Giả thiết 2.1 có thể buộc tổng dư tuyến tính. Cận chi cuối kỳ chưa bảo đảm mọi tiền tố.'],[cite('Davis','Beiglböck &amp; Siorpaes')+' · 2015','Bất đẳng thức theo đường đi đã có. Ứng viên mới là cách dùng hệ số dự đoán được để tạo phương trình có nghiệm trước khi thấy nhãn.'],[cite('Direction','Li &amp; Li')+' · 20/12/2026','Đồ thị định trước và đảo chiều thông tin khác với việc buộc cùng một chính sách hoạt động trên mọi lịch có cùng lịch sử.'],[cite('CapacityGeometry','Xiang và cộng sự')+' · 2026','Nghiên cứu phản hồi một điểm có giới hạn lưu. GD10 lưu đầy đủ và có thông tin về mọi chuyên gia khi nhãn tới.']],[33,67],10.6,14,6.5)
head('Đề xuất cấu trúc bài báo')
para('Mở bài bằng câu hỏi có cần biết lịch để đạt đúng bậc regret hay không. Trình bày bổ đề vector và giá thông tin 7/6 trước. Đặt phần ngân sách cứng và thực nghiệm tài chính làm ứng dụng.')
call('<b>Trước khi nộp.</b> Ưu tiên phản biện độc lập phép khử tích chéo và bộ điều khiển GD9, tìm kết quả tương đương về lịch chưa biết, rồi siết phụ thuộc số chuyên gia. Chưa xác nhận quyền ưu tiên của định lý.')
note('Nguồn dữ liệu   '+ref('https://data.sba.gov/dataset/7a-504-foia','SBA 504 FOIA')+'     /     '+ref('https://www.consumerfinance.gov/data-research/consumer-complaints/','CFPB Consumer Complaint Database'))
end()
c.save()
