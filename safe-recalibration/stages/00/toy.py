"""Phản ví dụ giả định, không dùng hồ sơ tín dụng thật. Chạy python toy.py."""
from fractions import Fraction as F
n,early,exit_,d0,d1,d2 = 10000,100,500,9000,300,100
assert early+exit_+d0+d1+d2 == n
baseline,update = F(22,1000),F(25,1000)
turn=(baseline+update)/2
qcrit=(turn*n-early-d0*F(1,100))/(d1+d2)
assert qcrit==F(1125,10000)
print('Ngưỡng quyết định cho D1/D2 (%)',float(100*qcrit))
for name,r1,r2 in [('A',10,30),('B',2,4)]:
    count=early+F(d0+ d1*r1+d2*r2,100)
    rate=count/n
    def brier(p):
        return rate*(1-p)**2+(1-rate)*p**2
    delta=brier(baseline)-brier(update)
    assert delta==(update-baseline)*(2*rate-baseline-update)
    assert count==dict(A=250,B=200)[name]
    print(name, 'ca D3+',count,'tỷ lệ (%)',float(rate*100),'sai số tuyệt đối trước/sau (bp)',float(abs(baseline-rate)*10000),float(abs(update-rate)*10000),'Brier trước trừ sau',float(delta))
