from selenium import webdriver
from selenium.common import NoSuchElementException,TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import time

PROMISED_DOWN = 150
PROMISED_UP = 20
TWITTER_EMAIL = "totripletsweera@gmail.com"
TWITTER_PASSWORD = "pass123newpass"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

class InternetSpeedTwitterBot:
    def __init__(self,down,up):
        self.down = down
        self.up = up


    def get_internet_speed(self):
        pass

    def tweet_at_provider(self):
        pass



# twitter_bot = InternetSpeedTwitterBot()
# twitter_bot.get_internet_speed()
# twitter_bot.tweet_at_provider()

driver = webdriver.Chrome(chrome_options)
# driver.get("https://www.speedtest.net")
#
# time.sleep(2)
#
# go_button = driver.find_element(By.CLASS_NAME,"start-text")
# go_button.click()
#
# time.sleep(80)
#
# download_speed_tag = driver.find_element(By.CLASS_NAME,"download-speed")
# download_speed = download_speed_tag.text
#
# upload_speed_tag = driver.find_element(By.CLASS_NAME,"upload-speed")
# upload_speed = upload_speed_tag.text
#
# print(f"Download Speed: {download_speed}")
# print(f"\nUpload Speed: {upload_speed}")

upload_speed = 100
download_speed= 100

driver.get("https://x.com")
time.sleep(2)
login_button = driver.find_element(By.XPATH,"//*[@id='react-root']/div/div/div[2]/main/div/div/div[1]/div/div/div[3]/div[4]/a/div/span/span")
login_button.click()

time.sleep(4)
email_input = driver.find_element(By.CLASS_NAME,'r-30o5oe')
email_input.send_keys(TWITTER_EMAIL)

time.sleep(2)
email_input.send_keys(Keys.ENTER)

# next_button = driver.find_element(By.CLASS_NAME,"r-qvutc0")
# next_button = driver.find_element(By.XPATH,'//*[@id="react-root"]/div/div/div/main/div/div/div/div[2]/div[2]/div/button[2]')

# next_button.click()

time.sleep(2)
password_input = driver.find_element(By.XPATH,'//*[@id="react-root"]/div/div/div/main/div/div/div/div[2]/div[2]/div[1]/div/div/div/div[3]/div/label/div/div[2]/div[1]/input')
password_input.send_keys(TWITTER_PASSWORD)

final_login_button = driver.find_element(By.XPATH,"//*[@id='react-root']/div/div/div/main/div/div/div/div[2]/div[2]/div[2]/div/div/div[1]/div/div/button/div")
final_login_button.click()

time.sleep(2)



