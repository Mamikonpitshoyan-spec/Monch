# from selenium import webdriver
# from selenium.webdriver.common.by import By
# import time

# driver = webdriver.Chrome()
# driver.maximize_window()
# try:
#     driver.get(url='https://smartcode.am/hy/')
#     time.sleep(3)
#     block = driver.find_elements(By.CLASS_NAME,'staff-item')
    
#     for i in block:
#         print(i.text)
#         print(20*'*')
#     # for i in range(1, 16):
#     #     block = driver.find_element(By.CSS_SELECTOR,f'body > main > section.staff.bg-silver > div > div.section-box > div > div:nth-child({i})')
#     #     print(block.text)
#     #     print(20*'/')
# except Exception as ex:
#     print(ex.__class__.__name__)
# finally:
#      driver.close()   
#      driver.quit()        








# undetected ov(aysinqn vorosh pashtpanichneri abxod anox)
import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
import time

driver = uc.Chrome()
driver.maximize_window()
try:
    driver.get(url='https://smartcode.am/hy/')
    time.sleep(3)


except Exception as ex:
    print(ex.__class__.__name__)
finally:
     driver.close()   
     driver.quit()  