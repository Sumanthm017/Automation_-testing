from selenium import webdriver
import time
import os

# Launch Chrome
driver = webdriver.Chrome()
driver.get("https://www.google.com")

time.sleep(2)  # Wait for page to load

# ✅ Create a screenshots folder on the Desktop if it doesn't exist
save_path = r"C:\Users\railf\OneDrive\Desktop\auto_test\screenshots"
os.makedirs(save_path, exist_ok=True)

# ✅ Save screenshot with full valid path and extension
screenshot_file = os.path.join(save_path, "google.png")
driver.save_screenshot(screenshot_file)

print(f"Screenshot saved at: {screenshot_file}")

driver.quit()
