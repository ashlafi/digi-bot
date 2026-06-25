import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

TARGET_PRODUCT_NAME = "لپ تاپ 16.2 اینچی اپل مدل MacBook Pro MGE94 2026 LLA-M5 Max-48GB RAM-2TB SSD-Retina 120Hz"
URL = "https://www.digikala.com/tags/macbook-pro-m5/"

def run_bot():
    print("\n--- شروع فرآیند بررسی دیجی‌کالا ---")
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # حتماً برای گیت‌هاب باید هدلس باشد
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--window-size=1920,1080")
    
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        driver.get(URL)
        wait = WebDriverWait(driver, 20)
        
        driver.execute_script("window.scrollTo(0, 1000);")
        time.sleep(3)
        
        product_element = wait.until(
            EC.presence_of_element_located((By.XPATH, f"//h3[contains(text(), '{TARGET_PRODUCT_NAME}')]"))
        )
        
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_element)
        time.sleep(1)
        product_element.click()
        
        if len(driver.window_handles) > 1:
            driver.switch_to.window(driver.window_handles[-1])
            
        wait.until(EC.presence_of_element_located((By.XPATH, "//h1")))
        print("صفحه محصول باز شد. ۱۰ ثانیه توقف...")
        time.sleep(10)
        
        total_height = int(driver.execute_script("return document.body.scrollHeight"))
        for i in range(1, total_height, 400):
            driver.execute_script(f"window.scrollTo(0, {i});")
            time.sleep(0.2)
            
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        print("اسکرول با موفقیت انجام شد.")
    except Exception as e:
        print(f"خطا در این دوره: {e}")
    finally:
        try:
            driver.quit()
        except:
            pass
        print("--- پایان این دوره ---")

if __name__ == "__main__":
    # اجرای ۳ دوره متوالی با فاصله ۵ دقیقه در هر بار بیدار شدن گیت‌هاب
    for loop in range(3):
        run_bot()
        if loop < 2:  # بعد از دور سوم دیگر منتظر نماند
            print("انتظار ۵ دقیقه‌ای درون‌برنامه‌ای تا دوره بعدی...")
            time.sleep(300)
