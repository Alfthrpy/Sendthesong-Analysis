from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv

driver = webdriver.Edge()
driver.maximize_window()
driver.implicitly_wait(20)
hrefLink = []
messages = []

def scrapExcerpt(query):
    driver.get("https://sendthesong.xyz/browse")
    inputBar = WebDriverWait(driver, 5).until(
                    EC.presence_of_element_located((By.TAG_NAME, "input"))
                )
    inputBar.send_keys(query)
    inputBar.send_keys(Keys.ENTER)

    # Tunggu hingga elemen 'div' yang memiliki class kompleks muncul
    divElement = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".grid.grid-cols-1.md\\:grid-cols-2.gap-4.p-4.items-center"))
    )

    # Ambil semua elemen 'a' dalam div tersebut dan tambahkan href-nya ke hrefLink
    all_elements = divElement.find_elements(By.TAG_NAME, 'a')
    for element in all_elements:
        href = element.get_attribute("href")
        print("Href:", href)
        hrefLink.append(href)

def scrapDetail(hrefLink=hrefLink):
    for link in hrefLink:
        driver.get(link)
        
        # Tunggu hingga elemen pesan muncul
        message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".text-4xl.text-slate-500.mt-4.font-beanie"))
        )
        # Tambahkan teks pesan ke dalam list messages
        messages.append(message.text)

def saveToCSV(messages,nameFile):
    # Simpan pesan dalam file CSV
    with open(f"messages_{nameFile}.csv", mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Message"])  # Header
        for msg in messages:
            writer.writerow([msg])

# Panggil fungsi dengan query contoh
scrapExcerpt("abel")
print("Links:", hrefLink)

scrapDetail()
print("Messages:", messages)

# Simpan ke file CSV
saveToCSV(messages,"abel")
print("Messages saved to messages.csv")
