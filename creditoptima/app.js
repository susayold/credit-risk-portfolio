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
 return `<section class="lead"><div><small>MATRIX V2　 /　${t('MÔ PHỎNG','SIMULATION')}</small>
 <h1>${t('Có nên tăng hạn mức theo mô hình tối ưu?','Should an optimizer set credit limit increases?')}</h1>
 <p>${t('Tôi đề xuất giữ nguyên hạn mức. Trên 42.102 tài khoản đủ điều kiện, phương án tối ưu làm giảm giá trị ở cả hai kịch bản. Ngay cả cận trên của hai khoảng tin cậy cũng dưới 0.','I recommend keeping limits unchanged. Across 42,102 eligible accounts the optimizer reduced value in both scenarios. Even the upper bounds of both confidence intervals fall below zero.')}</p>
 <a href="#studies">${t('Xem cách tính và kết quả','Explore the evidence')} →</a></div><div class="panel" id="result">${result()}</div></section>
 <section class="methods"><div><small>01　 /　${t('THIẾT KẾ THỬ NGHIỆM','EXPERIMENT DESIGN')}</small><h2>${t('So sánh trên cùng danh mục','Compare on the same portfolio')}</h2>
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
