import os
import time
import requests
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import link


def make_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    return webdriver.Chrome(options=options)


def download_image(driver, img_element, file_path):
    # беремо src і качаємо картинку через requests з куками браузера
    src = img_element.get_attribute("src")
    cookies = {c['name']: c['value'] for c in driver.get_cookies()}
    base_url = driver.current_url.split('?')[0]
    
    if src.startswith("?"):
        full_url = base_url + src
    else:
        full_url = src

    response = requests.get(full_url, cookies=cookies)
    with open(file_path, 'wb') as f:
        f.write(response.content)


def get_image(save_folder):
    driver = make_driver()
    driver.get(link)
    try:
        img_element = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "pcimg"))
        )
        time.sleep(1)
        file_path = os.path.join(save_folder, "page_1.png")
        download_image(driver, img_element, file_path)
        print("Saved: page_1.png")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        driver.quit()


def scrolling(save_folder):
    driver = make_driver()
    driver.get(link)
    page_num = 2

    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "pcimg"))
        )
        time.sleep(1)
    except Exception as e:
        print(f"Error on load: {e}")
        driver.quit()
        return

    while True:
        try:
            img_element = driver.find_element(By.ID, "pcimg")
            old_src = img_element.get_attribute("src")

            next_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.ID, "DWNavigator1_right1"))
            )
            next_button.click()

            WebDriverWait(driver, 15).until(
                lambda d: d.find_element(By.ID, "pcimg").get_attribute("src") != old_src
            )

            time.sleep(1)

            img_element = driver.find_element(By.ID, "pcimg")
            file_path = os.path.join(save_folder, f"page_{page_num}.png")
            download_image(driver, img_element, file_path)
            print(f"Saved: page_{page_num}.png")
            page_num += 1

        except TimeoutException:
            print("No more pages.")
            break
        except NoSuchElementException:
            print("Element not found, stopping.")
            break

    driver.quit()
