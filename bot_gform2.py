import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import sys

# --- Configuration --- #
EXCEL_FILE = 'data_undian.xlsx'
GOOGLE_FORM_URL = 'https://forms.gle/ArWXq67uFcCUS4167'
CHROME_USER_DATA_DIR = r'C:\Users\YourUser\AppData\Local\Google\Chrome\User Data' # Update this
CHROME_PROFILE_DIRECTORY = 'Profile 39' # Update this

# --- Setup WebDriver --- #
def setup_driver():
    print("Setting up Chrome WebDriver...")
    options = webdriver.ChromeOptions()
    
    # Use existing Chrome profile for persistent login
    if 'YourUser' not in CHROME_USER_DATA_DIR:
        options.add_argument(f"--user-data-dir={CHROME_USER_DATA_DIR}")
        options.add_argument(f"--profile-directory={CHROME_PROFILE_DIRECTORY}")
    else:
        print("Warning: CHROME_USER_DATA_DIR is still using placeholder. Bot will open a fresh Chrome profile.")

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    return driver

# --- Read Data from Excel --- #
def read_excel_data(file_path):
    print(f"Reading data from {file_path}...")
    try:
        df = pd.read_excel(file_path)
        required_columns = ['Tanggal Rekrutmen', 'Agen yang Merekrut', 'Agen yang Direkrut']
        if not all(col in df.columns for col in required_columns):
            raise ValueError(f"Missing one or more required columns in Excel file. Expected: {required_columns}")
        print(f"Total data: {len(df)} rows.")
        return df
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        sys.exit(1)

# --- Fill Google Form --- #
def fill_form(driver, data_row):
    try:
        driver.get(GOOGLE_FORM_URL)
        # Wait for the form container
        WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, 'form')))
        time.sleep(2) # Stability wait

        # 1. Tanggal Rekrutmen
        try:
            date_input = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='date']"))
            )
            formatted_date = pd.to_datetime(data_row['Tanggal Rekrutmen']).strftime('%Y-%m-%d')
            # Using JS to set value for date input is often more reliable
            driver.execute_script("arguments[0].value = arguments[1];", date_input, formatted_date)
            date_input.send_keys("\t") # Trigger change event
            print(f"Filled Tanggal Rekrutmen: {formatted_date}")
        except Exception as e:
            print(f"Error filling Date: {e}")

        # 2. Agen yang Merekrut
        try:
            text_inputs = driver.find_elements(By.XPATH, "//input[@type='text']")
            text_inputs[0].send_keys(data_row['Agen yang Merekrut'])
            print(f"Filled Agen yang Merekrut: {data_row['Agen yang Merekrut']}")
        except Exception as e:
            print(f"Error filling Agen yang Merekrut: {e}")

        # 3. Agen yang Direkrut
        try:
            text_inputs = driver.find_elements(By.XPATH, "//input[@type='text']")
            text_inputs[1].send_keys(data_row['Agen yang Direkrut'])
            print(f"Filled Agen yang Direkrut: {data_row['Agen yang Direkrut']}")
        except Exception as e:
            print(f"Error filling Agen yang Direkrut: {e}")

        # 4. Kantor Agen yang Merekrut (Dropdown 1)
        try:
            dropdowns = driver.find_elements(By.XPATH, "//div[@role='listbox']")
            dropdowns[0].click()
            time.sleep(1)
            option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "(//div[@role='option']//span[contains(text(), 'Digital One')])[1]"))
            )
            option.click()
            print("Filled Dropdown 1: Digital One")
        except Exception as e:
            print(f"Error filling Dropdown 1: {e}")

        time.sleep(3) # PRD requirement

        # 5. Kantor Agen yang Direkrut (Dropdown 2)
        try:
            dropdowns = driver.find_elements(By.XPATH, "//div[@role='listbox']")
            dropdowns[1].click()
            time.sleep(1)
            option = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "(//div[@role='option']//span[contains(text(), 'Digital One')])[2]"))
            )
            option.click()
            print("Filled Dropdown 2: Digital One")
        except Exception as e:
            print(f"Error filling Dropdown 2: {e}")

        time.sleep(1) # PRD requirement

        # 6. Submit
        try:
            submit_btn = driver.find_element(By.XPATH, "//div[@role='button' and .//span[contains(text(), 'Submit') or contains(text(), 'Kirim')]]")
            driver.execute_script("arguments[0].click();", submit_btn)
            print("[★] Form submitted.")
            return True
        except Exception as e:
            print(f"Error clicking Submit: {e}")
            return False

    except Exception as e:
        print(f"[!] Row failed: {e}")
        return False

# --- Fungsi Konfirmasi --- #
def konfirmasi_lanjut():
    while True:
        pilihan = input("\n[?] Chrome sudah terbuka. Lanjutkan proses pengisian form? (YES/NO): ").strip().upper()
        if pilihan in ['YES', 'Y']:
            return True
        elif pilihan in ['NO', 'N']:
            return False
        else:
            print("Pilihan tidak valid. Silakan ketik YES atau NO.")

def main():
    driver = None
    try:
        df = read_excel_data(EXCEL_FILE)
        driver = setup_driver()
        
        # --- Modifikasi di Sini --- #
        # Menahan bot setelah Chrome terbuka untuk meminta konfirmasi Anda
        if not konfirmasi_lanjut():
            print("\n[-] Proses dibatalkan oleh pengguna. Menutup Chrome...")
            return

        print("\n[+] Melanjutkan proses pengisian form otomatis...\n")
        # -------------------------- #

        for index, row in df.iterrows():
            print(f"\nProcessing {index+1}/{len(df)}")
            if fill_form(driver, row):
                print(f"[✓] Success")
            else:
                print(f"[!] Failed")
            time.sleep(2) # Cooldown between forms
    finally:
        if driver: driver.quit()

if __name__ == "__main__":
    main()