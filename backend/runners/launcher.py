import tempfile
import undetected_chromedriver as uc
from selenium.webdriver.chrome.options import Options

def launch():
    opts = Options()
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-blink-features=AutomationControlled')
    prof = tempfile.mkdtemp(prefix='profile_')
    opts.add_argument(f'--user-data-dir={prof}')
    driver = uc.Chrome(options=opts, headless=False)
    driver.get('https://browserleaks.com/javascript')
    input('Press Enter to close...')
    driver.quit()

if __name__ == '__main__':
    launch()
