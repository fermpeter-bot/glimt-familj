from playwright.sync_api import sync_playwright
import subprocess,os,datetime,secrets
codes=[secrets.token_hex(10) for _ in range(7)]
date=datetime.datetime.now(datetime.timezone.utc).date()
proc=subprocess.Popen(['node','server.mjs'],env=dict(os.environ,PORT='3102',START_DATE=str(date),INVITES=','.join(codes)))
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  a=b.new_page(is_mobile=True,has_touch=True)
  a.goto('http://127.0.0.1:3102/')
  a.fill('input',codes[0])
  a.click('button')
  a.wait_for_selector('article')
  c=a.context.new_cdp_session(a)
  for w,h in [(320,640),(390,844),(430,932),(844,390)]:
   a.set_viewport_size(dict(width=w,height=h))
   a.evaluate('main.scrollTop=0')
   a.wait_for_timeout(300)
   dims=a.evaluate('[document.documentElement.scrollWidth,main.scrollWidth,main.clientWidth,Math.max(...Array.from(main.children,s=>s.scrollWidth))]')
   print(w,dims)
   if os.getenv('MEASURE'):continue
   assert max(dims)<=w
   assert a.evaluate("Array.from(main.children).every(s=>s.offsetHeight<=main.clientHeight+1)")
   for i in range(11):
    c.send('Input.dispatchTouchEvent',dict(type='touchStart' if not i else 'touchMove',touchPoints=[dict(x=w*.72-i*6,y=h*.8-i*h*.05)]))
    a.wait_for_timeout(24)
   c.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[]))
   a.wait_for_timeout(950)
   result=a.evaluate('[scrollX,main.scrollLeft,main.scrollTop,main.children[1].offsetTop-main.children[0].offsetTop]')
   print(result)
   assert result[:2]==[0,0] and abs(result[2]-result[3])<=1
finally:
 proc.terminate();proc.wait()
