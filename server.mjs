import http from 'node:http'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import {parse} from 'node:querystring'
const codes=(process.env.INVITES||'').split(',').map(s=>s.trim())
const start=Date.parse(process.env.START_DATE+'T00:00:00Z')
if(!Number.isFinite(start)||codes.length!==7||new Set(codes).size!==7||codes.some(c=>!/^[-_a-zA-Z0-9]{16,64}$/.test(c)))throw Error('Ange START_DATE och sju unika INVITES')
const end=start+30*86400000
const tokens=codes.map(c=>createHash('sha256').update(c).digest('hex'))
const library=JSON.parse(readFileSync('cards.json','utf8'))
// Preserve card IDs for bookmarks and shared links.
const visible=library.map(c=>c && ![0,4,7,17].includes(c[0]) ? c.slice(0,3) : null)
const page=readFileSync('index.html','utf8').replace('CARD_LIBRARY',JSON.stringify(visible))
const login=`<!doctype html><html lang="sv"><meta charset=utf-8><meta name="viewport" content="width=device-width,initial-scale=1"><title>Glimt</title><style>body{background:#f6f7f2;color:#152e26;display:grid;place-items:center;min-height:90vh;font:17px/1.5 system-ui}form{background:white;border-radius:26px;padding:2rem;width:min(78vw,340px)}h1{font: bold 44px Georgia;margin:0}input,button{box-sizing:border-box;padding:14px;width:100%;border:1px solid #ccd8ce;border-radius:18px;margin:8px 0;font:inherit}button{background:#116449;color:white}</style><form method=post action="/"><h1>Glimt</h1><p>Välkommen till familjetestet! Dina bokmärken och ämnen sparas i den här webbläsaren.</p><label>Din inbjudningskod<input name=code type=password required autocomplete=current-password></label><button>Öppna Glimt</button></form>`
const engines={
 duckduckgo:['DuckDuckGo','https://duckduckgo.com/?q='],
 google:['Google','https://www.google.com/search?q='],
 bing:['Bing','https://www.bing.com/search?q='],
 startpage:['Startpage','https://www.startpage.com/sp/search?query=']
}
http.createServer(async(req,res)=>{
 res.setHeader('Cache-Control','private, no-store')
 res.setHeader('X-Robots-Tag','noindex')
 res.setHeader('X-Frame-Options','DENY')
 function send(status,data,type='text/html; charset=utf-8'){
  res.writeHead(status,{'Content-Type':type})
  res.end(data)
 }
 if(req.url==='/health')return send(200,'ok')
 if(req.url==='/logout'){
  res.setHeader('Set-Cookie','glimt=; Path=/; Max-Age=0; HttpOnly; SameSite=Lax')
  res.setHeader('Location','/')
  return send(303,'')
 }
 const now=Date.now()
 if(now<start||now>=end)return send(403,now<start?'Familjetestet börjar '+process.env.START_DATE:'Familjetestet är avslutat.')
 if(req.method==='POST'&&req.url==='/'){
  let data=''
  try{for await(const chunk of req){data+=chunk;if(data.length>512)return send(413,'')}}catch{return res.destroy()}
  const i=codes.indexOf(parse(data).code)
  if(i<0)return send(401,login.replace('<label>','<p>Fel kod. Försök igen.</p><label>'))
  res.setHeader('Set-Cookie','glimt='+tokens[i]+'; HttpOnly; SameSite=Lax; Path=/; Max-Age='+Math.ceil((end-now)/1000)+(process.env.RENDER?'; Secure':''))
  res.setHeader('Location','/')
  return send(303,'')
 }
 const i=tokens.indexOf(req.headers.cookie?.match(/(?:^|; *)glimt=([^;]+)/)?.[1])
 if(i<0)return send(401,login)
 // A same-origin navigation keeps the tap inside Glimt. Replace this
 // document so that one Back returns to the saved card.
 const search=req.url.match(/^\/sok\/(\d{1,6})(?:\/([a-z]+))?$/)
 if(search){
  const card=visible[Number(search[1])]
  if(!card)return send(404,'Kortet saknas')
  const key=search[2]||'duckduckgo'
  if(!Object.hasOwn(engines,key))return send(404,'Okänd sökmotor')
  const [name,prefix]=engines[key]
  const url=prefix+encodeURIComponent(card[1])
  res.setHeader('Referrer-Policy','no-referrer')
  return send(200,`<!doctype html><html lang="sv"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Glimt – söker på ${name}</title><body style="background:#f6f7f2;color:#152e26;font:16px system-ui;text-align:center;padding:15vh 1rem"><p>Söker på ${name}…</p><a href="${url}">Fortsätt till ${name}</a><script>location.replace(${JSON.stringify(url)})</script></body></html>`)
 }
 if(req.url==='/')return send(200,page.replace('PROFILE_ID',String(i)).replace('DAY_ID',String(Math.floor((now-start)/86400000))))
 if(/^\/(?:[0-9]|1[0-9]|2[0-4])\.jpg$/.test(req.url)){
  res.setHeader('Cache-Control','private, max-age=3600')
  return send(200,readFileSync(req.url.slice(1)),'image/jpeg')
 }
 send(404,'')
}).listen(Number(process.env.PORT||3000),'0.0.0.0')
