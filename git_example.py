from time import sleep
from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Create Chrome options
o = ChromeOptions()
o.add_experimental_option("detach", True)

# Launch browser
driver = Chrome(options=o)
driver.get("https://www.amazon.in/")
driver.maximize_window()

sleep(2)

# Enter search text
driver.find_element(By.ID, 'twotabsearchtextbox').send_keys('watch')

sleep(2)

# Capture suggestions
sugg = driver.find_elements(By.XPATH, "//div[@class='s-suggestion-container']")

sleep(2)

# Print suggestions
for i in sugg:
    print(i.text)

driver.quit()