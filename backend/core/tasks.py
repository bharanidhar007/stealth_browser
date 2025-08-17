import os, tempfile
from celery import shared_task
import undetected_chromedriver as uc
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

@shared_task
def run_job(run_id: int):
    # Minimal demo: open a page and capture title
    opts = Options()
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-blink-features=AutomationControlled')
    profile_dir = tempfile.mkdtemp(prefix='profile_')
    opts.add_argument(f'--user-data-dir={profile_dir}')
    driver = uc.Chrome(options=opts, headless=False)
    try:
        driver.get('https://example.com')
        title = driver.title
        print('[run_job]', run_id, 'title=', title)
    finally:
        driver.quit()
