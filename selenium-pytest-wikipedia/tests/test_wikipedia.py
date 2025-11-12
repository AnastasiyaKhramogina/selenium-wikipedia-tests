from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_wikipedia_atmosphere_composition(driver):
    driver.get("https://ru.wikipedia.org/")
    wait = WebDriverWait(driver, 20)

    # Search for "Земля"
    search_input = wait.until(EC.presence_of_element_located((By.NAME, "search")))
    search_input.clear()
    search_input.send_keys("Земля")
    search_input.send_keys(Keys.ENTER)

    # If we land on a search results page, open the first result
    try:
        first_result = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ul.mw-search-results li a"))
        )
        first_result.click()
    except Exception:
        pass

    # Ensure article page is loaded
    wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))

    # Helper to click a TOC link by partial text (robust to numbering like "4 Атмосфера")
    def click_toc_partial(text):
        links = driver.find_elements(By.PARTIAL_LINK_TEXT, text)
        if links:
            links[0].click()
            return True
        return False

    # Go to section "Атмосфера"
    if not click_toc_partial("Атмосфера"):
        try:
            atmosphere = driver.find_element(By.ID, "Атмосфера")
            driver.execute_script("arguments[0].scrollIntoView({behavior:'instant', block:'center'});", atmosphere)
        except Exception:
            pass

    # Then subsection "Химический состав атмосферы"
    if not click_toc_partial("Химический состав атмосферы"):
        try:
            sub = driver.find_element(By.ID, "Химический_состав_атмосферы")
            driver.execute_script("arguments[0].scrollIntoView({behavior:'instant', block:'center'});", sub)
        except Exception:
            pass

    # Verify the expected text is present
    body_text = driver.find_element(By.TAG_NAME, "body").text
    assert "20,95 % кислорода" in body_text


def test_wikipedia_no_mars_in_atmosphere(driver):
    driver.get("https://ru.wikipedia.org/")
    wait = WebDriverWait(driver, 20)

    # Search for "Земля"
    search_input = wait.until(EC.presence_of_element_located((By.NAME, "search")))
    search_input.clear()
    search_input.send_keys("Земля")
    search_input.send_keys(Keys.ENTER)

    # If we land on a search results page, open the first result
    try:
        first_result = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "ul.mw-search-results li a"))
        )
        first_result.click()
    except Exception:
        pass

    # Ensure article page is loaded
    wait.until(EC.presence_of_element_located((By.ID, "firstHeading")))

    # Helper to click a TOC link by partial text
    def click_toc_partial(text):
        links = driver.find_elements(By.PARTIAL_LINK_TEXT, text)
        if links:
            links[0].click()
            return True
        return False

    # Go to section "Атмосфера"
    if not click_toc_partial("Атмосфера"):
        try:
            atmosphere = driver.find_element(By.ID, "Атмосфера")
            driver.execute_script("arguments[0].scrollIntoView({behavior:'instant', block:'center'});", atmosphere)
        except Exception:
            pass

    # Then subsection "Химический состав атмосферы"
    if not click_toc_partial("Химический состав атмосферы"):
        try:
            sub = driver.find_element(By.ID, "Химический_состав_атмосферы")
            driver.execute_script("arguments[0].scrollIntoView({behavior:'instant', block:'center'});", sub)
        except Exception:
            pass

    # Collect text only from the subsection content until the next h3 heading
    elems = driver.find_elements(
        By.XPATH,
        "//h3[span[@id='Химический_состав_атмосферы']]/following-sibling::*[preceding-sibling::h3[1][span[@id='Химический_состав_атмосферы']]]",
    )
    section_text = " ".join(e.text for e in elems)

    assert "Марс" not in section_text
