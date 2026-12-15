const assert=require('node:assert/strict'),a=require('./reader.js');
const targets=[{id:'9',text:'तां चावश्यम्'},{id:'10',text:'मन्दं मन्दम्'}];
const r=a.resolve({segments:[{id:'9',text:'मन्दं मन्दम्',start:2,end:5},{id:'10',text:'तां चावश्यम्',start:6,end:8}]},targets,8);
assert.deepEqual(r.map(x=>x.target.id),['10','9']);assert.equal(a.at(r,1),-1);assert.equal(a.at(r,2),0);assert.equal(a.at(r,5),-1);assert.equal(a.at(r,6),1);assert.equal(a.at(r,8),-1);
assert.throws(()=>a.resolve({segments:[{text:'मन्दं मन्दम्',start:3,end:5},{text:'तां चावश्यम्',start:4,end:6}]},targets));
assert.throws(()=>a.resolve({segments:[{text:'असंगतम्',start:0,end:1}]},targets));
assert.throws(()=>a.resolve({segments:[{text:'तां चावश्यम्',start:0,end:9}]},targets,8));
assert.throws(()=>a.resolve({segments:[{text:'तां चावश्यम्',start:0,end:1}]},[...targets,{id:'x',text:'तां चावश्यम्'}]));
console.log('Alignment tests passed: text mismatch fallback, gaps, timing bounds, overlap, ambiguity.');
