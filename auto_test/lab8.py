from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Launch Chrome
driver = webdriver.Chrome()

# Open the page
driver.get("https://the-internet.herokuapp.com/dropdown")

time.sleep(2)  # Let the page load

# Locate the dropdown
dropdown = Select(driver.find_element(By.ID, "dropdown"))

# ✅ Valid options: "1" or "2"
dropdown.select_by_value("2")

print("Selected:", dropdown.first_selected_option.text)

# Close browser
driver.quit()
