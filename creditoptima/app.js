const $=s=>document.querySelector(s),base='https://github.com/susayold/creditoptima-risk-strategy/blob/1baa7f1/'
let en=new URLSearchParams(location.search).get('lang')==='en',stress=false
const t=(a,b)=>en?b:a,fmt=(n,d=0)=>n.toLocaleString(en?'en-US':'vi-VN',{minimumFractionDigits:d,maximumFractionDigits:d})
function result(){
 const [,,v,l,h]=creditStudy[0].rows[+stress]
 return `<div class="switch"><button id="base" aria-pressed="${!stress}">${t('Cơ sở','Base')}</button><button id="stress" aria-pressed="${stress}">${t('Bất lợi','Stress')}</button></div><hr>
 ${t('Tối ưu so với giữ nguyên hạn mức','Optimizer versus unchanged limits')}<strong>${fmt(v)} ₫</strong>${t('mỗi tài khoản đủ điều kiện · 6 kỳ','per eligible account · 6 periods')}
 <div class="band"><i style="left:${100+l/1100}%;width:${(h-l)/1100}%"></i><b style="left:calc(${100+v/1100}% - 7px)"></b></div><div class="labels"><span>−110k</span><span>0</span></div>
 <p>${t('Khoảng tin cậy 95%','95% confidence interval')}　${fmt(l)} … ${fmt(h)} ₫</p>`
}
function home(){
 return businessCover(en)+`<section class="methods"><div><small>01　 /　${t('THIẾT KẾ THỬ NGHIỆM','EXPERIMENT DESIGN')}</small><h2>${t('So sánh trên cùng danh mục','Compare on the same portfolio')}</h2>
 <p>${t('Tôi dùng 300 lô độc lập, mỗi lô 200 tài khoản. Từ nhật ký phân bổ ngẫu nhiên, tôi kết hợp xác suất phân bổ với dự báo kết quả để ước lượng giá trị từng chính sách. Khoảng tin cậy dùng 2.000 lần lấy mẫu lại theo lô.','I evaluated 300 independent batches of 200 accounts. A doubly robust estimate combines logged allocation probabilities and outcome predictions. Intervals use 2,000 batch bootstrap draws.')}</p><a href="${base}prospective.md">${t('Thiết kế đăng ký trước','Prospective protocol')} ↗</a></div>
 <div><small>02　 /　${t('CHI PHÍ VÀ TỔN THẤT','COSTS AND LOSSES')}</small><h2>${t('Vì sao thu lãi cao hơn vẫn lỗ?','Why does extra interest fall short?')}</h2><p>${t('So với quy tắc đối chứng trong kịch bản cơ sở, mô hình thu thêm 5.801 đồng lãi nhưng chịu thêm 22.984 đồng chi phí và tổn thất trên mỗi tài khoản. Đây là đối chứng khác với giữ nguyên hạn mức ở trên.','Against the champion rule in the base case, the optimizer earned 5,801 VND more interest but incurred 22,984 VND more costs and losses per account. This comparison uses a different benchmark from KEEP above.')}</p><a href="${base}matrix_review.md">Matrix v2 ↗</a></div></section>`+chapterLinks()
}
function sources(){
 return `<div class="cp-text"><h1>${t('Dữ liệu và phạm vi áp dụng','Sources and scope')}</h1>`+[
 ['committee_memo.md','01　/　V1',t('300 lô mô phỏng. Đọc riêng với Matrix v2.','300 simulated batches. Separate from Matrix v2.')],
 ['matrix_review.md','02　/　Matrix v2',t('Quy tắc đối chứng được xây trên tập huấn luyện mới.','A new training-based champion and fresh population.')],
 ['scorecard.md','03　/　UCI · I-C Yeh · CC BY 4.0',t('Thẻ điểm WOE trên 6.017 chủ thẻ. Mẫu kiểm tra lịch sử thanh toán có 6.086 tài khoản.','WOE validation uses 6,017 cardholders. The history benchmark uses 6,086 accounts.')],
 ['lc_review.md','04　/　LendingClub',t('Kiểm tra chọn mẫu bằng cách che kết quả và so sánh theo lãi suất.','Outcome masking, rate bands and assumptions on demand.')],
 ['offer_study.md','05　/　BPI 2017 · B. van Dongen',t('Tách phản hồi khỏi chấp nhận tại Hà Lan. Trong nghiên cứu riêng tại Nam Phi, 123 trên 172 người được xét lại đã trả hết vào thời điểm quan sát.','Dutch returns and acceptance are distinct. In a separate South African second-look study, 123 of 172 had fully repaid by the observation date.')]
 ].map(([f,h,d])=>`<article><h2>${h}</h2><p>${d}</p><a href="${base+f}">${t('Phương pháp và nguồn','Methods and sources')} ↗</a></article>`).join('')+'</div>'
}
function render(){
 const views={home,studies:optimaStudies,report:reportShell,sources}
 const k=Object.hasOwn(views,location.hash.slice(1))?location.hash.slice(1):'home'
 document.documentElement.lang=en?'en':'vi'
 $('#lang').textContent=en?'VI':'EN'
 $('nav').innerHTML=Object.keys(views).map((id,i)=>`<a href="#${id}" aria-current="${k===id}">${[t('Tổng quan','Overview'),t('Phân tích','Studies'),'Power BI',t('Nguồn','Sources')][i]}</a>`).join('')
 $('main').innerHTML=views[k]()
 if(k==='report')mountCreditStudy()
 window.scrollTo(0,0)
}
$('#lang').onclick=()=>{en=!en;history.replaceState(null,'','?lang='+(en?'en':'vi')+location.hash);render()}
$('main').onclick=e=>{if(['stress','base'].includes(e.target.id)){stress=e.target.id==='stress';$('#result').innerHTML=result()}}
window.onhashchange=render
render()

function businessCover(eng){
 const tr=(a,b)=>eng?b:a,content=[
  "CreditOptima   /   Chiến lược hạn mức|CreditOptima   /   Limit strategy",
  "Tăng hạn mức có tạo thêm giá trị?|Do higher limits create value?",
  "Tôi đề xuất giữ nguyên hạn mức trong thử nghiệm Matrix V2. Trên 42.102 tài khoản mô phỏng đủ điều kiện, phần lãi tăng không bù đủ chi phí và tổn thất. Cả hai kịch bản đều cho giá trị thấp hơn giữ nguyên.|I recommend keeping limits unchanged in Matrix V2. Across 42,102 eligible simulated accounts, extra interest failed to cover higher costs and losses. The optimizer underperformed in both scenarios.",
  "Xem các phương án|Compare strategies",
  "studies",
  "Tối ưu hạn mức · Giá trị sau rủi ro · Định giá|Limit optimization · Risk-adjusted value · Pricing",
  "Thiết kế nghiên cứu|Study design",
  [
    "Quyết định|Decision",
    "So với giữ nguyên hạn mức|Against unchanged limits",
    "Mức giảm bình quân là 33.121 đồng ở kịch bản cơ sở và 68.465 đồng khi chịu áp lực. Cả hai khoảng tin cậy 95% đều dưới 0.|Average value fell by VND 33,121 in the base case and VND 68,465 under stress. Both 95% intervals lie below zero.",
    "Xem hai kịch bản|Compare scenarios",
    "studies"
  ],
  [
    "Điểm tín dụng|Scorecard",
    "Biên lợi ích còn bao nhiêu?|How much margin survives?",
    "Với ngưỡng 16%, khi LGD tăng từ 55% lên 75%, giá trị còn lại giảm từ 83,30 xuống 1,70 đơn vị mô phỏng. Chỉ bốn ca xấu bổ sung có thể xóa hết phần này.|At a 16% cutoff, increasing LGD from 55% to 75% cuts value from 83.30 to 1.70 simulated units. Four extra defaults could erase that margin.",
    "Thử độ nhạy|Inspect sensitivity",
    "report",
    5
  ],
  [
    "Định giá|Pricing",
    "Lãi cao hơn, thu về ít hơn|Higher rates, lower surplus",
    "Trong mẫu LendingClub 2014, nhóm lãi cao nhất có thặng dư tiền mặt 8,87%, thấp hơn nhóm giữa đạt 9,40%. Cơ cấu khách hàng khác nhau giữa các nhóm.|In the 2014 LendingClub sample, the highest rate band returned an 8.87% cash surplus versus 9.40% in the middle band. Borrower mix differs across bands.",
    "So sánh các nhóm|Compare bands",
    "report",
    7
  ]
]
 const get=x=>x.split('|')[eng?1:0]
 return `<section class="biz opt"><div class="cover"><div class="copy"><div class="ey">${get(content[0])}</div>
 <h1 class="title">${get(content[1])}</h1><p>${get(content[2])}</p>
 <a class="go" href="#${content[4]}">${get(content[3])} <span>→</span></a></div>
 <div class="art"><div class="k">MATRIX V2　 /　 ${tr('Mô phỏng','Simulation')}</div><div id="result">${result()}</div></div></div>
 <div class="by"><span>${get(content[5])}</span><a href="#report">${tr('Báo cáo Power BI','Power BI report')}　↗</a></div>
 <div class="story">${content.slice(7).map(([tag,title,p,label,link,id],i)=>`<div><span class="k">0${i+1}　/　${get(tag)}</span><h3>${get(title)}</h3><p>${get(p)}</p><a href="#${link}" ${id!=null?'data-study="'+id+'"':''}>${get(label)} →</a></div>`).join('')}</div>
 <div class="next">${get(content[6])}</div></section>`
}
