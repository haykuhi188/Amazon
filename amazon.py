from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://www.amazon.com/")
time.sleep(3)


driver.find_element(By.CLASS_NAME, "a-button-text").click()
time.sleep(3)


search_box = driver.find_element(By.ID, "twotabsearchtextbox")
search_box.send_keys("laptop")
search_box.send_keys(Keys.RETURN)
time.sleep(3)


laptops = driver.find_elements(By.CSS_SELECTOR, ".s-main-slot .s-result-item")


for laptop in laptops[:10]:
    try:
        title = laptop.find_element(By.CSS_SELECTOR, ".a-text-normal").text 
    except:
        title = "No title"
    
    try:
        view = laptop.find_element(By.CSS_SELECTOR, ".a-size-small .a-link-normal").text  
    except:
        view = "No views"

    print(f"Title: {title}")
    print(f"View: {view}")

driver.quit()


