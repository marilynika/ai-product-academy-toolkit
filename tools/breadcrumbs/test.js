// Dependency-free smoke tests of the inline engine and generated DOM strings.
// Run: node test.js. These tests use only fictional data and a minimal DOM stub.
// Real browser interaction and visual testing are separate.
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync(require('node:path').join(__dirname,'index.html'),'utf8');
const nodes=new Map();
function node(id){if(!nodes.has(id))nodes.set(id,{innerHTML:'',textContent:'',value:'',checked:false,hidden:false,disabled:false,addEventListener(){},classList:{add(){},remove(){},toggle(){}},insertAdjacentHTML(_,s){this.innerHTML+=s},showModal(){},close(){},click(){}});return nodes.get(id)}
const ctx=vm.createContext({console,URL,Intl,Date,Map,Set,Array,Object,Number,String,Math,JSON,RegExp,Error,Blob,Promise,setTimeout,alert(){},confirm(){return true},window:{scrollTo(){}},document:{getElementById:node,querySelectorAll(){return[]},createElement(){return node('a')}}});
const run=s=>vm.runInContext(s,ctx,{timeout:10000});
run(html.split('<script>')[1].split('</script>')[0]);
assert.match(node('sourceLabel').innerHTML,/Fictional data/);
assert.match(node('leads').innerHTML,/academy.example/);
assert.match(node('insights').innerHTML,/Show evidence/);
assert.match(run('try{normalize({bad:[]})}catch(e){e.message}'),/No supported/);
assert(!run('esc("<img src=x onerror=alert(1)>")').includes('<img'));
const d=run('normalize({history:[{url:"https://google.com/search?q=AI+agent+workflow",title:"Example",timestamp:"2026-01-01T10:00:00Z"},{url:"https://accounts.example/login",title:"password access_token=123",timestamp:"2026-01-01T10:01:00Z"},{url:"https://google.com/search?q=AI+agent+workflow",title:"Example",timestamp:"2026-01-01T10:00:00Z"},{url:"chrome-extension://example/",timestamp:"2026-01-01T10:00:00Z"}]})');
assert.equal(d.rows.length,2);assert.equal(d.invalid,1);assert.equal(d.duplicate,1);
assert.equal(d.rows[0].safeQuery,'AI agent workflow');
assert.equal(d.rows[1].title,'Private or account page');
assert(d.rows[0].topics.includes('building'));
run('load(demo(),true,"demo")');let total=run('result.records');
node('from').value='2026-12-01';run('applyDates()');assert(run('result.records')<total);
run('resetDates()');assert.equal(run('result.records'),total);
node('leadFilter').value='0';run('renderLeads()');const key=run('result.candidates[0].key');
ctx.key=key;run('states.set(key,"dismissed");renderLeads()');
assert(!node('leads').innerHTML.includes('data-lead="'+key+'"'));
node('showDone').checked=true;run('renderLeads()');assert(node('leads').innerHTML.includes('data-lead="'+key+'"'));
assert(!/<script[^>]+src=|fetch\(|XMLHttpRequest|navigator\.sendBeacon/.test(html));
console.log('PASS: synthetic import, invalid/duplicate records, decoded search, private-page suppression, escaping, period filters, lead states, and absence of network code.');
