from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import re
import time

# ---------- 20 Universities List ----------
universities = [
    "University of Karachi",
    "NED University of Engineering and Technology",
    "Lahore University of Management Sciences",
    "National University of Sciences and Technology",
    "COMSATS University Islamabad",
    "University of Punjab",
    "Institute of Business Administration Karachi",
    "Aga Khan University",
    "Quaid-i-Azam University",
    "University of Engineering & Technology Lahore",
    "Bahria University",
    "FAST National University of Computer and Emerging Sciences",
    "Pakistan Institute of Engineering and Applied Sciences",
    "University of Peshawar",
    "University of Sindh",
    "Iqra University",
    "Beaconhouse National University",
    "University of Gujrat",
    "University of Malakand",
    "University of Sargodha"
]

# ---------- Setup Driver ----------
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

results = []

for uni in universities:
    print(f"\nSearching: {uni}")
    driver.get("https://ror.org/")

    # ----------- Search Box -----------
    search_box = wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
        )
    )
    search_box.clear()
    search_box.send_keys(uni)
    search_box.send_keys(Keys.ENTER)

    time.sleep(2)  # Thoda wait for results to load

    # ----------- Click First Result to go to detail page -----------
    try:
        first_result = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
            )
        )
        first_result.click()
    except:
        print(f"{uni} → No result found")
        results.append({"university": uni, "grid_number": None})
        continue

    # ----------- GRID Extraction -----------
    try:
        grid_span = wait.until(
            EC.presence_of_element_located((By.XPATH, "//span[normalize-space()='GRID']"))
        )

        grid_number = driver.execute_script("""
            let node = arguments[0].nextSibling;
            while (node) {
                if (node.nodeType === 3) {
                    const text = node.textContent.trim();
                    const match = text.match(/grid\\.[a-z0-9.]+/i);
                    if (match) return match[0];
                }
                node = node.nextSibling;
            }
            return null;
        """, grid_span)

        if grid_number:
            grid_id_only = grid_number.split('grid.')[-1]
            print(f"{uni} → GRID ID: {grid_number}  →  {grid_id_only}")
        else:
            page_text = driver.find_element(By.TAG_NAME, "body").text
            match = re.search(r'grid\.[a-z0-9.]+', page_text, re.IGNORECASE)
            grid_number = match.group(0) if match else None
            print(f"{uni} → Fallback se mila: {grid_number}")

    except Exception as e:
        grid_number = None
        print(f"{uni} → Error: {e}")

    results.append({
        "university": uni,
        "grid_number": grid_number
    })

# ---------- Save to CSV ----------
df = pd.DataFrame(results)
df.to_csv("grid_numbers_detail_page.csv", index=False)
print("\nAll done! Results saved in grid_numbers_detail_page.csv")

driver.quit()
