const fs=require('fs'),assert=require('assert/strict');
const nodes={},element=()=>({selectedIndex:0,value:'',children:[],append(b){this.children.push(b)},replaceChildren(){this.children=[]}})
const document={getElementById:id=>nodes[id]??=element(),createElement:element}
for(const [k,v] of Object.entries({hours:'4',cap:'10',skills:'Arabic, research, Python'}))document.getElementById(k).value=v
const location={protocol:'file:'}
eval(fs.readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0]+ `
assert.equal($('list').children.length,6)
assert.equal(assess(samples[0]).net,54)
assert.equal(assess(samples[1]).state,'Skip')
assert.equal(assess(samples[2]).net,null)
assert.equal(assess(samples[3],Date.parse('2027-01-03')).state,'Skip')
assert.equal(assess(samples[5]).state,'Skip')
$('cap').value='9';assert.equal(assess(samples[0]).state,'Skip')
$('raw').value='تصميم مقابل إيداع <img src=x>'; $('eff').value=1
for(let i=0;i<2;i++)$('entry').onsubmit({preventDefault(){}})
assert.equal(rows.length,7)
assert(!$('detail').innerHTML.includes('<img'))
$('yes').onclick()
assert.equal(assess(rows.at(-1)).state,'Skip')
assert(affinity(rows.at(-1))>.5)
assert.equal(assess({title:'Proof',kind:'lead',url:'',body:'$0'}).state,'Skip')
assert.equal(assess({title:'Proof',kind:'lead',url:'',body:'100 USD'}).moneyHint,'100 usd')
assert.equal(assess({title:'English',kind:'paste',body:'Fixed $120',fee:5,h:3}).rate,38)
console.log('PASS: 14 decision, feedback and interaction checks')
`)
