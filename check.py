from playwright.sync_api import sync_playwright
import subprocess,os,datetime,time,secrets
codes=[secrets.token_hex(10) for _ in range(7)]
url='http://127.0.0.1:3100/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for day in [0,29,30,-1]:
  date=datetime.datetime.now(datetime.timezone.utc).date()-datetime.timedelta(days=day)
  proc=subprocess.Popen(['node','server.mjs'],env=dict(os.environ,PORT='3100',START_DATE=str(date),INVITES=','.join(codes)))
  try:
   time.sleep(.4)
   a=b.new_page(viewport=dict(width=390,height=844))
   a.set_default_timeout(8000)
   a.on('pageerror',lambda e: print(e))
   if day in [30,-1]:
    assert a.goto(url).status==403
    continue
   assert a.goto(url).status==401
   assert a.request.post(url,form=dict(code='wrong')).status==401
   for i,c in enumerate(codes[:2]):
    a.fill('input',c)
    a.click('button')
    a.wait_for_selector('article')
    assert a.locator('article').count()==420
    assert 'Dagens' in a.locator('small').first.inner_text()
    from urllib.parse import parse_qs,urlsplit
    a.route('https://duckduckgo.com/**',lambda route:route.fulfill(body="Google",content_type="text/html"))
    card=a.locator('section').nth(3)
    title=card.locator('h1').inner_text()
    card.locator('.search').click()
    a.wait_for_url('https://duckduckgo.com/**')
    assert parse_qs(urlsplit(a.url).query)['q']==[title]
    a.go_back()
    assert card.locator('h1').inner_text()==title and 0<=card.bounding_box()['y']<150
    a.locator('nav button').first.click()
    a.click('summary')
    assert a.input_value('#engine')=='duckduckgo'
    a.select_option('#engine','bing')
    a.reload()
    assert a.input_value('#engine')=='bing'
    save=a.locator('[aria-label=Spara]').first
    assert save.get_attribute('aria-pressed')=='false'
    save.click()
    a.locator('footer button').first.click()
    a.click('summary')
    assert a.locator('menu button').count()==22
    assert not a.locator('[data-topic="0"],[data-topic="4"],[data-topic="7"],[data-topic="17"],#quiz,#report,.rate,.deep').count()
    a.click('menu button[data-topic="9"]')
    assert a.locator('article').count()==23
    a.click('summary')
    a.click('text=Logga ut')
    a.wait_for_selector('input')
  finally:proc.terminate();proc.wait()
print('OK')
