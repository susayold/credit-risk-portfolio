const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert');
const nodes={},ctx=vm.createContext({document:{getElementById:k=>nodes[k]??={},querySelector:()=>({})}});
vm.runInContext(fs.readFileSync(process.argv[2]||'index.html','utf8').split('<script>')[1].split('</script>')[0],ctx);
for(let i=0;i<3;i++){
 vm.runInContext('render('+i+')',ctx);
 let s=nodes.slider;
 for(let v=s.min;v<=s.max;v+=s.step){
 s.value=v;s.oninput();assert(!/undefined|NaN|Infinity/.test(nodes.estimate.textContent));
 }
 assert(nodes.decision.textContent.length>20);
}
console.log('Three interactive cases passed');
