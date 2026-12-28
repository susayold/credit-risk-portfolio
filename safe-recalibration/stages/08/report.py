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
c.setTitle("Phản biện minimax và độ trễ biến thiên")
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
    box(L,798,M,0.7,'#CCDBDF');label(L,815,'Dự báo tín dụng với nhãn trễ     /     Hồ sơ nghiên cứu sơ bộ',9,'P',grey);label(R,815,f'{num:02}    /    05',9,'B',teal,True);c.showPage()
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
def para(s):p(s,11.55,17.45,9)
def note(s):p(s,10.2,14.5,6,grey)
start(1,'Giai đoạn 8    /    Kết luận','Học an toàn khi nhãn về sai thứ tự','Thẩm định định lý GD7 và kiểm định trên hai nguồn tín dụng mới. Bản nghiên cứu ngày 28/12/2026. Chưa qua phản biện độc lập.')
call('<b>Chưa nên nộp Q1 ở phiên bản này.</b> Hướng lý thuyết tiến thêm một bước. Dữ liệu mới chưa cho thấy lợi ích của co theo đợt. Ở phép thử chính, trộn đều có hại trung bình thấp hơn và sai số gần như trùng với phương pháp đề xuất.')
head('Định lý ứng viên')
eq(r'V(T,h,s)=\Theta_{m,K}\!\left(\beta\min\left\{T,\ h+\sqrt{T+s}\right\}\right)',16)
para('V là regret minimax trên lớp các lịch có tổng số lượt nhãn chờ không quá s. Regret đo tổng sai số so với chuyên gia cố định tốt nhất chạy từ đầu. Đặt h = H/β, với H là trần số dư của chuyên gia và β là ngân sách phần hại dương mỗi tháng.')
table([['Câu hỏi','Điều đã xác nhận trong giai đoạn này'],['GD7 có đứng vững?','Chưa tìm thấy lỗi làm sụp chứng minh trong phạm vi giả thiết. Đã chạy lại 120 cấu hình, giải 12 trò chơi nhị phân nhỏ và thử 1.416 cấu hình có lịch trễ thay đổi.'],['Có suy trực tiếp từ Braverman?','Ánh xạ được phí giả định và cấu trúc hàm thế. Còn vướng ràng buộc tại mọi mốc, quan hệ giữa chi phí và lợi ích, cùng các nhãn về sai thứ tự.'],['Có thêm giá trị thực tế?','Trong 16 cấu hình SBA, GD8 chỉ có MAE thấp hơn trộn đều ở 4 cấu hình và hại trung bình cao hơn ở cả 16. Không lần nào phải khởi động đợt co.']],[31,69],10.65,14.9,7)
head('Phạm vi đọc kết quả')
para('Tách bằng chứng toán học, thử số và hiệu quả ứng dụng. Hai nguồn dữ liệu độc lập với các giai đoạn trước nhưng các cấu hình trong mỗi nguồn dùng lại cùng khoản vay. Độ trễ báo cáo là giả lập. Bản thẩm định này do cùng nhóm thực hiện.')
note('Trong thư mục stages/08, THEORY.md chứa chứng minh, REVIEW.md chứa phản ví dụ và đối chiếu, protocol.md là kế hoạch đã ghi trước khi tổng hợp kết quả, references.csv có định vị trang của 7 PDF.')
end()
start(2,'Lý thuyết    /    Trễ thay đổi','Giá của thông tin còn thiếu','Nhãn i đến trước quyết định i + dᵢ. Chỉ sử dụng thông tin đã đến. Không giả định nhãn về đúng thứ tự, không yêu cầu biết trước lịch tương lai.'.replace('dᵢ','d(i)'))
para('Gọi b ở kỳ t là số nhãn cũ chưa về, S là tổng các b và M là mức chờ đồng thời lớn nhất tính tới thời điểm tương ứng. Mỗi lượt chỉ có thể làm số nhãn chờ tăng một. Do đó')
eq(r'S_T=\sum_{i=1}^T\min(d_i-1,T-i),\qquad M_T(M_T+1)/2\leq S_T.')
head('Một lỗi khi thay trực tiếp d bằng độ trễ từng kỳ')
para('Giả sử nhãn đầu trễ 100 kỳ và nhãn thứ hai trễ một kỳ. Trước lượt 3 chỉ biết nhãn thứ hai. Nếu lấy toàn bộ tiền tố đến lượt 2, thuật toán sẽ đọc nhãn đầu quá sớm.')
head('Cách sửa trong GD8')
para('Bộ điều khiển tính lại sổ theo thứ tự phát hành. Khi tính trọng số, cho phần hại chưa biết bằng 0. Khi cấp ngân sách, khóa toàn bộ bước chưa có nhãn. Việc giữ hai cách tính riêng ngăn người học dùng khoản hoàn chưa được xác nhận.')
para('Phép cập nhật sổ là 1-Lipschitz. Nếu mỗi bước tối đa m lần ngân sách, sai số trạng thái không vượt m nhân số nhãn còn chờ. Với λ = 4m và L bằng phần nguyên trên của 4h, ít nhất một kỳ, chọn')
eq(r'A_t=\max\{2\lambda h,\sqrt{t+S_t}\},\qquad B_t=m(1+M_t)+L+A_t/\lambda.',13.2)
para('Trừ λB khỏi hàm thế GD7 để việc tăng tham số không tạo phần tăng giả. Ở lượt thường, độ tăng còn lại được chặn theo (1+b)/A. Cộng đến T cho bậc căn của T+S. Trong đợt co, dùng chứng chỉ dừng sớm như GD7. Cận dưới lấy lịch đều d = 1 + floor(s/T).')
call('<b>Giả thiết cần giữ.</b> Số chuyên gia K ≥ 2 và m ≥ 11 cố định cho kết quả hai chiều. Dữ liệu ngoại sinh, phản hồi đầy đủ sau trễ, chuyên gia có thể mô phỏng. Người học chịu giới hạn tổng hại ở mọi mốc. Trần h chỉ áp cho đối chứng.')
note('Cận trên dùng được khi m ≥ 1, với hệ số lớn. Không dùng nó để dự đoán mức sai số thực tế trên danh mục ngắn.')
end()
start(3,'Phản biện    /    Tính mới','Phần nào có thể bảo vệ trước reviewer?','Bản rà soát có mục tiêu. Các liên kết đến bài đã đối chiếu. Việc chưa tìm thấy phép quy giản trọn vẹn chưa đủ xác lập quyền ưu tiên.')
head('Hai lịch cùng tổng chờ, hai mức độ khó')
para('Chọn T = n², h = 0. Lịch A giữ lại n nhãn đầu đến sau T và cho phần còn lại trễ 1. Lịch B có độ trễ n+1 ở mọi lượt. Cả hai có đúng S = nT − n(n+1)/2.')
table([['Lịch','Kết quả cho trò chơi cố định lịch'],['A • trễ tập trung','Dùng bước 0 cho n lượt đầu rồi Hedge. Vì h = 0, mỗi chuyên gia chỉ được đi tối đa một đơn vị. Regret có bậc căn T.'],['B • trễ đều','Cận dưới theo khối dấu cho bậc T mũ 3/4. Định lý GD8 cho cận trên cùng bậc.']],[30,70],10.8,15,6)
para('Điều này bác bỏ cách diễn giải rằng tổng chờ quyết định chính xác độ khó của từng lịch. Ý tưởng bỏ qua lượt trễ lớn có tiền lệ ở '+cite('Skipping','Zimmert và Seldin')+' (tr. 4–6).')
head('Đối chiếu phép quy giản')
table([['Nguồn','Kết quả thẩm định'],[cite('Pacing','Braverman và cộng sự')+'<br/>Tr. 7, 12–16, 20–28','Bổ đề 5.2 và công thức (8) bao trùm phần dựng phí và nền tảng hàm thế. Định lý 4.6 giữ tổng ngân sách. Áp dụng trực tiếp Định lý 5.5 có thể phát sinh phần dư tuyến tính.'],[cite('Quanrud','Quanrud và Khashabi')+', '+cite('Reduction','Ryabchenko và cộng sự')+', '+cite('Universal','Qiu và cộng sự'),'Căn tổng trễ, đếm nhãn chưa thấy và điều chỉnh theo thời gian đều có tiền lệ. Giá trị riêng cần bảo vệ là cách kiểm soát sai số trạng thái sổ và ràng buộc cứng trong cùng phép chứng minh.'],[cite('ShamirSupp','Shamir và Szlak')+', '+cite('Capacity','Capacity-Constrained Online Learning'),'Khối dấu là kỹ thuật cũ. Dung lượng theo dõi nhãn và giới hạn số dư ngân sách là hai đại lượng khác nhau.']],[33,67],10.45,14.5,6)
call('<b>Phản ví dụ.</b> Lặp bước và nhãn (1,1), (2,0) với h = d = 1. Phí giả định bằng 0 rồi 2, lợi ích bằng 1 rồi −2. Tại mỗi lượt lẻ, hạng dư trong điều kiện lợi ích ≤ α nhân phí cộng phần dư ít nhất bằng 1, dù α lớn đến đâu.')
end()
start(4,'Kiểm định    /    SBA 7(a)','Lợi ích so với trộn đều rất nhỏ','Mẫu chính có 1.073.636 khoản giải ngân từ tháng 1/2005 đến tháng 12/2024. Có 2.188 lượt ghi nhận xóa nợ từ giải ngân đến hết tháng t+12. Mỗi tháng có trọng số như nhau.')
para('Nguồn '+ref('https://data.sba.gov/dataset/7a-504-foia','SBA 7(a), bản 30/09/2026')+'. Dự báo nền dùng 24 tháng có nhãn mới nhất và đề xuất dùng 6 tháng, tính theo bốn nhóm số tiền phê duyệt. Kết quả này kiểm tra bộ điều khiển chuyển giao trên dự báo mới, không tái tạo mô hình khoản vay GD1.')
head('Độ trễ 13–18 tháng, ngân sách 1 bp')
rows=[['Phương pháp','MAE','Hại TB','Hại đỉnh']]
m=get('metrics');q=m[(m.schedule=='variable')&(m.beta==1)]
for k,n in [('zero','Không điều chỉnh'),('cap','Chặn bước ở β'),('greedy','Dự phòng tham lam'),('equal','Trộn đều'),('early','GD8 dừng sớm'),('fifo','Chờ đủ nhãn cũ ở bộ điều khiển')]:
 a=q[q.method==k].iloc[0];rows.append([n]+[fmt(a[l],5) for l in ['mae','down','peak']])
table(rows,[43,19,19,19],10.55,14.4,5)
note('Đơn vị bp. Một bp bằng 0,01 điểm phần trăm. Hại là phần tăng của sai số tuyệt đối so với nền, không đo tổn thất tiền tệ. Nhỏ hơn tốt hơn cho cả ba cột.')
head('GD8 trừ trộn đều')
table([['Chỉ số','Chênh lệch','Khoảng 95%, khối 12 tháng'],['MAE','−0,000512','[−0,001870, +0,000827]'],['Hại trung bình','+0,002182','[+0,001160, +0,003302]']],[32,24,44],10.75,15,6)
para('Khoảng của MAE chứa 0. Hại trung bình tăng nhẹ. Khối 24 tháng cho cùng hướng kết luận. So với dự báo nền, MAE giảm 0,31924 bp nhưng trộn đều cũng đạt gần như toàn bộ mức giảm này.')
call('<b>Hạn chế.</b> Phép bootstrap vòng 10.000 lần dùng chênh lệch theo tháng đã phát lại. Không hiệu chỉnh đa kiểm định. Đây là ảnh chụp hồi cứu, không có dấu thời gian phát hành từng nhãn. Thiếu ngày xóa nợ được hiểu là không có sự kiện ghi nhận.')
end()
start(5,'Kiểm định    /    Khuyến nghị','Quyết định cho bản thảo','Tách kết luận về trường hợp xấu nhất khỏi kết quả ứng dụng. Một cận minimax đúng không bảo đảm phương pháp sẽ vượt mọi đối chứng trên một chuỗi tín dụng cụ thể.')
head('Độ nhạy và kiểm tra cơ chế')
table([['Kiểm tra','Kết quả'],['SBA • 16 cấu hình','4 lịch trễ và 4 mức ngân sách. GD8 giảm MAE so với trộn đều ở 4/16 và giảm đồng thời MAE với hại ở 0/16. So với chặn bước ở β, giảm đồng thời ở 6/16.'],['LendingClub • 4 cấu hình','262.992 khoản kỳ hạn 36 tháng, phát hành 2013–2014. Nhãn cuối kỳ thay cho kết quả tại ngày đáo hạn. Trễ mô phỏng 43–48 tháng dài hơn 24 tháng kiểm định. GD8 trùng trộn đều.'],['Kiểm tra phần co','Cả 20 cấu hình không kích hoạt co. Giá v luôn bằng 1. Không thể lấy kết quả này làm bằng chứng về hiệu quả dừng sớm trên dữ liệu tự nhiên.'],['Kiểm tra số','1.416 chuỗi, 17.328 mốc, 345 lần kích hoạt và 237 đợt hoàn tất. Không phát hiện vượt ngân sách hay tăng hàm thế đã hiệu chỉnh sau đợt trọn vẹn.'],['Trò chơi con','12 bài toán quy hoạch tuyến tính nhị phân. T = 10 cho giá trị 1,23047 khi d = 1 và 5 khi d = 10. Đây chỉ là một lớp con có h = 0.']],[30,70],10.65,14.7,6)
para('Đã kiểm tra thêm 120 cấu hình trên mã GD7 cùng 20 phép thay đổi nhãn để phát hiện rò rỉ thông tin. Kho lưu mã đi kèm dữ liệu tổng hợp, lệnh tái lập, mã băm và bảng kết quả theo từng lịch.')
head('Đánh giá khả năng công bố')
para('<b>Lý thuyết.</b> Có cơ sở để viết bản thảo và xin phản biện về phép quy giản. Điểm đáng bảo vệ là sự kết hợp của ngân sách từng tiền tố, phí dương, chuyên gia có trạng thái và nhãn sai thứ tự. Tốc độ cộng theo H và căn tổng trễ đều có tiền lệ riêng.')
para('<b>Ứng dụng.</b> Chưa đủ bằng chứng vượt trộn đều. Chỉ tiếp tục tuyên bố hiệu quả của co bước khi có nhật ký thời gian trả nhãn thật và số lần thiếu tiền tự nhiên đủ lớn để đánh giá.')
call('<b>Quyết định</b>  •  Hoãn nộp Q1. Ưu tiên thẩm định độc lập chứng minh và khả năng suy ra từ các công trình trước. Không chọn lại tham số trên SBA rồi gọi đó là kiểm định độc lập.')
end()
c.save()
