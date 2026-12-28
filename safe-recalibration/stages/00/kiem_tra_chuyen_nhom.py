"""Tính lại bảng trong báo cáo từ measures.json ở credit-risk-parameter-modeling.
Python 3.9+, chỉ dùng thư viện chuẩn. Chạy từ thư mục gốc của repository:
    python kiem_tra_chuyen_nhom.py measures.json
Không đọc hồ sơ cá nhân. Không suy ra xác suất đường đi từ tích các tỷ lệ gộp.
"""
from pathlib import Path
import argparse, json, hashlib
from statistics import mean
from collections import Counter

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("data", type=Path, nargs="?", default=Path("measures.json"))
args = parser.parse_args()
raw = args.data.read_bytes()
expected = "ae1fb4a5544d70d7914f4438e1ab2d4008fefc6f"
def git_blob(content):
    return hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest()
if expected not in {git_blob(raw),git_blob(raw.rstrip(b"\r\n")),git_blob(raw.rstrip(b"\r\n")+b"\n")}:
    print("Cảnh báo: tệp khác phiên bản trong báo cáo, hãy kiểm tra nguồn.")
m = json.loads(raw)
cohorts = ["2020Q2","2020Q4","2021Q2"]
tab = {}
for q in cohorts:
    for age,s,d,count,_ in m["flows"][q]:
        if not (0 <= d <= 7 and count >= 0):
            raise ValueError("Mã đích hoặc tần số không hợp lệ")
        tab.setdefault((q,age,s),Counter())[d] += count

def pair(q,age,s,known=True):
    row = tab[q,age,s]
    total = sum(v for d,v in row.items() if not known or d <= 5)
    if not total:
        raise ValueError("Không đủ quan sát")
    return row[s+1],total

def rate(pair):
    return 100*pair[0]/pair[1]

def result(q,s,start=1,known=True):
    pairs=[pair(q,a,s,known) for a in range(start,12)]
    counts=tuple(map(sum,zip(*pairs)))
    return (*counts,rate(counts),mean(map(rate,pairs)))

print("N = số lượt khoản vay-tháng. Đích 4,5 là thoát. 6,7 là chưa rõ hoặc thiếu tháng kế.")
for s in range(3):
    print("\nD%d → D%d%s"%(s,s+1,"+" if s==2 else ""))
    print("Quý       Số lượt đi tiếp / N       gộp (%)   đều tuổi 1–11 (%)  đều tuổi 3–11 (%)   giữ thiếu ở mẫu số (%)")
    for q in cohorts:
        num,den,pooled,avg=result(q,s)
        print(f"{q}  {num:>10,} / {den:>11,}   {pooled:10.5f} {avg:15.5f} {result(q,s,3)[3]:17.5f} {result(q,s,1,False)[2]:19.5f}")
    a,b=cohorts[1:]
    diffs=[rate(pair(b,t,s))-rate(pair(a,t,s)) for t in range(1,12)]
    print("2021Q2 so với 2020Q4, số tuổi có tỷ lệ cao hơn / thấp hơn:",
          sum(d>0 for d in diffs),"/",sum(d<0 for d in diffs))
    print("Chênh lệch từng tuổi (điểm phần trăm):", " ".join(f"{d:+.4f}" for d in diffs))
for version in ["original","updated"]:
    v=m[version]
    print(version, "số ca, dự báo, O/E, AUC, Brier:", v["events"], v["expected"],v["oe"],v["auc"],v["brier"])
print("Chỉ mô tả. Quan sát lặp theo khoản vay. Không phải kiểm định hiệu quả cập nhật.")
