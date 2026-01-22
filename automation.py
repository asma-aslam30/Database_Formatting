# # from selenium import webdriver
# # from selenium.webdriver.common.by import By
# # from selenium.webdriver.common.keys import Keys
# # from selenium.webdriver.chrome.service import Service
# # from webdriver_manager.chrome import ChromeDriverManager
# # import time
# # import pandas as pd
# # import re

# # # ---------- Universities List ----------
# # universities = [
# #     "University of Karachi",
# #     "NED University of Engineering and Technology"
# # ]

# # # ---------- Setup Chrome Driver ----------
# # driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# # driver.maximize_window()
# # time.sleep(1)

# # # ---------- Results Storage ----------
# # results = []

# # for uni in universities:
# #     print(f"\nSearching: {uni}")
# #     driver.get("https://ror.org/")
# #     time.sleep(3)

# #     # ----------- Search Box -----------
# #     try:
# #         search_box = driver.find_element(
# #             By.XPATH,
# #             "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input"
# #         )
# #         search_box.clear()
# #         search_box.send_keys(uni)
# #         search_box.send_keys(Keys.ENTER)
# #         time.sleep(3)
# #     except Exception as e:
# #         print("❌ Search box not found:", e)
# #         continue

# #     # ----------- Click First Result -----------
# #     try:
# #         first_result = driver.find_element(
# #             By.XPATH,
# #             "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]"
# #         )
# #         first_result.click()
# #         time.sleep(3)
# #     except Exception as e:
# #         print("❌ First result not found:", e)
# #         continue

# #     # ----------- Extract ROR ID from URL -----------
# #     try:
# #         current_url = driver.current_url
# #         ror_id = current_url.replace("https://ror.org/", "").strip("/")
# #     except:
# #         ror_id = None

# #     # ----------- Extract GRID Number -----------
# #     try:
# #         grid_span = driver.find_element(By.XPATH, "//span[normalize-space()='GRID']")
# #         grid_text = driver.execute_script("return arguments[0].nextSibling.textContent;", grid_span).strip()
# #         match = re.search(r"grid\.(.+)", grid_text, re.IGNORECASE)
# #         grid_number = match.group(1) if match else None
# #     except:
# #         grid_number = None

# #     # ----------- Extract Website -----------
# #     try:
# #         website_elem = driver.find_element(By.XPATH, "//h3[normalize-space()='Website']/following-sibling::a[1]")
# #         website = website_elem.get_attribute("href").strip()
# #     except:
# #         website = None

# #     # ----------- Extract ISNI -----------
# #     try:
# #         isni_elem = driver.find_element(By.XPATH, "//a[contains(@href,'isni.org')]")
# #         isni = isni_elem.text.strip()
# #     except:
# #         isni = None

# #     # ----------- Extract Crossref Funder ID -----------
# #     try:
# #         crossref_elem = driver.find_element(
# #             By.XPATH,
# #             "//a[contains(@href,'crossref.org') or contains(@href,'api.crossref.org')]"
# #         )
# #         crossref = crossref_elem.text.strip()
# #     except:
# #         crossref = None

# #     # ----------- Save Result -----------
# #     results.append({
# #         "university": uni,
# #         "ror_id": ror_id,
# #         "grid_number": grid_number,
# #         "website": website,
# #         "isni": isni,
# #         "crossref": crossref
# #     })

# #     print(f"✅ Done: {uni}")

# # # ---------- Save to CSV ----------
# # df = pd.DataFrame(results)
# # df.to_csv("ror_universities.csv", index=False)
# # print("\nAll done! Results saved in ror_universities.csv")

# # driver.quit()







# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pandas as pd
# import re

# # ---------- Universities List ----------
# universities = [
#     "University of Karachi",
#     "NED University of Engineering and Technology"
# ]

# # ---------- Setup Driver ----------
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.maximize_window()
# wait = WebDriverWait(driver, 10)

# results = []

# for uni in universities:
#     print(f"\nSearching: {uni}")
#     driver.get("https://ror.org/")

#     # ----------- Search Box -----------
#     search_box = wait.until(
#         EC.presence_of_element_located(
#             (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
#         )
#     )
#     search_box.clear()
#     search_box.send_keys(uni)
#     search_box.send_keys(Keys.ENTER)

#     # ----------- Click First Result to go to detail page -----------
#     first_result = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
#         )
#     )
#     first_result.click()

#     # ----------- Extract GRID Number from detail page -----------
#     try:
#         grid_span = wait.until(
#             EC.presence_of_element_located((By.XPATH, "//span[normalize-space()='GRID']"))
#         )
#         grid_text = driver.execute_script(
#             "return arguments[0].nextSibling.textContent;", grid_span
#         ).strip()
#         match = re.search(r"grid\.(.+)", grid_text, re.IGNORECASE)
#         grid_number = match.group(1) if match else None
#         print(f"{uni} GRID Number: {grid_number}")
#     except Exception as e:
#         grid_number = None
#         print(f"{uni} GRID Number not found:", e)

#     results.append({
#         "university": uni,
#         "grid_number": grid_number
#     })

# # ---------- Save to CSV ----------
# df = pd.DataFrame(results)
# df.to_csv("grid_numbers_detail_page.csv", index=False)
# print("\nAll done! Results saved in grid_numbers_detail_page.csv")

# driver.quit()





# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import pandas as pd
# import re

# # ---------- Universities List ----------
# universities = [
#     "University of Karachi",
#     "NED University of Engineering and Technology"
#     # Aur jitni bhi chahiye add kar sakte ho
# ]

# # ---------- Setup Driver ----------
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.maximize_window()
# wait = WebDriverWait(driver, 10)

# results = []

# for uni in universities:
#     print(f"\nSearching: {uni}")
#     driver.get("https://ror.org/")

#     # ----------- Search Box -----------
#     search_box = wait.until(
#         EC.presence_of_element_located(
#             (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
#         )
#     )
#     search_box.clear()
#     search_box.send_keys(uni)
#     search_box.send_keys(Keys.ENTER)

#     # ----------- Click First Result to go to detail page -----------
#     first_result = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
#         )
#     )
#     first_result.click()

#     # ----------- Updated & 100% Working GRID Extraction Logic -----------
#     try:
#         # "GRID" wala span dhoondo
#         grid_span = wait.until(
#             EC.presence_of_element_located((By.XPATH, "//span[normalize-space()='GRID']"))
#         )

#         # JavaScript se next text node se GRID ID nikaalo (ye sabse reliable hai)
#         grid_number = driver.execute_script("""
#             let node = arguments[0].nextSibling;
#             while (node) {
#                 if (node.nodeType === 3) {  // Text node
#                     const text = node.textContent.trim();
#                     const match = text.match(/grid\\.[a-z0-9.]+/i);
#                     if (match) return match[0];  // pura "grid.266518.e"
#                 }
#                 node = node.nextSibling;
#             }
#             return null;
#         """, grid_span)

#         if grid_number:
#             grid_id_only = grid_number.split('grid.')[-1]  # sirf ID: 266518.e
#             print(f"{uni} → GRID ID: {grid_number}  →  {grid_id_only}")
#         else:
#             # Agar JS se nahi mila to fallback: pura page text se try karo
#             page_text = driver.find_element(By.TAG_NAME, "body").text
#             match = re.search(r'grid\.[a-z0-9.]+', page_text, re.IGNORECASE)
#             grid_number = match.group(0) if match else "Not Found"
#             print(f"{uni} → Fallback se mila: {grid_number}")

#     except Exception as e:
#         grid_number = "Error"
#         print(f"{uni} → Error: {e}")

#     results.append({
#         "university": uni,
#         "grid_number": grid_number if grid_number != "Not Found" and grid_number != "Error" else None
#     })

# # ---------- Save to CSV ----------
# df = pd.DataFrame(results)
# df.to_csv("grid_numbers_detail_page.csv", index=False)
# print("\nAll done! Results saved in grid_numbers_detail_page.csv")

# driver.quit()


































# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import re

# # ---------- Read Universities from ODS ----------
# df_unis = pd.read_excel("ebms_uni.ods", engine="odf")  # engine="odf" zaruri hai
# # Assume ODS me column ka naam 'University' hai
 


# # universities = df_unis['university'].tolist()
# universities = df_unis['university'].tolist()[951:1000]


# # ---------- Setup Driver ----------
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.maximize_window()
# wait = WebDriverWait(driver, 10)

# results = []

# for uni in universities:
#     print(f"\nSearching: {uni}")
#     driver.get("https://ror.org/")

#     # ----------- Search Box -----------
#     search_box = wait.until(
#         EC.presence_of_element_located(
#             (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
#         )
#     )
#     search_box.clear()
#     search_box.send_keys(uni)
#     search_box.send_keys(Keys.ENTER)

#     # ----------- Click First Result -----------
#     first_result = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
#         )
#     )
#     first_result.click()

#     # ----------- GRID Extraction -----------
#     try:
#         grid_span = wait.until(
#             EC.presence_of_element_located((By.XPATH, "//span[normalize-space()='GRID']"))
#         )
#         grid_number = driver.execute_script("""
#             let node = arguments[0].nextSibling;
#             while (node) {
#                 if (node.nodeType === 3) {
#                     const text = node.textContent.trim();
#                     const match = text.match(/grid\\.[a-z0-9.]+/i);
#                     if (match) return match[0];
#                 }
#                 node = node.nextSibling;
#             }
#             return null;
#         """, grid_span)

#         if grid_number:
#             grid_id_only = grid_number.split('grid.')[-1]
#             print(f"{uni} → GRID ID: {grid_number}  →  {grid_id_only}")
#         else:
#             page_text = driver.find_element(By.TAG_NAME, "body").text
#             match = re.search(r'grid\.[a-z0-9.]+', page_text, re.IGNORECASE)
#             grid_number = match.group(0) if match else None
#             print(f"{uni} → Fallback se mila: {grid_number}")

#     except Exception as e:
#         grid_number = None
#         print(f"{uni} → Error: {e}")

#     results.append({
#         "university": uni,
#         "grid_number": grid_number
#     })

# # ---------- Save to CSV ----------
# df_results = pd.DataFrame(results)
# df_results.to_csv("grid_numbers_detail_page_updated14.csv", index=False)
# print("\nAll done! Results saved in grid_numbers_detail_page.csv")

# driver.quit()
























































import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import re
import os

# ---------- Read Universities from ODS ----------
df_unis = pd.read_excel("ebms_uni.ods", engine="odf")

# 🔹 Start from index 1001
universities = df_unis['university'].tolist()[8211:]

# ---------- Output File ----------
output_file = "grid_numbers_detail_page_after_6061csv"

# ---------- Setup Driver ----------
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()
wait = WebDriverWait(driver, 10)

def process_batch(universities_batch):
    results = []

    for uni in universities_batch:
        print(f"\nSearching: {uni}")
        driver.get("https://ror.org/")

        try:
            # ----------- Search Box -----------
            search_box = wait.until(
                EC.presence_of_element_located(
                    (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
                )
            )
            search_box.clear()
            search_box.send_keys(uni)
            search_box.send_keys(Keys.ENTER)

            # ----------- Click First Result -----------
            first_result = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
                )
            )
            first_result.click()

            # ----------- GRID Extraction -----------
            try:
                grid_span = wait.until(
                    EC.presence_of_element_located(
                        (By.XPATH, "//span[normalize-space()='GRID']")
                    )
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

                if not grid_number:
                    page_text = driver.find_element(By.TAG_NAME, "body").text
                    match = re.search(r'grid\.[a-z0-9.]+', page_text, re.IGNORECASE)
                    grid_number = match.group(0) if match else None

                print(f"{uni} → GRID: {grid_number}")

            except Exception:
                grid_number = None
                print(f"{uni} → GRID not found")

        except Exception as e:
            grid_number = None
            print(f"{uni} → Error: {e}")

        results.append({
            "university": uni,
            "grid_number": grid_number
        })

    # ---------- Append to CSV (Avoid Duplicate Header) ----------
    df_results = pd.DataFrame(results)

    write_header = not os.path.exists(output_file)

    df_results.to_csv(
        output_file,
        mode='a',
        header=write_header,
        index=False
    )

    print(f"✅ Batch completed: {len(universities_batch)} records appended")

# ---------- Run in Batches of 50 ----------
batch_size = 50

for i in range(0, len(universities), batch_size):
    batch = universities[i:i + batch_size]
    process_batch(batch)

driver.quit()

print("\n🎉 All done successfully!")









# import pandas as pd
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import re

# # ---------- Read Universities from ODS ----------
# df_unis = pd.read_excel("ebms_uni.ods", engine="odf")

# # Sirf rows 50–100 (index 49 to 99)
# universities = df_unis['university'].tolist()[49:100]

# # ---------- Setup Driver ----------
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.maximize_window()
# wait = WebDriverWait(driver, 10)

# results = []

# for uni in universities:
#     print(f"\nSearching: {uni}")
#     driver.get("https://ror.org/")

#     # ----------- Search Box -----------
#     search_box = wait.until(
#         EC.presence_of_element_located(
#             (By.XPATH, "/html/body/div/section[4]/div/div/div/div[1]/div[2]/form/input")
#         )
#     )
#     search_box.clear()
#     search_box.send_keys(uni)
#     search_box.send_keys(Keys.ENTER)

#     # ----------- Click First Result -----------
#     first_result = wait.until(
#         EC.element_to_be_clickable(
#             (By.XPATH, "/html/body/div[2]/div/div/div/div[2]/div[1]/div/div/div/div/div[2]/div[1]/div[4]")
#         )
#     )
#     first_result.click()

#     # ----------- GRID Extraction -----------
#     try:
#         grid_span = wait.until(
#             EC.presence_of_element_located((By.XPATH, "//span[normalize-space()='GRID']"))
#         )
#         grid_number = driver.execute_script("""
#             let node = arguments[0].nextSibling;
#             while (node) {
#                 if (node.nodeType === 3) {
#                     const text = node.textContent.trim();
#                     const match = text.match(/grid\\.[a-z0-9.]+/i);
#                     if (match) return match[0];
#                 }
#                 node = node.nextSibling;
#             }
#             return null;
#         """, grid_span)

#         if grid_number:
#             grid_id_only = grid_number.split('grid.')[-1]
#             print(f"{uni} → GRID ID: {grid_number}  →  {grid_id_only}")
#         else:
#             page_text = driver.find_element(By.TAG_NAME, "body").text
#             match = re.search(r'grid\.[a-z0-9.]+', page_text, re.IGNORECASE)
#             grid_number = match.group(0) if match else None
#             print(f"{uni} → Fallback se mila: {grid_number}")

#     except Exception as e:
#         grid_number = None
#         print(f"{uni} → Error: {e}")

#     results.append({
#         "university": uni,
#         "grid_number": grid_number
#     })

# # ---------- Save to CSV ----------
# df_results = pd.DataFrame(results)
# df_results.to_csv("grid_numbers_detail_page_updated1.csv", index=False)
# print("\nAll done! Results saved in grid_numbers_detail_page_updated1.csv")

# driver.quit()

