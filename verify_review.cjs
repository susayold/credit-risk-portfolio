const fs=require("node:fs"),vm=require("node:vm"),assert=require("node:assert/strict");
const html=fs.readFileSync("review.html","utf8");
// Contact links open only on request. All dashboard resources must stay offline.
const contacts = [
 'https://www.linkedin.com/in/nguy%E1%BB%85n-ph%E1%BA%A1m-kh%C3%B4i-nguy%C3%AAn-67964b404/',
 'https://github.com/susayold',
 'https://susayold.github.io/financial-risk-analytics-portfolio/'
];
let offline = html;
for (const url of contacts) {
 const link = '<a href="' + url + '"';
 assert(offline.includes(link));
 offline = offline.replace(link, '<a href="#"');
}
assert(!/fetch\(|https?:|__DATA__/.test(offline));
const nodes={nav:{},out:{},filters:{}},ctx=vm.createContext({document:{getElementById:key=>nodes[key]}});
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx);
let count=0;
function check(expr){
 vm.runInContext(expr+';render()',ctx);
 assert(!/NaN|undefined|Infinity%/.test(nodes.out.innerHTML));
 assert(nodes.out.innerHTML.includes('<article>'));
 assert.equal(nodes.nav.innerHTML.match(/<button/g).length,7);
 count++;
}
for(let t=0;t<7;t++)check('tab='+t);
for(let k of vm.runInContext('keys',ctx))for(let a=1;a<=23;a++)for(let t of [0,2,4])check('q="'+k+'";age='+a+';tab='+t);
for(let r of vm.runInContext('O.grid',ctx))check('tab=5;cut='+r[0]+';lgd='+r[1]+';slope='+r[2]);
console.log(count,'views verified');
