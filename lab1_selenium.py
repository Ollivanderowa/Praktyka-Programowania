import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
class TestCase(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()  

    def tearDown(self):
        self.driver.close()
class InputTesting(TestCase):
    BLOG_URL=" https://login.pwr.edu.pl/auth/realms/pwr.edu.pl/protocol/cas/login?service=https%3A%2F%2Fweb.usos.pwr.edu.pl%2Fkontroler.php%3F_action%3Dlogowaniecas%2Findex%26callback%3DK7YyNrZS0s%252FOzyspys9JLdIryCiwj09MLsnMz7PNyM9N1c%252FMS0mtULIGAA%253D%253Db80f65481f08dbdb1fd61790c427e6d849efa28b&locale=pl"
    INPUT_NAME="username"
    BUTTON_NAME="clear"
    def test_input_value(self):
        self.driver.get(self.BLOG_URL)
        try:
            login_box = self.driver.find_element(by=By.NAME, value=self.INPUT_NAME)
        except:
            self.fail("Login input not found!")
        login_box.send_keys("your_username")
        inputValue=login_box.get_attribute("value")
        self.assertEqual("your_username", inputValue)
    def test_button_clear(self):
        self.driver.get(self.BLOG_URL)
        try:
            username_box = self.driver.find_element(by=By.NAME, value=self.INPUT_NAME)
            password_box = self.driver.find_element(by=By.NAME, value="password")
            clear_button = self.driver.find_element(by=By.NAME, value=self.BUTTON_NAME)
        except:
            self.fail("Could not find one of the required elements!")
        username_box.send_keys("your_username")
        password_box.send_keys("your_password")
        clear_button.click()
        username_value=username_box.get_attribute("value")
        password_value=password_box.get_attribute("value")
        self.assertEqual("", username_value, "Pole username nie zostało wyczyszczone!")
        self.assertEqual("", password_value, "Pole password nie zostało wyczyszczone!")

if __name__ == "__main__":
    unittest.main()