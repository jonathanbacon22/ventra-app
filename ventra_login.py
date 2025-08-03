from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from pathlib import Path
from dotenv import load_dotenv
import os
import time

# Replace with your actual credentials
load_dotenv()  # Load environment variables from .env file
USERNAME = os.getenv("VENTRA_USERNAME")
PASSWORD = os.getenv("VENTRA_PASSWORD")

# Set up Chrome driver

# Set download path (e.g., your Downloads folder or project folder)
download_path = str(Path.home() / "Downloads")  # or set to an absolute path

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")  # Run in background

# Set preferences for auto-download
prefs = {
    "download.default_directory": download_path,
    "download.prompt_for_download": False,
    "directory_upgrade": True,
    "safebrowsing.enabled": True
}
options.add_experimental_option("prefs", prefs)

# Pass options to Chrome
driver = webdriver.Chrome(options=options)


try:
    # 1. Open Ventra site
    driver.get("https://www.ventrachicago.com/")
    wait = WebDriverWait(driver, 10)

    # 2. Click the 'Account Login' button to reveal the login fields
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CLASS_NAME, "loginBar"))
    ).click()

    # 3. Wait for username and password fields to become visible
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "txtUsername"))
    ).send_keys(USERNAME)

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "txtPassword"))
    ).send_keys(PASSWORD)

    # 4. Click the actual login button
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "btnHeaderLogin"))
    ).click()

    # 5. Wait for login to complete (or redirect)
    WebDriverWait(driver, 10).until(
        EC.url_changes("https://www.ventrachicago.com/")
    )

    print("✅ Login successful!")

    # Optional: Navigate to ride history
    driver.get("https://www.ventrachicago.com/account/transaction-history/")
    time.sleep(5)

    # get 100 transactions
    trans_select = Select(wait.until(EC.element_to_be_clickable((By.ID, "SelectedNumberOfTransactions"))))
    trans_select.select_by_value("100")
    time.sleep(1)

    # select first card
    card_select = Select(wait.until(EC.element_to_be_clickable((By.ID, "CT_Main_1_drpCards"))))
    card_select.select_by_index(1)  # Skips the "Select" option

    # 7. Click "Search" button
    wait.until(EC.element_to_be_clickable((By.XPATH, '//a[@class="btn2" and contains(text(), "Search")]'))).click()

    # 8. Wait for export button to appear
    export_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//a[contains(@class, "buttons-excel")]'))
    )
    export_btn.click()

    print("✅ Export triggered!")

    # Optional: wait for download to complete
    time.sleep(10)




except Exception as e:
    print("❌ Error:", e)

finally:
    driver.quit()