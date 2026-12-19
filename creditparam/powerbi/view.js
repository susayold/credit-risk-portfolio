const caseTitle=(i)=>en?creditStudy[i].title:['Hiệu chỉnh có ổn định?','Rủi ro qua chu kỳ','Xếp hạng và hiệu chỉnh','Sai lệch theo nhóm điểm','Chuyển nhóm quá hạn','Tổn thất khi suy thoái','Độ bao phủ tổn thất','Tổn thất theo quy mô vay','Thu hồi giữa hai thời điểm','Kỳ hạn và chiết khấu'][i]
function chapterLinks(){
 return `<div class="cp-links"><a href="#losses"><small>01　/　${tr("NGHIÊN CỨU MỞ RỘNG","EXTENDED STUDIES")}</small><h2>${tr("Từ vỡ nợ đến tổn thất","From default to loss")}</h2>${tr("So sánh kết quả LendingClub và Bondora","Explore LendingClub and Bondora")} ↗</a>
 <a href="#report"><small>02　/　POWER BI</small><h2>${tr("Báo cáo bổ sung","Supplementary report")}</h2>${tr("10 trang tương tác và 73 công thức DAX","10 interactive pages and 73 DAX measures")} ↗</a></div>`
}
function lossStudies(){
 return `<div class="cp-text"><small>CREDITPARAM　 /　 LGD & EAD</small><h1>${tr("Từ vỡ nợ đến tổn thất","From default to loss")}</h1>
 <p>${tr("Tôi kiểm tra từng thành phần của tổn thất tín dụng trên ba nguồn độc lập. Khoản thế chấp, khoản vay tiêu dùng Mỹ và khoản vay ngang hàng châu Âu có định nghĩa sự kiện và thời gian theo dõi khác nhau. Tôi giữ riêng kết quả theo từng nguồn và loại tiền.","I examined the components of credit loss across three independent sources. Mortgages, US consumer loans and European peer-to-peer loans have different event definitions and observation windows. I keep their results and currencies separate.")}</p>
 ${[4,5,6,7,8,9].map((i,j)=>{
 const p=creditStudy[i]
 const details=[
 ['Tôi theo dõi các khoản chậm thanh toán và quay về trạng thái đúng hạn qua 11 tháng tuổi chung. Tỷ lệ từ đúng hạn sang quá hạn tăng từ 0,259% ở 2020Q4 lên 0,358% ở 2021Q2.','I compared transitions at loan ages one to eleven. Cure means returning to current in the next monthly report. Payoffs and other exits remain in the denominator.'],
 ['Kịch bản suy thoái giả định thất nghiệp tăng 3 điểm phần trăm và giá nhà giảm 15%. Tổn thất 2021Q2 tăng từ 581 lên 1.345 triệu USD.','I applied a three-point rise in unemployment and a 15% fall in home prices to the month-six balance. These are hypothetical coefficients.'],
 ['Chỉ 36 trên 12.041 khoản đủ điều kiện có hồ sơ tổn thất khớp. Một điểm phần trăm thay đổi trên phần chưa khớp làm thay đổi 37,59 triệu USD.','The unmatched balance determines the sensitivity. A complete cash-flow ledger is needed to estimate lifetime severity.'],
 ['Trong 306.462 khoản vay kỳ hạn 36 tháng, 40.596 khoản bị xóa nợ. Thu hồi ròng 31,19 triệu USD trên 280,81 triệu USD gốc chưa trả tương ứng mức tổn thất 88,89%.','Across 306,462 loans with 36-month terms, 40,596 were charged off. Net recoveries of USD 31.19m against USD 280.81m of unpaid principal imply 88.89% nominal severity.'],
 ['Thu hồi gốc tăng từ 27,97 lên 54,48 triệu EUR. Khoản tăng chưa xác định được ngày thu tiền nên cần tách riêng khỏi dòng tiền đã chiết khấu.','Across 71,179 comparable defaults, principal recovered increased from EUR 27.97m to EUR 54.48m. Changes in costs were observable for 49,923 accounts.'],
 ['Tỷ lệ vỡ nợ đến đáo hạn là 43,59% ở nhóm đã quá hạn so với 11,83% ở nhóm đúng hạn. Tình trạng ban đầu và cơ cấu hai nhóm khác nhau.','At 8%, the 12-month loss proxy for current loans is EUR 2.06m. Actual event exposure and incomplete closure dates limit its use for forward estimates.']
 ][j]
 return `<article><small>${p.scope}</small><h2>${caseTitle(i)}</h2><p>${en?p.headline:p.vi} ${tr(...details)}</p><a href="#report" data-study="${i}">${tr("Thử trên báo cáo","Explore report")} ↗</a>　<a href="${p.source}">${tr("Dữ liệu tổng hợp","Source aggregates")} ↗</a></article>`
 }).join('')}</div>`
}
let cpIndex=0,cpFilter,cpDesign=false
document.addEventListener('click',event=>{
 const target=event.target.closest('[data-study]')
 if(target){cpIndex=+target.dataset.study;cpFilter=undefined;cpDesign=false}
})
function reportShell(){
 return `<div class="cp-text"><small>CREDITPARAM　/　POWER BI</small><h1>${tr("Kiểm định mô hình và tổn thất","Model validation and credit losses")}</h1>
 <p>${tr("Tôi lập trình bản tương tác để minh họa báo cáo Power BI bằng dữ liệu tổng hợp. Tab Ảnh mẫu hiển thị thiết kế dự kiến. Để xem báo cáo trong Power BI Desktop, bạn có thể","I built this interactive web preview from the study aggregates. Design previews show the planned layouts. To inspect the report in Power BI Desktop, you can")} <a href="mailto:nguyen28052005@gmail.com?subject=CreditParam%20PBIX">${tr("xin file PBIX qua email","request the PBIX by email")} ↗</a>.</p></div>
 <div id="cp-board"></div><div id="cp-comment"></div><div class="cp-dax"><h2>73 DAX measures</h2>
 <input type="search" aria-label="DAX" placeholder="${tr("Tìm công thức","Search measures")}">
 ${creditStudy.flatMap(p=>Object.entries(p.dax).map(([name,dax])=>`<details><summary>${name}</summary><pre>${name} = ${dax}</pre></details>`)).join('')}</div>`
}
function mountCreditStudy(){
 const el=$('#cp-board')
 const num=(n,f)=>f.endsWith('%')?pct(n):fmt(n,f.split('.')[1]?.length||0)
 function draw(){
  const p=creditStudy[cpIndex],k=p.dims.length,ms=p.metrics
  const choice=cpFilter??p.default
  const rows=p.rows.filter(r=>choice==='All'||r[k-1]===choice)
  const sum=j=>rows.reduce((s,r)=>s+r[k+j],0)
  const card=j=>{
   let value=sum(j),label=ms[j]
   if((p.id==='02'&&j===3)||(p.id==='04'&&j===4))value=sum(1)/sum(2)
   if(p.id==='06'){value=rows[1][k+j];label='Central · '+label}
   if(p.id==='07'&&j===1){value=rows.at(-1)[k+j];label='Latest · '+label}
   if(p.id==='08'&&j===7)value=sum(6)/sum(5)
   if(p.id==='09'&&j===7)value=sum(6)/sum(0)
   return `<div><small>${label}</small><strong>${num(value,p.formats[j])}</strong></div>`
  }
  function chart([title,...js]){
   const max=Math.max(...rows.flatMap(r=>js.map(j=>r[k+j])))||1
   return `<div class="cp-chart"><b>${title}</b><div class="cp-key">${js.map((j,i)=>`<span class="tone${i}">● ${ms[j]}</span>`).join('')}</div>
    ${rows.map(r=>`<div class="cp-bar"><span>${r[0]}</span><div>${js.map((j,i)=>`<div title="${ms[j]} · ${num(r[k+j],p.formats[j])}"><i class="tone${i}" style="width:${Math.max(0,100*r[k+j]/max)}%"></i></div>`).join('')}</div><span>${js.map(j=>num(r[k+j],p.formats[j])).join(' / ')}</span></div>`).join('')}</div>`
  }
  el.innerHTML=`<div class="cp-tabs">${creditStudy.map((a,i)=>`<button data-index="${i}" aria-pressed="${i===cpIndex}">${a.id} · ${caseTitle(i)}</button>`).join('')}</div>
   <div class="cp-actions"><button data-change="-1" aria-label="Previous">←</button>${p.id} / 10<button data-change="1" aria-label="Next">→</button>
   <button id="cp-mode">${cpDesign?tr('Tương tác','Interactive'):tr('Ảnh mẫu','Design preview')}</button>
   <button id="cp-expand">${document.fullscreenElement?tr('Thoát','Exit'):tr('Toàn màn hình','Full screen')}</button></div>
   ${cpDesign?`<img alt="${p.title}" src="powerbi/${p.id}.png">`:`<div class="cp-sheet">
   <div class="cp-top"><div><small>${p.id}　/　${p.scope}</small><h2>${caseTitle(cpIndex)}</h2></div>
   <label>${p.filter} <select>${[...(k===1?['All']:[]),...p.options].map(x=>`<option ${x===choice?'selected':''}>${x}</option>`).join('')}</select></label></div>
   <div class="cp-numbers">${p.cards.map(card).join('')}</div><div class="cp-charts">${p.charts.map(chart).join('')}</div>
   <div class="cp-table"><table><thead><tr>${p.dims.concat(ms).map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.slice(0,k).concat(ms.map((_,j)=>num(r[k+j],p.formats[j]))).map(v=>`<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`}`
  const active=el.querySelector('[aria-pressed=true]')
  active.parentElement.scrollLeft=active.offsetLeft-30
  $('#cp-comment').innerHTML=`<small>${tr('NHẬN ĐỊNH TRÊN MẪU GỐC','ORIGINAL STUDY FINDING')}　/　${p.id}</small><h2>${en?p.headline:p.vi}</h2><p>${en?['Assess calibration by score band before expanding use.','Track competing payoffs and other exits separately.','FM12 uses its own label for origination scores below 730.','Check band-level differences before changing the intercept again.','Monthly counts repeat accounts. Compare the same loan ages.','Treat the scenario as a retrospective sensitivity exercise.','Incomplete loss records cannot establish lifetime LGD.','Unpaid principal serves as an exposure proxy.','Separate gross changes from net cash collections.','Do not add alternative discount scenarios together.'][cpIndex]:p.action}</p><a href="${p.source}">${tr('Nguồn dữ liệu','Source aggregates')} ↗</a>`
 }
 function step(i){cpIndex=(i+10)%10;cpFilter=undefined;draw()}
 el.onchange=e=>{cpFilter=e.target.value;draw()}
 el.onclick=e=>{
  const b=e.target.closest('button')
  if(!b)return
  if(b.dataset.index)step(+b.dataset.index)
  if(b.dataset.change)step(cpIndex+Number(b.dataset.change))
  if(b.id==='cp-mode'){cpDesign=!cpDesign;draw()}
  if(b.id==='cp-expand'){if(document.fullscreenElement)document.exitFullscreen();else if(el.requestFullscreen)el.requestFullscreen();else el.classList.toggle('cp-wide')}
 }
 el.onfullscreenchange=draw
 el.onkeydown=e=>{if(e.target.tagName!=='SELECT'&&['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();step(cpIndex+(e.key==='ArrowRight'?1:-1));el.focus({preventScroll:true})}}
 el.tabIndex=0
 $('.cp-dax input').oninput=e=>document.querySelectorAll('.cp-dax details').forEach(d=>d.hidden=!d.textContent.toLowerCase().includes(e.target.value.trim().toLowerCase()))
 draw()
}
