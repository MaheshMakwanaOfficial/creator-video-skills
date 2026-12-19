// Run the standalone editor's timing functions without a browser.
const fs = require('node:fs')
const path = require('node:path')
const assert = require('node:assert/strict')
const html = fs.readFileSync(path.join(__dirname, '../cutboard.html'),'utf8')
const code = html.split('<script>')[1].split('let cuts=[], total=')[0]
const {examples,parse,subtitles,csv,stamp} = Function(code + '\nreturn {examples,parse,subtitles,csv,stamp}')()
for(const [index,name] of ['last-light','football','ticket'].entries()){
  const text=fs.readFileSync(path.join(__dirname,'../examples/'+name+'.txt'),'utf8').trim()
  assert.equal(examples[index],text.replace(/\r\n/g,'\n'))
  assert.equal(parse(text).at(-1).end,[16000,12000,12000][index])
}
const board=parse('1.005 | Wide | Hello…\r\n2 | Wait | -\n0.75 | =5+1 | "Back, now"')
assert.equal(subtitles(board),'1\r\n00:00:00,000 --> 00:00:01,005\r\nHello…\r\n\r\n2\r\n00:00:03,005 --> 00:00:03,755\r\n"Back, now"\r\n')
assert.equal(csv(board).split('\r\n')[3],`3,3005,3755,"'=5+1","""Back, now"""`)
assert.equal(stamp(3661010),'01:01:01,010')
for (const bad of ['', '0|a|b','-1|a|b','1|a|b|c','1.0001|a|b','1||b','1|a|','360000|a|b']) assert.throws(()=>parse(bad))
console.log('Examples, timing, silence, Unicode, CSV and invalid input passed.')
