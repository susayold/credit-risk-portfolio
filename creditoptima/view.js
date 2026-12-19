const caseTitle=i=>en?creditStudy[i].title:creditStudy[i].vn
function chapterLinks(){
 return '<div class="cp-links"><a href="#studies"><small>CREDIT STRATEGY</small><h2>'+t('Chiến lược hạn mức tín dụng','Credit limit strategy')+'</h2>'+t('9 phân tích từ hạn mức đến định giá','Nine studies from limits to pricing')+' ↗</a><a href="#report"><small>POWER BI</small><h2>'+t('Báo cáo bổ sung','Supplementary report')+'</h2>'+t('9 trang và 45 công thức DAX','9 pages and 45 DAX measures')+' ↗</a></div>'
}
function optimaStudies(){
 return '<div class="cp-text"><small>CREDITOPTIMA</small><h1>'+t('Bằng chứng cho quyết định hạn mức','Evidence for the limit decision')+'</h1><p>'+t('Ba phân tích đầu so sánh giá trị sau chi phí và tổn thất trên mỗi tài khoản đủ điều kiện. Các nghiên cứu sau đánh giá riêng khả năng dự báo và những giới hạn khi áp dụng cho hồ sơ mới.','The first three analyses compare net value per eligible account. The remaining studies assess prediction and the limits of applying these findings to new applicants.')+'</p>'+
 creditStudy.map((p,i)=>'<article><small>'+p.scope+'</small><h2>'+caseTitle(i)+'</h2><p>'+(en?p.headline:p.vi+' '+p.action)+'</p><a href="#report" data-study="'+i+'">'+t('Mở phân tích','Explore analysis')+' ↗</a>　<a href="'+p.source+'">'+t('Dữ liệu tổng hợp','Source aggregates')+' ↗</a></article>').join('')+
 '</div>'
}

let cpIndex=0,cpFilter,cpDesign=false
document.addEventListener('click',event=>{
 const target=event.target.closest('[data-study]')
 if(target){cpIndex=+target.dataset.study;cpFilter=undefined;cpDesign=false}
})
function reportShell(){
 return `<div class="cp-text"><small>CREDITOPTIMA　/　POWER BI</small><h1>${t("Chiến lược hạn mức tín dụng","Credit limit strategy")}</h1>
 <p>${t("Do chưa thể nhúng Power BI Service, tôi lập trình bản tương tác để minh họa báo cáo Power BI bằng dữ liệu tổng hợp. Tab Ảnh mẫu hiển thị thiết kế dự kiến. Để xem báo cáo trong Power BI Desktop, bạn có thể","Power BI Service is unavailable for embedding here. I built this interactive web preview from the study aggregates. Design previews show the planned layouts. To inspect the report in Power BI Desktop, you can")} <a href="mailto:nguyen28052005@gmail.com?subject=CreditOptima%20PBIX">${t("xin file PBIX qua email","request the PBIX by email")} ↗</a>.</p></div>
 <div id="cp-board"></div><div id="cp-comment"></div><div class="cp-dax"><h2>45 DAX measures</h2>
 <input type="search" aria-label="DAX" placeholder="${t("Tìm công thức","Search measures")}">
 ${creditStudy.flatMap(p=>Object.entries(p.dax).map(([name,dax])=>`<details><summary>${name}</summary><pre>${name} = ${dax}</pre></details>`)).join('')}</div>`
}
function mountCreditStudy(){
 const el=$('#cp-board')
 const formatStudy=(n,f)=>f.endsWith('%')?fmt(n*100,2)+'%':fmt(n,f.split('.')[1]?.length||0)
 function draw(){
  const p=creditStudy[cpIndex],k=p.dims.length,ms=p.metrics
  const choice=cpFilter??p.default
  const rows=p.rows.filter(r=>choice==='All'||r[k-1]===choice)
  const sum=j=>rows.reduce((s,r)=>s+r[k+j],0)
  const card=j=>{
   let value=sum(j),label=ms[j]
   if(p.anchor && choice==='All'){
    value=rows.find(r=>r[0]===p.anchor)[k+j]
    label=p.anchor+' · '+label
   }
   if(p.ratios[j]){const [a,b]=p.ratios[j];value=sum(a)/sum(b)}
   return `<div><small>${label}</small><strong>${formatStudy(value,p.formats[j])}</strong></div>`
  }
  function chart([title,...js]){
   const max=Math.max(...rows.flatMap(r=>js.map(j=>r[k+j])))||1
   return `<div class="cp-chart"><b>${title}</b><div class="cp-key">${js.map((j,i)=>`<span class="tone${i}">● ${ms[j]}</span>`).join('')}</div>
    ${rows.map(r=>`<div class="cp-bar"><span>${r[0]}</span><div>${js.map((j,i)=>`<div title="${ms[j]} · ${formatStudy(r[k+j],p.formats[j])}"><i class="tone${i}" style="width:${Math.max(0,100*r[k+j]/max)}%"></i></div>`).join('')}</div><span>${js.map(j=>formatStudy(r[k+j],p.formats[j])).join(' / ')}</span></div>`).join('')}</div>`
  }
  el.innerHTML=`<div class="cp-tabs">${creditStudy.map((a,i)=>`<button data-index="${i}" aria-pressed="${i===cpIndex}">${a.id} · ${caseTitle(i)}</button>`).join('')}</div>
   <div class="cp-actions"><button data-change="-1" aria-label="Previous">←</button>${p.id} / 09<button data-change="1" aria-label="Next">→</button>
   <button id="cp-mode">${cpDesign?t('Tương tác','Interactive'):t('Ảnh mẫu','Design preview')}</button>
   <button id="cp-expand">${document.fullscreenElement?t('Thoát','Exit'):t('Toàn màn hình','Full screen')}</button></div>
   ${cpDesign?`<img alt="${p.title}" src="optima-${p.id}.png">`:`<div class="cp-sheet">
   <div class="cp-top"><div><small>${p.id}　/　${p.scope}</small><h2>${caseTitle(cpIndex)}</h2></div>
   <label>${p.filter} <select>${[...(k===1?['All']:[]),...p.options].map(x=>`<option ${x===choice?'selected':''}>${x}</option>`).join('')}</select></label></div>
   <div class="cp-numbers">${p.cards.map(card).join('')}</div><div class="cp-charts">${p.charts.map(chart).join('')}</div>
   <div class="cp-table"><table><thead><tr>${p.dims.concat(ms).map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.slice(0,k).concat(ms.map((_,j)=>formatStudy(r[k+j],p.formats[j]))).map(v=>`<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`}`
  const active=el.querySelector('[aria-pressed=true]')
  active.parentElement.scrollLeft=active.offsetLeft-30
  $('#cp-comment').innerHTML=`<small>${t('NHẬN ĐỊNH TRÊN MẪU GỐC','ORIGINAL STUDY FINDING')}　/　${p.id}</small><h2>${en?p.headline:p.vi}</h2><p>${en?['Estimates use 300 simulated batches and 2,000 batch bootstrap draws.','Base interest gains of 5,801 VND fall short of extra cost and loss of 22,984 VND.','Keep the original sample separate from Matrix v2. S1 is base and S2 is stress.','Boosting AUC rose from 0.7536 to 0.7735 on existing cardholders.','Validate on future cohorts before changing the cutoff.','Net units fall from 83.30 to 1.70 as severity rises from 55% to 75%.','Masked 2014 outcomes showed 27.38% events against an inferred 7.96%.','Cash surplus excludes funding costs, operating costs and discounting.','Return is a response proxy. Neither event proves disbursement.'][cpIndex]:p.action}</p><a href="${p.source}">${t('Nguồn dữ liệu','Source aggregates')} ↗</a>`
 }
 function step(i){cpIndex=(i+9)%9;cpFilter=undefined;draw()}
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