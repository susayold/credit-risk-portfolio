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
  "tag": "BACKTEST",
  "vn": "Kiểm tra dự báo",
  "charts": [
   [
    "C",
    "Events and both forecasts",
    1,
    2,
    3
   ],
   [
    "B",
    "O/E before and after",
    4,
    5
   ],
   [
    "C",
    "Population shift · PSI",
    7
   ]
  ]
 },
 {
  "style": "D",
  "tag": "CYCLE WATCH",
  "vn": "Theo dõi chu kỳ",
  "charts": [
   [
    "L",
    "Default path",
    1,
    2
   ],
   [
    "C",
    "Payoffs",
    5
   ],
   [
    "L",
    "O/E through time",
    3
   ]
  ]
 },
 {
  "style": "B",
  "tag": "MODEL BENCHMARK",
  "vn": "So sánh mô hình",
  "charts": [
   [
    "B",
    "Default counts",
    1,
    2
   ],
   [
    "C",
    "Brier vs constant",
    6,
    7
   ],
   [
    "B",
    "Ranking · AUC",
    4
   ]
  ]
 },
 {
  "style": "F",
  "tag": "CALIBRATION",
  "vn": "Hiệu chỉnh",
  "charts": [
   [
    "L",
    "Events across score bands",
    1,
    2,
    3
   ],
   [
    "C",
    "Adjusted O/E",
    4
   ],
   [
    "L",
    "Realized rate",
    5
   ]
  ]
 },
 {
  "style": "E",
  "tag": "ROLL & CURE",
  "vn": "Quá hạn và phục hồi",
  "charts": [
   [
    "L",
    "Forward roll rates",
    0,
    1
   ],
   [
    "L",
    "Cure to current",
    2
   ],
   [
    "C",
    "D3 share",
    3
   ]
  ]
 },
 {
  "style": "C",
  "tag": "STRESS TEST",
  "vn": "Kiểm tra sức chịu đựng",
  "charts": [
   [
    "B",
    "Scenario loss · USD m",
    0
   ],
   [
    "C",
    "Loss severity",
    1
   ],
   [
    "B",
    "Default odds multiplier",
    2
   ]
  ]
 },
 {
  "style": "D",
  "tag": "LOSS COVERAGE",
  "vn": "Độ bao phủ tổn thất",
  "charts": [
   [
    "L",
    "Count vs balance coverage",
    0,
    1
   ],
   [
    "C",
    "Unmatched · USD m",
    2
   ],
   [
    "C",
    "USD m per point",
    3
   ]
  ]
 },
 {
  "style": "F",
  "tag": "LOSS DRIVERS",
  "vn": "Yếu tố gây tổn thất",
  "charts": [
   [
    "C",
    "Lifetime loss · USD m",
    5,
    6
   ],
   [
    "L",
    "Loss O/E",
    7
   ],
   [
    "L",
    "Fitted PD and severity",
    2,
    4
   ]
  ]
 },
 {
  "style": "B",
  "tag": "RECOVERY",
  "vn": "Thu hồi nợ",
  "charts": [
   [
    "B",
    "Recovered principal · EUR m",
    2,
    3
   ],
   [
    "C",
    "Gain · EUR m",
    4
   ],
   [
    "C",
    "Cost coverage",
    7
   ]
  ]
 },
 {
  "style": "C",
  "tag": "DISCOUNTING",
  "vn": "Chiết khấu",
  "charts": [
   [
    "B",
    "Loss by horizon · EUR m",
    4,
    5
   ],
   [
    "C",
    "Default share",
    1,
    2
   ],
   [
    "B",
    "Open cases",
    3
   ]
  ]
 }
]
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
let cpIndex=0,cpFilter,cpDesign=true
document.addEventListener('click',event=>{
 const target=event.target.closest('[data-study]')
 if(target){cpIndex=+target.dataset.study;cpFilter=undefined;cpDesign=true}
})
function reportShell(){
 return `<div class="cp-text"><small>CREDITPARAM　/　POWER BI</small><h1>${tr("Kiểm định mô hình và tổn thất","Model validation and credit losses")}</h1>
 <p>${tr("Tôi lập trình bản tương tác để minh họa báo cáo Power BI bằng dữ liệu tổng hợp. Tab Ảnh Power BI hiển thị thiết kế dự kiến. Để xem báo cáo trong Power BI Desktop, bạn có thể","I built this interactive web preview from the study aggregates. Power BI screenshots show the planned layouts. To inspect the report in Power BI Desktop, you can")} <a href="mailto:nguyen28052005@gmail.com?subject=CreditParam%20PBIX">${tr("xin file PBIX qua email","request the PBIX by email")} ↗</a>.</p></div>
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
  const concept=studyDesign[cpIndex]
  function chart(ch){
   return '<div class="cp-chart">'+evidenceChart(p,rows,ch,rows.length>6?680:476,235,num,'#10364f')+'</div>'
  }
  el.innerHTML=`<div class="cp-tabs">${creditStudy.map((a,i)=>`<button data-index="${i}" aria-pressed="${i===cpIndex}">${a.id} · ${caseTitle(i)}</button>`).join('')}</div>
   <div class="cp-actions"><button data-change="-1" aria-label="Previous">←</button>${p.id} / 10<button data-change="1" aria-label="Next">→</button>
   <button id="cp-mode">${cpDesign?tr('Tương tác','Interactive'):tr('Ảnh Power BI','Power BI screenshot')}</button>
   <button id="cp-expand">${document.fullscreenElement?tr('Thoát','Exit'):tr('Toàn màn hình','Full screen')}</button></div>
   ${cpDesign?`<img alt="${p.title}" src="powerbi/${p.id}.png?v=canvas155">`:`<div class="cp-sheet cp-${concept.style}">
   <div class="cp-top"><div><small>${p.id}　/　${p.scope}</small><h2>${caseTitle(cpIndex)}</h2></div>
   <label>${p.filter} <select>${[...(k===1?['All']:[]),...p.options].map(x=>`<option ${x===choice?'selected':''}>${x}</option>`).join('')}</select></label></div>
   <div class="cp-topic">${en?concept.tag:concept.vn}</div><div class="cp-numbers">${p.cards.map(card).join('')}</div><div class="cp-charts">${concept.charts.map(chart).join('')}</div>
   <div class="cp-table"><table><thead><tr>${p.dims.concat(ms).map(x=>`<th>${x}</th>`).join('')}</tr></thead><tbody>${rows.map(r=>`<tr>${r.slice(0,k).concat(ms.map((_,j)=>num(r[k+j],p.formats[j]))).map(v=>`<td>${v}</td>`).join('')}</tr>`).join('')}</tbody></table></div></div>`}`
  const active=el.querySelector('[aria-pressed=true]')
  active.parentElement.scrollLeft=active.offsetLeft-30
  paintFinding($('#cp-comment'),en?p.headline:p.vi,en?'Key finding':'Nhận định',p.id,`${en?['Assess calibration by score band before expanding use.','Track competing payoffs and other exits separately.','FM12 uses its own label for origination scores below 730.','Check band-level differences before changing the intercept again.','Monthly counts repeat accounts. Compare the same loan ages.','Treat the scenario as a retrospective sensitivity exercise.','Incomplete loss records cannot establish lifetime LGD.','Unpaid principal serves as an exposure proxy.','Separate gross changes from net cash collections.','Do not add alternative discount scenarios together.'][cpIndex]:p.action}`)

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

function paintFinding(el,raw,label,page,detail=''){
 const en=label==='Key finding'
 const panel=document.createElement('div')
 panel.className='crBrief'
 const body=document.createElement('div')
 body.className='crBody'
 const t=raw.trim().replace(/([^.!?]) (Tôi đề xuất|Tôi sẽ|I would |I recommend )/g,'$1. $2')
 const end=t.search(/[.!?]\s+(?=[A-ZÀ-Ỹ0-9])/u)
 const lead=end>0?t.slice(0,end+1):t
 let tail=end>0?t.slice(end+1).trim():''
 const rec=tail.search(/(?:^|(?<=[.!?]\s))(?:Tôi đề xuất|Tôi sẽ|Nên |Cần kiểm định lại|I would |I recommend )/u)
 if(rec>=0){detail=tail.slice(rec).replace(/^Tôi đề xuất /,'').trim(); detail=detail.charAt(0).toUpperCase()+detail.slice(1);tail=tail.slice(0,rec).trim()}
 function cell(cls,title,str){
  const box=document.createElement('div'),tag=document.createElement('div'),value=document.createElement('div')
  box.className='crCell '+cls+'Box';tag.className='crTag';tag.textContent=title
  value.className=cls
  const pattern=/[+−-]?\d+(?:[.,]\d+)*(?:%|×|x\b| bp[s]?\b|(?= (?:giá trị|ngày đáo hạn|ô|hồ sơ|khoản vay|tuần|ca xấu|dòng)(?:\s|[.,]|$)))|\$[\d.,]+[MBK]?/gu
  let i=0
  for(const m of str.matchAll(pattern)){
   value.append(str.slice(i,m.index))
   const num=document.createElement('span');num.textContent=m[0];value.append(num);i=m.index+m[0].length
  }
  value.append(str.slice(i));box.append(tag,value);body.append(box)
 }
 cell('crLead',en?'Key finding':'Phát hiện chính',lead)
 if(tail)cell('crText',en?'Business context':'Ý nghĩa',tail)
 if(detail)cell('crAction',en?'Next step':'Đề xuất',detail)
 const cells=[...body.children]
 body.style.setProperty('--tracks',cells.map((c,i)=>Math.max(.88,Math.min(1.38,Math.sqrt(c.lastChild.textContent.length/75)*(i===0?1.13:1))).toFixed(2)+'fr').join(' '))
 panel.append(body);el.replaceChildren(panel)
}


;(()=>{const style=document.createElement('style');style.textContent=".finding:not([hidden]),#cp-comment:has(.crBrief){display:block;background:#fff;border:0;padding:0;margin:0;box-shadow:none;border-radius:0;text-align:left}\n.crBrief{box-sizing:border-box;display:flex;align-items:flex-start;gap:18px;padding:23px clamp(18px,3vw,38px) 25px;background:linear-gradient(110deg,#f0faf9 0%,#f7faff 57%,#f2f6fe);border-top:1px solid #d7e8ea;position:relative;font-family:\"Segoe UI\",system-ui,sans-serif;overflow-wrap:anywhere;text-align:left;letter-spacing:normal}\n.crFlag{flex:none;width:44px;height:44px;display:grid;place-items:center;border-radius:14px;color:#087c72;background:#d4f4ee;border:1px solid #bde9df}\n.crBody{max-width:980px;min-width:0}\n.crTag{font:700 12px/1.5 \"Segoe UI\",system-ui,sans-serif;color:#096c65;letter-spacing:.085em;text-transform:uppercase;margin:0 0 5px}\n.crLead{font:650 clamp(18px,1.5vw,22px)/1.4 \"Segoe UI\",system-ui,sans-serif;color:#122c4a;letter-spacing:-.015em;text-wrap:pretty}\n.crLead span{color:#007469;font-weight:750}\n.crText{margin-top:7px;color:#3e5670;font:400 16px/1.58 \"Segoe UI\",system-ui,sans-serif;text-wrap:pretty}\ndialog .finding:not([hidden]){max-height:24dvh;overflow:auto}\ndialog .crBrief{padding:12px 4vw;background:#132a46;border-color:#29415e}\ndialog .crFlag{display:none}\ndialog .crTag,dialog .crLead span{color:#7ae3cf}\ndialog .crLead{color:white;font-size:17px}\ndialog .crText{color:#d6e4f5;font-size:15px;margin-top:3px}\n@media(max-width:660px){.crBrief{padding:17px 16px 20px;gap:0}.crFlag{position:absolute;right:14px;top:12px;width:29px;height:29px;border-radius:9px}.crFlag svg{width:16px}.crTag{margin-bottom:11px}.crLead{font-size:17px}.crText{font-size:15px}}\n";document.head.append(style)})()

;(()=>{const st=document.createElement("style");st.textContent=".finding:not([hidden]),#cp-comment:has(.crBrief){container-type:inline-size;display:block;padding:0;border:0;background:#fff;margin:0;border-radius:0}\n.crBrief,dialog .crBrief{display:block;background:white;padding:0;letter-spacing:normal;overflow-wrap:anywhere;border-top:1px solid #dce5ef;text-align:left}\n.crBody{display:grid;grid-template-columns:var(--tracks);padding:22px 0;max-width:none;gap:0;align-items:stretch}\n.crCell{min-width:0;padding:0 clamp(16px,2cqw,28px);border-left:1px solid #dce5ef}\n.crCell:first-child{border:0}\n.crCell .crTag{display:flex;align-items:center;gap:9px;margin:0 0 8px;font:700 12px/1.5 \"Segoe UI\",system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#245678}\n.crTag:before{display:block;content:\"\";width:14px;height:3px;border-radius:3px;background:currentColor}\n.crTextBox .crTag{color:#5953a9}\n.crActionBox .crTag{color:#007567}\n.crCell .crLead,.crCell .crAction,.crCell .crText{margin:0;padding:0;font:400 16px/1.5 \"Segoe UI\",system-ui,sans-serif;letter-spacing:normal;color:#364e67;text-wrap:pretty}\n.crCell .crLead{font-weight:650;color:#132e4a;font-size:17px;line-height:1.42}\n.crCell .crLead span{color:#007569;font-weight:700}\n.crCell .crAction{color:#174c4a;font-weight:500}\n.crBody .crContext{grid-column:1/-1;border-top:1px solid #dce5ef;padding:11px 0 0;margin:17px 2cqw -5px;font:400 14px/1.5 \"Segoe UI\",system-ui,sans-serif;color:#53677d}\ndialog .crBody{padding:14px 0}\ndialog .finding:not([hidden]){max-height:36dvh;overflow:auto}\ndialog .crBrief{border-top:0}\n@container(max-width:780px){\n .crBody,dialog .crBody{grid-template-columns:1fr;padding:16px 18px;gap:13px}\n .crCell{padding:0;border:0}\n .crCell .crTag{margin-bottom:4px;font-size:11px}\n .crCell .crLead,.crCell .crText,.crCell .crAction{font-size:15px}\n .crBody .crContext{margin:0;font-size:13px}\n}\n";document.head.append(st)})();
