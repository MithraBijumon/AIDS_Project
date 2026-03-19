from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import pandas as pd
import time
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://google.com")

# Open first page
driver.get("https://campus.placements.iitb.ac.in/blog/internship/?paged=1")

print("Log in using SSO, then press ENTER here...")
input()

data = []

for page in range(1, 181):

    print("Scraping page", page)

    driver.get(f"https://campus.placements.iitb.ac.in/blog/internship/?paged={page}")

    time.sleep(0.3)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    posts = soup.find_all("article")

    # stop when no posts found
    if not posts:
        print("No more pages found.")
        break

    for post in posts:

        title = post.find("h2").text.strip()
        company = title.split("[")[0].strip()

        tables = post.find_all("table")

        for table in tables:

            rows = table.find_all("tr")

            for row in rows[1:]:

                cols = row.find_all("td")

                if len(cols) >= 2:

                    roll = cols[0].text.strip()
                    name = cols[1].text.strip()

                    data.append({
                        "Company": company,
                        "Roll": roll,
                        "Name": name
                    })

df = pd.DataFrame(data)

df.to_csv("internship_shortlists.csv", index=False)

driver.quit()

print("Done!")