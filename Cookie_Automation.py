from pymsgbox import password
import json
import requests

def send_message_to_google_chat(message):
    WEBHOOK_URL = 'https://chat.googleapis.com/v1/spaces/AAQAnFMa814/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=cKPVNnbWOXE7Z69y4B5RyN5MnW63Xg3slCu4Pt902B8'
    headers = {
        'Content-Type': 'application/json',
    }
    # Message Payload
    payload = {
        "text": message
    }
    response = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        print("Message sent successfully!")
    else:
        print(f"Failed to send message: {response.status_code}, {response.text}")
def get_cookies_lowes():
    import pymongo
    import time

    from selenium.webdriver.common.by import By
    from selenium.webdriver.chrome.options import Options
    from selenium import webdriver

    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    from datetime import datetime
    import pytz


    # Todo - MongoDB Connection
    try:
        mongo_server = 'mongodb://XB244:diKHUotGh@192.168.3.157:27017/?authSource=admin'
        db = 'lowes_us'
        con = pymongo.MongoClient(mongo_server)
        mydb = con[db]
        slave_con = mydb['cookie_collection_07405']
        item = dict()
    except Exception as e:
        print(f"Error Inside the mongo connection - {e}")

    chrome_prefs = {
        "profile.default_content_setting_values.notifications": 2,
        "profile.default_content_setting_values.popups": 2,
        "enable_do_not_track": True,
    }
    try:
        chrome_options = Options()
        chrome_options.add_argument("--disable-plugins")
        chrome_options.add_argument("--disable-mime-types")
        # chrome_options.add_argument("--headless=new")  # for newer Chrome versions
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--window-size=1920,1080")

        chrome_options.add_argument("--disable-webrtc")
        chrome_options.add_argument("--disable-features=WebRtcHideLocalIpsWithMdns,WebRTC-BWE-Discouragement")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--enable-features=SendDoNotTrack")
        chrome_options.add_experimental_option("prefs", chrome_prefs)
        chrome_options.add_argument("--lang=en-US")
        chrome_options.add_argument("--default-charset=UTF-8")
        # options = Options()
        # options.headless = False
        # options.add_argument(
        #     "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36")  # Start the browser maximized

        # Use Service and WebDriverManager to handle the chromedriver automatically
        # service = Service(ChromeDriverManager().install())
        # chrome_options = Options()
        # chrome_options.add_argument("--incognito")  # This launches Chrome in Incognito mode
        driver = webdriver.Chrome(options=chrome_options)
        driver.execute_script("window.open('https://www.google.com', '_blank');")
        driver.switch_to.window(driver.window_handles[1])

        # Initialize WebDriver with automatically downloaded ChromeDriver
        # driver = webdriver.Chrome(service=service, options=options)
        # driver.maximize_window()

        driver.get("https://www.lowes.com/")
        wait = WebDriverWait(driver, 30)
        try:
            # element = wait.until(EC.visibility_of_element_located((By.XPATH, '//span[@class="delivery-text"]/parent::div/a')))
            try:
                element = wait.until(EC.visibility_of_element_located((By.XPATH, '//div[@class="store-zipcode-wrapper"]//div[@class="sc-8yiyp5-0 iULsjo mastheadstyle"]//span[string-length(text()) = 5]')))
                # element = wait.until(EC.visibility_of_element_located((By.XPATH, '//div[@class="store-zipcode-wrapper"]//span[contains(text(),"07047")]')))
            except:
                element = None
            try:
                element2 = wait.until(EC.visibility_of_element_located((By.XPATH, '''//div[@class="store-zipcode-wrapper"]//div[contains(@class, 'mastheadstyle')]''')))
            except:
                element2 = None

            if element:
                change_zip_xpath = driver.find_element(By.XPATH,'//div[@class="store-zipcode-wrapper"]//div[@class="sc-8yiyp5-0 iULsjo mastheadstyle"]//span[string-length(text()) = 5]')
                change_zip_xpath.click()
            elif element2:
                change_zip_xpath = driver.find_element(By.XPATH,
                                                       '''//div[@class="store-zipcode-wrapper"]//div[contains(@class, 'mastheadstyle')]''')
                change_zip_xpath.click()
            else:
                print("No xpath selected..")
        except Exception as e:
            print(e)
        element1 = wait.until(EC.visibility_of_element_located((By.XPATH, '//input[@placeholder="Enter Zip Code"]')))
        if element1:
            zip_box = driver.find_element(By.XPATH, '//input[@placeholder="Enter Zip Code"]')
            zip_box.send_keys('07405')
            update_btn = driver.find_element(By.XPATH, "//span[text()='Update']")
            update_btn.click()
            time.sleep(2)

        element2 = wait.until(
            EC.visibility_of_element_located((By.XPATH, '//div[@class="store-zipcode-wrapper"]/div/div/a')))
        if element2:
            driver.find_element(By.XPATH, '//div[@class="store-zipcode-wrapper"]/div/div/a').click()
        time.sleep(1)
        element3 = wait.until(EC.visibility_of_element_located(
            (By.XPATH, '//input[@type="text" and @placeholder="ZIP Code, City, State or Store #"]')))
        if element3:
            store_input_box = driver.find_element(By.XPATH,
                                                  '//input[@type="text" and @placeholder="ZIP Code, City, State or Store #"]')
            driver.execute_script("arguments[0].select();", store_input_box)
            store_input_box.send_keys('1957')
            time.sleep(20)
            store_name = driver.find_element(By.XPATH, '//div[@class="titleMainWrapper"]/div/a/span/h5').text
            driver.find_element(By.XPATH, '//div[@class="inputContainer"]/form/button').click()

        time.sleep(5)
        store_name_new = driver.find_element(By.XPATH, '//div[@class="titleMainWrapper"]/div/a/span/h5').text
        while store_name == store_name_new:
            time.sleep(15)
            store_name_new = driver.find_element(By.XPATH, '//div[@class="titleMainWrapper"]/div/a/span/h5').text
        driver.find_element(By.XPATH, '//div[@class="buttonsWrapper"]/button').click()
        time.sleep(10)
        cookies_dict = {cookie['name']: cookie['value'] for cookie in driver.get_cookies()}
        if cookies_dict:
            item['cookie'] = cookies_dict
            item['Timestamp'] = datetime.now()
        if item:
            try:
                filter_query = {"zipcode": "07405"}
                update_data = {"$set": item}
                slave_con.update_one(filter_query, update_data, upsert=True)
                # slave_con.insert_one(item)
                print(f"|----------- Data Inserted -----------|")
            except Exception as e:
                print(f"Error Inside the Insert Data - {e}")
            # Todo - Insert Data
            # try:
            #     slave_con.insert_one(item)
            #     print(f"|----------- Data Inserted -----------|")
            # except Exception as e:
            #     print(f"Error Inside the Insert Data - {e}")
        print("Cookie updated...")
        send_message_to_google_chat(f"Cookie update--07405,{datetime.now()}")
        print(cookies_dict)
        driver.quit()
        return item
    except Exception as e:
        print(f"Error Inside the Selenium Code - {e}")

if __name__ == '__main__':
    main_cookie = get_cookies_lowes()
    print(main_cookie)
