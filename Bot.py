import re
import time
import requests
import pandas as pd
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

EXCEL_URL = "https://rpachallenge.com/assets/downloadFiles/challenge.xlsx"
SITE_URL = "https://rpachallenge.com/"
EXCEL_PATH = Path("challenge.xlsx")

def download_excel(url: str, dest: Path):
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    dest.write_bytes(r.content)

def normalize_label(s: str) -> str:
    return re.sub(r"\s+", " ", str(s).strip().lower())

def setup_driver() -> webdriver.Chrome:
    opts = Options()
    opts.add_argument("--start-maximized")
    opts.add_experimental_option("detach", True)
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=opts)
    driver.set_page_load_timeout(30)
    return driver

def click_start(driver: webdriver.Chrome):
    driver.get(SITE_URL)
    wait = WebDriverWait(driver, 15)
    xpaths = [
        "//button[normalize-space()='Start']",
        "//button[contains(., 'Start')]",
        "//input[@type='button' and @value='Start']",
        "//input[@value='Start']"
    ]
    for xp in xpaths:
        try:
            btn = wait.until(EC.element_to_be_clickable((By.XPATH, xp)))
            btn.click()
            return
        except Exception:
            pass

def get_field_mapping(driver: webdriver.Chrome) -> dict:
    wait = WebDriverWait(driver, 15)
    wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.inputFields rpa1-field")))
    fields = driver.find_elements(By.CSS_SELECTOR, "div.inputFields rpa1-field")
    mapping = {}
    for f in fields:
        label_el = f.find_element(By.TAG_NAME, "label")
        input_el = f.find_element(By.TAG_NAME, "input")
        lbl = normalize_label(label_el.text)
        mapping[lbl] = input_el
    return mapping

def fill_and_submit_row(driver: webdriver.Chrome, col_map: dict, row: dict):
    mapping = get_field_mapping(driver)
    for lbl_norm, input_el in mapping.items():
        src_col = col_map.get(lbl_norm)
        if not src_col:
            continue
        val = row.get(src_col, "")
        if pd.isna(val):
            val = ""
        input_el.clear()
        input_el.send_keys(str(val))
    submit = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "div.inputFields input[type='submit']"))
    )
    anchor = next(iter(mapping.values()))
    submit.click()
    try:
        WebDriverWait(driver, 10).until(EC.staleness_of(anchor))
    except Exception:
        time.sleep(0.3)

def main():
    if not EXCEL_PATH.exists():
        download_excel(EXCEL_URL, EXCEL_PATH)
    df = pd.read_excel(EXCEL_PATH)
    col_map = {normalize_label(c): c for c in df.columns}
    driver = setup_driver()
    click_start(driver)
    for _, row in df.iterrows():
        fill_and_submit_row(driver, col_map, row.to_dict())
    time.sleep(2)

if __name__ == "__main__":
    main()