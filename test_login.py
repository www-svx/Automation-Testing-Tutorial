import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://the-internet.herokuapp.com/login"
VALID_USER = "tomsmith"
VALID_PASS = "SuperSecretPassword!"
WRONG_PASS = "wrongpassword123"


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    dr = webdriver.Chrome(service=service)
    dr.implicitly_wait(5)
    yield dr
    dr.quit()


def test_login_username_benar_password_benar(driver):
    """
    Feature: Login ke Secure Area
    Scenario: Username Benar dan Password Benar
      Given saya membuka halaman login
      When saya mengisi username "tomsmith"
      And saya mengisi password "SuperSecretPassword!"
      And saya klik tombol Login
      Then saya berhasil masuk ke halaman secure area
    """
    # Given
    driver.get(URL)

    # When
    driver.find_element(By.ID, "username").send_keys(VALID_USER)
    driver.find_element(By.ID, "password").send_keys(VALID_PASS)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)

    # Then
    flash_msg = driver.find_element(By.ID, "flash").text
    assert "You logged into a secure area!" in flash_msg
    assert "/secure" in driver.current_url


def test_login_username_benar_password_salah(driver):
    """
    Feature: Login ke Secure Area
    Scenario: Username Benar dan Password Salah
      Given saya membuka halaman login
      When saya mengisi username "tomsmith"
      And saya mengisi password yang salah "wrongpassword123"
      And saya klik tombol Login
      Then saya melihat pesan error invalid credentials
    """
    # Given
    driver.get(URL)

    # When
    driver.find_element(By.ID, "username").send_keys(VALID_USER)
    driver.find_element(By.ID, "password").send_keys(WRONG_PASS)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    time.sleep(2)

    # Then
    flash_msg = driver.find_element(By.ID, "flash").text
    assert "Your password is invalid!" in flash_msg
    assert "/login" in driver.current_url