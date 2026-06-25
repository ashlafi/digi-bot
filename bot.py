import time
import requests
import random
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

TARGET_PRODUCT_NAME = "لپ تاپ 16.2 اینچی اپل مدل MacBook Pro MGE94 2026 LLA-M5 Max-48GB RAM-2TB SSD-Retina 120Hz"
URL = "https://www.digikala.com/tags/macbook-pro-m5/"

def get_free_proxies():
    """گرفتن لیست پروکسی‌های رایگان و تازه از اینترنت"""
    print("در حال دریافت لیست پروکسی‌های جدید...")
    try:
        response = requests.get("https://api.proxyscrape.com/v2/?request=displayproxies&protocol=http&timeout=10000&country=all&ssl=all&anonymity=all")
        if response.status_code == 200:
            proxies = response.text.split('\r\n')
            # حذف مقادیر خالی
            proxies = [p for p in proxies if p]
            print(f"{len(proxies)} پروکسی پیدا شد.")
            return proxies
    except Exception as e:
        print(f"خطا در دریافت پروکسی: {e}")
    return []

def run_bot(proxy=None):
    print("\n--- شروع فرآیند بررسی دیجی‌کالا ---")
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # اگر پروکسی موجود بود، آن را به مرورگر تزریق کن
    if proxy:
        print(f"استفاده از آی‌پی پروکسی: {proxy}")
        chrome_options.add_argument(f'--proxy-server={proxy}')
    else:
        print("استفاده از آی‌پی مستقیم سرور گیت‌هاب (بدون پروکسی)")

    driver = None
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        
        # تنظیم زمان انتظار برای لود شدن با پروکسی (چون پروکسی‌ها شاید کمی کند باشند)
        driver.set_page_load_timeout(30) 
        
        driver.get(URL)
        wait = WebDriverWait(driver, 25)
        
        driver.execute_script("window.scrollTo(0, 1000);")
        time.sleep(4)
        
        product_element = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//h3[contains(text(), '{TARGET_PRODUCT_NAME}')]"))
        )
        
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_element)
        time.sleep(2)
        product_element.click()
        
        if len(driver.window_handles) > 1:
            driver.switch_to.window(driver.window_handles[-1])
            
        wait.until(EC.presence_of_element_located((By.XPATH, "//h1")))
        print("صفحه محصول باز شد. ۱۰ ثانیه توقف...")
        time.sleep(10)
        
        total_height = int(driver.execute_script("return document.body.scrollHeight"))
        for i in range(1, total_height, 400):
            driver.execute_script(f"window.scrollTo(0, {i});")
            time.sleep(0.3)
            
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        print("اسکرول با موفقیت انجام شد.")
        return True # اجرای موفق
    except Exception as e:
        print(f"خطا در این دوره (احتمالاً به خاطر کندی پروکسی): {e}")
        return False # اجرای ناموفق
    finally:
        if driver:
            try:
                driver.quit()
            except:
                pass
        print("--- پایان این دوره ---")

if __name__ == "__main__":
    # ۱. گرفتن لیست پروکسی‌ها
    proxy_list = get_free_proxies()
    
    # اجرای ۳ دوره متوالی با فاصله ۵ دقیقه
    for loop in range(3):
        success = False
        attempts = 0
        
        # تلاش مجدد با پروکسی‌های مختلف در صورت خراب بودن پروکسی انتخاب شده
        while not success and attempts < 5:
            selected_proxy = random.choice(proxy_list) if proxy_list else None
            success = run_bot(selected_proxy)
            attempts += 1
            if not success and proxy_list:
                print("تلاش مجدد با یک آی‌پی پروکسی دیگر...")
                time.sleep(2)
        
        if loop < 2:
            print("انتظار ۵ دقیقه‌ای درون‌برنامه‌ای تا دوره بعدی...")
            time.sleep(300)
