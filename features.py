from playwright.sync_api import sync_playwright
import subprocess,os,datetime,time,secrets
codes=[secrets.token_hex(10) for _ in range(7)]
url='http://127.0.0.1:3101/'
date=datetime.datetime.now(datetime.timezone.utc).date()
proc=subprocess.Popen(['node','server.mjs'],env=dict(os.environ,PORT='3101',START_DATE=str(date),INVITES=','.join(codes)))
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
  a=b.new_page(viewport=dict(width=375,height=812))
  a.set_default_timeout(6000)
  a.on('pageerror',lambda e: print(e))
  def login(i):
   a.fill('input',codes[i]);a.click('button');a.wait_for_selector('article')
  a.goto(url)
  login(0)
  a.locator('.deep').first.click()
  assert len(a.locator('#view p').last.inner_text())>25
  a.click('.action')
  a.click('#quiz')
  assert 'kort till' in a.inner_text('#view')
  a.click('.close')
  a.locator('.rate').first.click()
  a.locator('.choice').last.click()
  a.click('summary');a.click('#report')
  assert 'felaktigt' in a.input_value('textarea')
  a.click('.close')
  for i in range(5):
   a.keyboard.press('ArrowDown');a.wait_for_timeout(750)
  a.click('#quiz')
  for i in range(5):
   a.locator('.choice').first.click()
   assert a.locator('.right').count()==1
   a.click('.action')
   if i==1:
    a.reload();a.click('#quiz')
  assert 'av 5 rätt' in a.inner_text('#view')
  a.locator('.choice').first.click();a.click('.action')
  a.click('.close');a.click('summary');a.click('text=Logga ut')
  login(1)
  a.click('summary');a.click('#report')
  assert a.locator('textarea').count()==0
  a.click('.close');a.click('#quiz')
  assert 'kort till' in a.inner_text('#view')
  print('OK')
finally:
 proc.terminate();proc.wait()
