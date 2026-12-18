const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const nodes={},attributes={};
const attr=id=>{
 const values=attributes[id]??={};
 return {setAttribute:(k,v)=>values[k]=String(v),removeAttribute:k=>delete values[k]};
};
const ctx=vm.createContext({document:{getElementById:k=>nodes[k]??=attr(k),querySelector:()=>({})}});
const file=process.argv[2]||'index.html';
vm.runInContext(fs.readFileSync(file,'utf8').split('<script>')[1].split('</script>')[0],ctx);
for(let i=0;i<3;i++){
 vm.runInContext('render('+i+')',ctx);
 let s=nodes.slider;
 for(let v=s.min;v<=s.max;v+=s.step){
  s.value=v;s.oninput();assert(!/undefined|NaN|Infinity/.test(nodes.estimate.textContent));
 }
 assert(nodes.decision.textContent.length>20);
}
console.log('Three interactive cases passed');

if(path.basename(file)==='outcomes.html'){
 for(const i of [1,2,0,1]){
  vm.runInContext('render('+i+')',ctx);
  assert.equal(nodes.tabs,undefined,'Do not replace study buttons during selection');
  for(let j=0;j<3;j++)assert.equal(attributes['study-'+j]['aria-pressed'],String(i===j));
 }
 const scenarios=[
  ['Return event','57.73%','56.74%','-0.98 pp','-3.22 to 1.25 pp','includes zero'],
  ['Acceptance event','42.04%','38.68%','-3.36 pp','-5.57 to -1.15 pp','lies below zero'],
  ['Selected flag','53.06%','52.10%','-0.96 pp','-3.21 to 1.30 pp','includes zero'],
 ];
 vm.runInContext('render(1)',ctx);
 assert(nodes.intro.textContent.includes('during 2016'));
 assert(nodes.scope.textContent.includes('31,252 eligible first offers, 7,885 with sufficient overlap in 76 strata'));
 for(const [i,[label,lower,higher,gap,interval,reading]] of scenarios.entries()){
  nodes.slider.value=i;
  nodes.slider.oninput();
  assert.equal(attributes.slider['aria-valuetext'],label);
  assert(nodes.metrics.innerHTML.includes('Comparable offers<b>7,885</b>'));
  assert(nodes.metrics.innerHTML.includes('Strata<b>76</b>'));
  assert(nodes.metrics.innerHTML.includes(label+' gap<b>'+gap+'</b>'));
  assert(nodes.bars.innerHTML.includes('Lower yield · '+label+' · '+lower));
  assert(nodes.bars.innerHTML.includes('Higher yield · '+label+' · '+higher));
  assert(nodes.bars.innerHTML.includes('<span>0%</span><span>Weighted rate · shared scale</span><span>100%</span>'));
  const widths=[...nodes.bars.innerHTML.matchAll(/style="width:([\d.]+)%"/g)].map(match=>Number(match[1]));
  assert.equal(widths.length,2);
  for(const [j,printed] of [lower,higher].entries()){
   assert(Math.abs(widths[j]-parseFloat(printed))<.006,'Bar must use the same 0–100% scale across outcomes');
  }
  assert(nodes.estimate.textContent.includes('higher minus lower '+gap));
  assert(nodes.estimate.textContent.includes('approximate 95% interval '+interval));
  assert(nodes.decision.textContent.includes(label+': the approximate interval '+reading));
 }
 vm.runInContext('render(2)',ctx);
 assert.equal(attributes.slider['aria-valuetext'],undefined);
 console.log('Offer chart, estimate and interpretation synchronized on all three frozen outcomes');
}
