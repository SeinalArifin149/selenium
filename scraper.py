from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from bs4 import BeautifulSoup


def scraper(url):
    driver = None
    try:
        options = Options()
        options.add_argument('--headless')

        driver = webdriver.Firefox(options=options)
        driver.get(url)

        content = driver.page_source  # ambil sebelum quit

    except Exception as e:
        print("Error:", e)
        return []

    finally:
        if driver:
            driver.quit()

    soup = BeautifulSoup(content, 'html.parser')

    results = []

    # ambil semua artikel
    for article in soup.find_all('a'):
        title_tag = article.find('h2') or article.find('h3')

        if title_tag:
            title = title_tag.get_text(strip=True)
            link = article.get('href')

            if title and link:
                results.append({
                    "title": title,
                    "link": link
                })

    return results