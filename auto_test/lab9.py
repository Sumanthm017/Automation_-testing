from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open the page
driver.get("https://the-internet.herokuapp.com/checkboxes")

# Wait a moment to ensure page loads
time.sleep(2)

# Find all checkboxes
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

# Click each checkbox and print its state
for cb in checkboxes:
    cb.click()
    print("Checked:", cb.is_selected())

# Close the browser
driver.quit()
