from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import pandas as pd
import time
import re

driver = webdriver.Chrome()
driver.get("https://fintables.com/yatirim-planlari")
time.sleep(5)

rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")

data = []

for i in range(len(rows)):
    rows = driver.find_elements(By.CSS_SELECTOR, "tbody tr")
    row = rows[i]

    cols = row.find_elements(By.TAG_NAME, "td")

    # 🔹 Şirket kısa adı (AKFYE)
    sirket_kisa = cols[0].text

    # 🔹 Şirket tam adı (img alt)
    img = cols[0].find_element(By.TAG_NAME, "img")
    sirket_uzun = re.sub(r"\s*Logosu$", "", img.get_attribute("alt")).strip()

    yatirim_list = cols[1].text
    etki_list = cols[2].text
    durum = cols[3].text
    son_guncelleme = cols[4].text

    # 🔹 Detay butonuna tıkla
    btn = row.find_element(By.TAG_NAME, "button")
    driver.execute_script("arguments[0].click();", btn)
    time.sleep(2)

    # 🔹 Detay alanı
    detay = driver.find_element(By.CSS_SELECTOR, ".rounded-lg.bg-fill-01.m-4")
    blocks = detay.find_elements(By.CSS_SELECTOR, "div > div")

    yatirim_detay = blocks[1].text
    etki_detay = blocks[3].text
    tamamlanma = blocks[5].text

    # 🔹 Güncellemeler (ilk kayıt)
    updates = driver.find_elements(By.CSS_SELECTOR, ".divide-y > div.p-4")

    if updates:
        first_update = updates[0]
        tarih = first_update.find_element(By.CSS_SELECTOR, ".text-body-sm").text
        aciklama = first_update.find_element(By.CSS_SELECTOR, ".text-body-normal").text
    else:
        tarih = ""
        aciklama = ""

    data.append([
        sirket_kisa,
        sirket_uzun,
        yatirim_list,
        etki_list,
        durum,
        son_guncelleme,
        yatirim_detay,
        etki_detay,
        tamamlanma,
        tarih,
        aciklama
    ])

    # 🔹 popup kapat (ESC)
    ActionChains(driver).send_keys('\ue00c').perform()
    time.sleep(1)

df = pd.DataFrame(data, columns=[
    "Şirket Kısa",
    "Şirket Tam Adı",
    "Yatırım (Liste)",
    "Etki (Liste)",
    "Durum",
    "Son Güncelleme",
    "Yatırım (Detay)",
    "Etki (Detay)",
    "Tamamlanma",
    "İlk Güncelleme Tarih",
    "İlk Güncelleme Metin"
])

df.to_excel("yatirimlar.xlsx", index=False)

driver.quit()