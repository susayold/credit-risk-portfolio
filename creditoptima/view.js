function evidenceChart(p,rows,ch,w=540,h=246,format,brand){
 const [type,title,...js]=ch, k=p.dims.length, n=rows.length
 const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
 const values=rows.flatMap(r=>js.map(j=>r[k+j]))
 const horizontal=type==='B'||type==='I'
 const m=js.length, pct=p.formats[js[0]].includes('%')
 const color=[brand,'#bd772b','#328c86'], hi=Math.max(0,...values),lo=Math.min(0,...values)
 const high=hi||(!lo?1:0),low=lo,span=high-low
 const x0=horizontal?Math.min(140,Math.max(65,Math.max(...rows.map(r=>r[0].length))*7.4+9)):66
 const W=w-x0-24,H=h-42, step=horizontal?H/n:W/n
 const x=v=>x0+W*(v-low)/span,y=v=>12+H*(high-v)/span
 const f=(v,j)=>format(v,p.formats[j])
 const tick=v=>pct?(v*100).toFixed(1)+'%':Math.abs(v)>=1e6?(v/1e6).toFixed(1)+'m':Math.abs(v)>=1000?(v/1000).toFixed(1)+'k':+v.toFixed(span<.1?4:span<10?2:1)
 const text=(a,b,v,anchor='middle')=>'<text x="'+a+'" y="'+b+'" text-anchor="'+anchor+'" font-size="13" fill="#334e61">'+esc(v)+'</text>'
 const line=(a,b,c,d,col='#dbe3e6',size=1)=>'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="'+col+'" stroke-width="'+size+'"/>'
 let svg=''
 for(let i=0;i<=4;i++){
  const v=low+i*span/4
  svg+=horizontal?line(x(v),12,x(v),12+H)+text(x(v),H+34,tick(v)):line(x0,y(v),x0+W,y(v))+text(x0-8,y(v)+4,tick(v),'end')
 }
 if(low<0)svg+=horizontal?line(x(0),10,x(0),H+12,'#92432a',2):line(x0,y(0),x0+W,y(0),'#92432a',2)
 const band=Math.min(42,.72*step/m)
 rows.forEach((r,i)=>{
  const z=(i+.5)*step,a=x0+z,b=12+z
  if(horizontal)svg+=text(x0-8,b+5,r[0],'end')
  else if(i%Math.max(1,Math.ceil((r[0].length*7+8)/step))===0)svg+=text(a,H+34,r[0])
  const tip=esc(r[0]+' · '+js.map(j=>p.metrics[j]+' '+f(r[k+j],j)).join(' / '))
  svg+='<g><title>'+tip+'</title>'
  if(type==='I'){
   const [v,l,u]=js.map(j=>r[k+j])
   svg+=line(x(l),b,x(u),b,color[0],4)+line(x(l),b-8,x(l),b+8,color[0],2)+line(x(u),b-8,x(u),b+8,color[0],2)+'<circle cx="'+x(v)+'" cy="'+b+'" r="7" fill="'+color[1]+'"/>'+text(Math.min(x0+W-46,Math.max(x0+46,x(v))),b-15,tick(v))
  }else js.forEach((j,q)=>{
   const v=r[k+j], shift=band*(q-m/2),clr=color[q]
   if(type==='L'){
    if(i)svg+=line(a-step,y(rows[i-1][k+j]),a,y(v),clr,3)
    svg+='<circle r="4" cx="'+a+'" cy="'+y(v)+'" fill="'+clr+'"/>'
   }else if(horizontal)svg+=line(x(0),b+shift+band/2,x(v),b+shift+band/2,clr,band*.91)
   else svg+=line(a+shift+band/2,y(0),a+shift+band/2,y(v),clr,band*.91)
  })
  svg+='</g>'
 })
 const legend=type==='I'?'<span style="color:#995319">● Estimate</span>　━ 95% CI':js.map((j,i)=>'<span style="color:'+color[i]+'">● '+esc(p.metrics[j])+'</span>').join('　')
 return '<b>'+esc(title)+'</b><div class="cp-key" style="font-size:14px;margin:6px 0">'+legend+'</div><svg role="img" aria-label="'+esc(title)+'" viewBox="0 0 '+w+' '+h+'" style="width:100%;display:block;height:auto">'+svg+'</svg>'
}


const studyDesign=[
 {
  "style": "A",
  "tag": "LIMIT DECISION",
  "vn": "Quyết định hạn mức",
  "charts": [
   [
    "I",
    "Net vs KEEP · 95% interval",
    1,
    2,
    3
   ],
   [
    "B",
    "Shortfall · VND",
    0
   ],
   [
    "C",
    "Event and distress rates",
    4,
    5
   ]
  ]
 },
 {
  "style": "B",
  "tag": "VALUE BRIDGE",
  "vn": "Phân rã giá trị",
  "charts": [
   [
    "B",
    "Interest, cost and losses",
    0,
    1,
    2
   ],
   [
    "I",
    "Net vs rule · 95% interval",
    3,
    4,
    5
   ],
   [
    "C",
    "Net value · VND",
    3
   ]
  ]
 },
 {
  "style": "C",
  "tag": "POLICY EVIDENCE",
  "vn": "Bằng chứng chính sách",
  "charts": [
   [
    "I",
    "Effect and 95% bounds",
    1,
    2,
    3
   ],
   [
    "C",
    "Shortfall · VND",
    0
   ],
   [
    "B",
    "Interval width",
    4
   ]
  ]
 },
 {
  "style": "D",
  "tag": "PAYMENT HISTORY",
  "vn": "Lịch sử thanh toán",
  "charts": [
   [
    "C",
    "Ranking and precision",
    0,
    3
   ],
   [
    "B",
    "Probability error",
    1,
    2
   ],
   [
    "C",
    "Calibration · O/E",
    4
   ]
  ]
 },
 {
  "style": "F",
  "tag": "SCORE BANDS",
  "vn": "Nhóm điểm",
  "charts": [
   [
    "L",
    "Observed defaults vs PD",
    3,
    4
   ],
   [
    "C",
    "Events and forecast",
    1,
    2
   ],
   [
    "C",
    "Accounts",
    0
   ]
  ]
 },
 {
  "style": "A",
  "tag": "MARGIN STRESS",
  "vn": "Biên lợi nhuận",
  "charts": [
   [
    "C",
    "Net units after losses",
    2
   ],
   [
    "L",
    "Loss units",
    3
   ],
   [
    "L",
    "Default rate",
    4
   ]
  ]
 },
 {
  "style": "B",
  "tag": "SELECTION",
  "vn": "Chọn mẫu",
  "charts": [
   [
    "B",
    "Rejections and originations",
    3,
    2
   ],
   [
    "L",
    "Resolved bad rate",
    4
   ],
   [
    "C",
    "Resolved and bad",
    0,
    1
   ]
  ]
 },
 {
  "style": "E",
  "tag": "PRICING",
  "vn": "Định giá",
  "charts": [
   [
    "L",
    "Interest vs event rate",
    2,
    3
   ],
   [
    "C",
    "Cash surplus",
    4
   ],
   [
    "C",
    "Loan count",
    0
   ]
  ]
 },
 {
  "style": "C",
  "tag": "OFFER RESPONSE",
  "vn": "Phản hồi đề nghị vay",
  "charts": [
   [
    "B",
    "Return and acceptance",
    1,
    2
   ],
   [
    "C",
    "Implied annual yield",
    0
   ]
  ]
 }
]
const caseTitle=i=>en?creditStudy[i].title:creditStudy[i].vn
function chapterLinks(){
 return '<div class="cp-links"><a href="#studies"><small>CREDIT STRATEGY</small><h2>'+t('Chiến lược hạn mức tín dụng','Credit limit strategy')+'</h2>'+t('9 phân tích từ hạn mức đến định giá','Nine studies from limits to pricing')+' ↗</a><a href="#report"><small>POWER BI</small><h2>'+t('Báo cáo bổ sung','Supplementary report')+'</h2>'+t('9 trang và 45 công thức DAX','9 pages and 45 DAX measures')+' ↗</a></div>'
}
function optimaStudies(){
 return '<div class="cp-text"><small>CREDITOPTIMA</small><h1>'+t('Bằng chứng cho quyết định hạn mức','Evidence for the limit decision')+'</h1><p>'+t('Ba phân tích đầu so sánh giá trị sau chi phí và tổn thất trên mỗi tài khoản đủ điều kiện. Các nghiên cứu sau đánh giá riêng khả năng dự báo và những giới hạn khi áp dụng cho hồ sơ mới.','The first three analyses compare net value per eligible account. The remaining studies assess prediction and the limits of applying these findings to new applicants.')+'</p>'+
 creditStudy.map((p,i)=>'<article><small>'+p.scope+'</small><h2>'+caseTitle(i)+'</h2><p>'+(en?p.headline:p.vi+' '+p.action)+'</p><a href="#report" data-study="'+i+'">'+t('Mở phân tích','Explore analysis')+' ↗</a>　<a href="'+p.source+'">'+t('Dữ liệu tổng hợp','Source aggregates')+' ↗</a></article>').join('')+
 '</div>'
}

let cpIndex=0,cpFilter,cpDesign=true
document.addEventListener('click',event=>{
 const target=event.target.closest('[data-study]')
 if(target){cpIndex=+target.dataset.study;cpFilter=undefined;cpDesign=true}
})
function reportShell(){
 return `<div class="cp-text"><small>CREDITOPTIMA　/　POWER BI</small><h1>${t("Chiến lược hạn mức tín dụng","Credit limit strategy")}</h1>
 <p>${t("Do chưa thể nhúng Power BI Service, tôi lập trình bản tương tác để minh họa báo cáo Power BI bằng dữ liệu tổng hợp. Tab Ảnh Power BI hiển thị thiết kế dự kiến. Để xem báo cáo trong Power BI Desktop, bạn có thể","Power BI Service is unavailable for embedding here. I built this interactive web preview from the study aggregates. Power BI screenshots show the planned layouts. To inspect the report in Power BI Desktop, you can")} <a href="mailto:nguyen28052005@gmail.com?subject=CreditOptima%20PBIX">${t("xin file PBIX qua email","request the PBIX by email")} ↗</a>.</p></div>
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
  const concept=studyDesign[cpIndex]
  function chart(ch){
   return '<div class="cp-chart">'+evidenceChart(p,rows,ch,rows.length>6?680:476,235,formatStudy,'#1e3651')+'</div>'
  }
  el.innerHTML=`<div class="cp-tabs">${creditStudy.map((a,i)=>`<button data-index="${i}" aria-pressed="${i===cpIndex}">${a.id} · ${caseTitle(i)}</button>`).join('')}</div>
   <div class="cp-actions"><button data-change="-1" aria-label="Previous">←</button>${p.id} / 09<button data-change="1" aria-label="Next">→</button>
   <button id="cp-mode">${cpDesign?t('Tương tác','Interactive'):t('Ảnh Power BI','Power BI screenshot')}</button>
   <button id="cp-expand">${document.fullscreenElement?t('Thoát','Exit'):t('Toàn màn hình','Full screen')}</button></div>
   ${cpDesign?`<img alt="${p.title}" src="optima-${p.id}.png?v=frame574">`:`<div class="cp-sheet cp-${concept.style}">
   <div class="cp-top"><div><small>${p.id}　/　${p.scope}</small><h2>${caseTitle(cpIndex)}</h2></div>
   <label>${p.filter} <select>${[...(k===1?['All']:[]),...p.options].map(x=>`<option ${x===choice?'selected':''}>${x}</option>`).join('')}</select></label></div>
   <div class="cp-topic">${en?concept.tag:concept.vn}</div><div class="cp-numbers">${p.cards.map(card).join('')}</div><div class="cp-charts">${concept.charts.map(chart).join('')}</div>
   <div class="cp-table"><table><thead><tr>${p.dims.concat(ms).map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.slice(0,k).concat(ms.map((_,j)=>formatStudy(r[k+j],p.formats[j]))).map(v=>`<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`}`
  const active=el.querySelector('[aria-pressed=true]')
  active.parentElement.scrollLeft=active.offsetLeft-30
  paintFinding($('#cp-comment'),en?p.headline:p.vi,en?'Key finding':'Nhận định',p.id,`${en?['Estimates use 300 simulated batches and 2,000 batch bootstrap draws.','Base interest gains of 5,801 VND fall short of extra cost and loss of 22,984 VND.','Keep the original sample separate from Matrix v2. S1 is base and S2 is stress.','Boosting AUC rose from 0.7536 to 0.7735 on existing cardholders.','Validate on future cohorts before changing the cutoff.','Net units fall from 83.30 to 1.70 as severity rises from 55% to 75%.','Masked 2014 outcomes showed 27.38% events against an inferred 7.96%.','Cash surplus excludes funding costs, operating costs and discounting.','Return is a response proxy. Neither event proves disbursement.'][cpIndex]:p.action}`)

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
function paintFinding(el,raw,label,page,detail=''){
 const panel=document.createElement('div')
 panel.className='crBrief'
 const flag=document.createElement('div')
 flag.className='crFlag'
 flag.innerHTML='<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20h18M4 15l6-6 4 4 6-8m-5 0h5v5"/></svg>'
 const tag=document.createElement('div')
 tag.className='crTag'
 tag.textContent=label
 const text=document.createElement('div')
 text.className='crBody'
 const t=raw.trim().replace(/([^.!?]) (Tôi đề xuất|Tôi sẽ|I would |I recommend )/g,'$1. $2')
 const end=t.search(/[.!?]\s+(?=[A-ZÀ-Ỹ0-9])/u)
 const lead=end>0?t.slice(0,end+1):t
 const tail=[end>0?t.slice(end+1).trim():'',detail.trim()].filter(Boolean).join(' ')
 const title=document.createElement('div')
 title.className='crLead'
 const pattern=/(?:[+−-]?\d+(?:[.,]\d+)*(?:%|×|x\b| bp[s]?\b| điểm phần trăm| nghìn tỷ đồng| triệu USD| tỷ đồng| triệu đồng| đồng)|\$[\d.,]+[MBK]?)/gu
 let offset=0
 for(const match of lead.matchAll(pattern)){
  title.append(lead.slice(offset,match.index))
  const value=document.createElement('span');value.textContent=match[0];title.append(value)
  offset=match.index+match[0].length
 }
 title.append(lead.slice(offset));text.append(tag,title)
 if(tail){const body=document.createElement('div');body.className='crText';body.textContent=tail;text.append(body)}
 panel.append(flag,text);el.replaceChildren(panel)
}

;(()=>{const style=document.createElement('style');style.textContent=".finding:not([hidden]),#cp-comment:has(.crBrief){display:block;background:#fff;border:0;padding:0;margin:0;box-shadow:none;border-radius:0;text-align:left}\n.crBrief{box-sizing:border-box;display:flex;align-items:flex-start;gap:18px;padding:23px clamp(18px,3vw,38px) 25px;background:linear-gradient(110deg,#f0faf9 0%,#f7faff 57%,#f2f6fe);border-top:1px solid #d7e8ea;position:relative;font-family:\"Segoe UI\",system-ui,sans-serif;overflow-wrap:anywhere;text-align:left;letter-spacing:normal}\n.crFlag{flex:none;width:44px;height:44px;display:grid;place-items:center;border-radius:14px;color:#087c72;background:#d4f4ee;border:1px solid #bde9df}\n.crBody{max-width:980px;min-width:0}\n.crTag{font:700 12px/1.5 \"Segoe UI\",system-ui,sans-serif;color:#096c65;letter-spacing:.085em;text-transform:uppercase;margin:0 0 5px}\n.crLead{font:650 clamp(18px,1.5vw,22px)/1.4 \"Segoe UI\",system-ui,sans-serif;color:#122c4a;letter-spacing:-.015em;text-wrap:pretty}\n.crLead span{color:#007469;font-weight:750}\n.crText{margin-top:7px;color:#3e5670;font:400 16px/1.58 \"Segoe UI\",system-ui,sans-serif;text-wrap:pretty}\ndialog .finding:not([hidden]){max-height:24dvh;overflow:auto}\ndialog .crBrief{padding:12px 4vw;background:#132a46;border-color:#29415e}\ndialog .crFlag{display:none}\ndialog .crTag,dialog .crLead span{color:#7ae3cf}\ndialog .crLead{color:white;font-size:17px}\ndialog .crText{color:#d6e4f5;font-size:15px;margin-top:3px}\n@media(max-width:660px){.crBrief{padding:17px 16px 20px;gap:0}.crFlag{position:absolute;right:14px;top:12px;width:29px;height:29px;border-radius:9px}.crFlag svg{width:16px}.crTag{margin-bottom:11px}.crLead{font-size:17px}.crText{font-size:15px}}\n";document.head.append(style)})()
