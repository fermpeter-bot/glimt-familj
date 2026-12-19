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
    assert a.locator('article').count()==500
    assert 'Dagens' in a.locator('small').first.inner_text()
    save=a.locator('[aria-label=Spara]').first
    assert save.get_attribute('aria-pressed')=='false'
    save.click()
    a.locator('footer button').first.click()
    a.click('summary')
    a.click('menu button[data-topic="4"]')
    assert a.locator('article').count()==20 and a.locator('.source').count()==20
    a.click('summary')
    a.click('menu button[data-topic="9"]')
    assert a.locator('article').count()==23
    a.click('summary')
    a.click('text=Logga ut')
    a.wait_for_selector('input')
  finally:proc.terminate();proc.wait()
print('OK')
