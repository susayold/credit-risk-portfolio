(()=>{
const [key,en,vi,scope,vscope,accent,items]=["Underwriting", "MWG · Corporate credit underwriting", "MWG · Thẩm định tín dụng doanh nghiệp", "Audited group figures · Hypothetical VND 500bn facility", "Số liệu hợp nhất đã kiểm toán · Khoản vay giả định 500 tỷ đồng", "#09665c", [["Cash flow", "Dòng tiền", "Operating cash flow fell from VND 8,517bn to 6,096bn in 2025 as net profit nearly doubled. Request standalone cash flows to establish how much group cash is available to the borrowing entity.", "Năm 2025, lợi nhuận sau thuế gần gấp đôi nhưng dòng tiền kinh doanh giảm từ 8.517 xuống 6.096 tỷ đồng. Cần báo cáo dòng tiền riêng để xác định phần tiền của tập đoàn mà pháp nhân vay có thể sử dụng.", "01-Cash-generation.png"], ["Working capital", "Vốn lưu động", "The cash cycle shortened from 46.80 to 40.34 days. Suppliers provided 3.35 extra days of credit, accounting for roughly half the improvement. Stress a return to earlier terms before relying on that cash release.", "Chu kỳ tiền mặt rút từ 46,80 xuống 40,34 ngày. Kỳ thanh toán cho nhà cung cấp tăng 3,35 ngày, đóng góp khoảng một nửa mức cải thiện. Cần thử lại khả năng trả nợ khi điều khoản thanh toán quay về mức cũ.", "02-Working-capital.png"], ["Leverage", "Đòn bẩy", "Debt rose to VND 29,931bn, yet debt to EBITDA eased from 3.90× to 3.34× as earnings recovered. Interest cover reached 4.81×. Verify short-term rollover commitments before increasing the line.", "Nợ vay tăng lên 29.931 tỷ đồng, nhưng EBITDA phục hồi giúp tỷ lệ nợ trên EBITDA giảm từ 3,90 xuống 3,34 lần. Khả năng trả lãi đạt 4,81 lần. Cần kiểm tra cam kết tái cấp vốn ngắn hạn trước khi nâng hạn mức.", "03-Debt-and-coverage.png"], ["Rating", "Xếp hạng", "Without evidence of a valid lien, assumed LGD rises from 10% to 100% at the same 1.20% PD. Modeled loss rises tenfold to VND 6bn. Require evidence of enforceability before recognizing collateral.", "Khi thiếu bằng chứng về quyền bảo đảm, LGD giả định tăng từ 10% lên 100% dù PD vẫn là 1,20%. Tổn thất kỳ vọng tăng gấp mười lên 6 tỷ đồng. Chỉ ghi nhận tài sản sau khi xác minh quyền xử lý.", "04-Internal-grade.png"], ["Collateral", "Tài sản bảo đảm", "Net collateral of VND 490.80bn supports a rounded base limit of VND 490bn against a VND 500bn request. The rollover shock cuts the limit to zero even with the same collateral. Repayment capacity can override collateral coverage.", "Giá trị bảo đảm ròng 490,80 tỷ đồng hỗ trợ hạn mức làm tròn 490 tỷ trên đề nghị 500 tỷ. Cú sốc tái cấp vốn kéo hạn mức về 0 dù tài sản giữ nguyên giá trị. Khả năng trả nợ có thể trở thành ràng buộc quyết định.", "05-Borrowing-base.png"], ["Stress", "Sức chịu đựng", "DSCR on the full request drops from 1.45× to 1.16× under retail pressure and 0.69× under refinancing stress. Both breach the 1.20× review threshold. Obtain a committed funding plan and retest the proposed amount.", "DSCR của toàn bộ khoản vay giảm từ 1,45 xuống 1,16 lần khi bán lẻ suy yếu và 0,69 lần khi tái cấp vốn gặp khó khăn. Cả hai đều dưới ngưỡng 1,20 lần. Cần xác nhận nguồn vốn cam kết và tính lại quy mô khoản vay.", "06-Stress-review.png"], ["Terms", "Điều kiện", "The proposed 9.50% rate clears the 8.82% base floor by 68 basis points. That spread cannot resolve a zero limit under refinancing stress. Defer the decision pending standalone financials, lien verification and committed refinancing.", "Lãi suất đề xuất 9,50% cao hơn giá sàn cơ sở 8,82% đúng 68 điểm cơ bản. Biên này không giải quyết được hạn mức bằng 0 khi tái cấp vốn gặp khó khăn. Hoãn phê duyệt đến khi có báo cáo riêng, xác minh quyền bảo đảm và cam kết tái cấp vốn.", "07-Terms-and-pricing.png"]]];
const base=new URL('.',document.currentScript.src);
const host=document.createElement('div');host.id='bi-study';host.style.cssText='display:block;width:100%;min-width:0;scroll-margin-top:95px;clear:both';
const r=host.attachShadow({mode:'open'});
r.innerHTML=`<style>
*{box-sizing:border-box}section{--a:${accent};font:16px/1.55 "Segoe UI",Arial,sans-serif;text-align:left;color:#162f3c;background:white;border:1px solid #dae3e7;border-radius:18px;margin:48px auto;max-width:1136px;width:96%;overflow:hidden;box-shadow:0 12px 34px #14314409}
header,article{padding:clamp(16px,3vw,32px)}header{padding-bottom:16px}small,b{color:var(--a);font-weight:700;letter-spacing:.11em;font-size:12px}h2{margin:10px 0 6px;font:700 clamp(23px,3vw,34px)/1.17 Georgia,serif}p{margin:0}header p{color:#516574;font-size:14px}button{font:600 14px/1.35 "Segoe UI",Arial;cursor:pointer;background:transparent;border:0;color:var(--a);border-radius:7px;padding:10px 13px}button:hover{background:#edf3f7}button:focus-visible{outline:3px solid #d98b29}button[aria-pressed=true]{background:var(--a);color:white}nav{display:flex;flex-wrap:wrap;gap:5px;padding:0 2% 16px}#lang{float:right;border:1px solid #d7e1e6;padding:5px 10px}img{display:block;width:100%;height:auto;aspect-ratio:16/9}.expand{display:block;width:100%;padding:0;cursor:zoom-in}article{border-top:3px solid var(--a);background:#f7fafa}article p{margin-top:9px;max-width:90ch;font-size:clamp(16px,1.6vw,19px)}dialog{border:0;padding:0;max-width:98vw;width:min(98vw,164vh);max-height:98vh;overflow:auto}dialog::backdrop{background:#081822ed}dialog button{display:block;margin-left:auto}@media(max-width:650px){section{margin:24px auto;width:100%}nav button{font-size:13px;padding:8px}dialog img{width:1050px}dialog button{position:sticky;left:0;margin:0}}
</style><section><header><button id="lang"></button><small>POWER BI &nbsp; / &nbsp; <span></span></small><h2></h2><p></p></header><nav></nav><button class="expand"><img width="1776" height="999" loading="lazy"></button><article aria-live="polite"><b></b><p></p></article><dialog><button></button><img></dialog></section>`;
const q=s=>r.querySelector(s);
let i=0,v=0,manual=false;
function show(){
 const item=items[i],label=item[v],url=new URL(item[4],base).href;
 q('span').textContent=(i+1)+' / '+items.length;
 q('#lang').textContent=v?'English':'Tiếng Việt';
 q('section').lang=v?'vi':'en';q('h2').textContent=v?vi:en;
 q('header p').textContent=(v?vscope:scope)+(v?' · Ảnh báo cáo gốc. Chọn ảnh để phóng to.':' · Report screenshots. Select an image to enlarge.');
 q('nav').setAttribute('aria-label',v?'Trang báo cáo':'Report pages');
 items.forEach((x,j)=>{let btn=q('nav').children[j];if(!btn){btn=document.createElement('button');q('nav').append(btn);btn.onclick=()=>{i=j;show()}}
 btn.textContent=x[v];btn.setAttribute('aria-pressed',String(i===j))});
 q('.expand img').alt='Power BI · '+label;q('.expand img').src=url;
 q('article b').textContent=(v?'NHẬN XÉT':'KEY INSIGHT')+'   /   '+label.toUpperCase();q('article p').textContent=item[2+v];
 q('dialog button').textContent=v?'Đóng ×':'Close ×';
}
q('.expand').onclick=()=>{q('dialog img').src=q('.expand img').src;q('dialog img').alt=q('.expand img').alt;q('dialog').showModal();q('dialog').scrollLeft=0};
q('dialog').onclick=()=>q('dialog').close();
q('#lang').onclick=()=>{manual=true;v=1-v;show()};
function mount(){
 if(!host.isConnected){
 let mark=document.querySelector('#artifacts')||document.querySelector('main .project-next');
 if(mark)mark.before(host);
 else if(document.querySelector('main'))document.querySelector('main').append(host);
 else if(document.querySelector('footer'))document.querySelector('footer').before(host);
 else document.body.append(host);
 }
 if(!manual){v=Number(document.documentElement.lang.startsWith('vi'));show()}
 if(location.hash==='#bi-study')host.scrollIntoView()
}
document.addEventListener('DOMContentLoaded',mount,{once:true});
new MutationObserver(()=>{if(!host.isConnected||!manual&&v!==Number(document.documentElement.lang.startsWith('vi')))mount()}).observe(document.documentElement,{attributes:true,attributeFilter:['lang'],childList:true,subtree:true});
if(document.readyState==='complete')mount();
})();
