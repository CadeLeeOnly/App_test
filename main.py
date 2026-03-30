import yaml
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, by, value):
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def click_element(self, by, value):
        self.find_element(by, value).click()

    def send_keys_to_element(self, by, value, text):
        self.find_element(by, value).send_keys(text)

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.username_field = (By.ID, "com.example.app:id/username_edit_text") # Replace with actual element ID
        self.password_field = (By.ID, "com.example.app:id/password_edit_text") # Replace with actual element ID
        self.login_button = (By.ID, "com.example.app:id/login_button") # Replace with actual element ID

    def login(self, username, password):
        self.send_keys_to_element(self.username_field[0], self.username_field[1], username)
        self.send_keys_to_element(self.password_field[0], self.password_field[1], password)
        self.click_element(self.login_button[0], self.login_button[1])

class TradePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.trade_button = (By.ID, "com.example.app:id/trade_button") # Replace with actual element ID
        self.buy_button = (By.ID, "com.example.app:id/buy_button") # Replace with actual element ID
        self.sell_button = (By.ID, "com.example.app:id/sell_button") # Replace with actual element ID
        self.stock_input = (By.ID, "com.example.app:id/stock_input") # Replace with actual element ID
        self.amount_input = (By.ID, "com.example.app:id/amount_input") # Replace with actual element ID
        self.confirm_button = (By.ID, "com.example.app:id/confirm_button") # Replace with actual element ID

    def navigate_to_trade_page(self):
        self.click_element(self.trade_button[0], self.trade_button[1])

    def perform_buy(self, stock_code, amount):
        self.click_element(self.buy_button[0], self.buy_button[1])
        self.send_keys_to_element(self.stock_input[0], self.stock_input[1], stock_code)
        self.send_keys_to_element(self.amount_input[0], self.amount_input[1], str(amount))
        self.click_element(self.confirm_button[0], self.confirm_button[1])

    def perform_sell(self, stock_code, amount):
        self.click_element(self.sell_button[0], self.sell_button[1])
        self.send_keys_to_element(self.stock_input[0], self.stock_input[1], stock_code)
        self.send_keys_to_element(self.amount_input[0], self.amount_input[1], str(amount))
        self.click_element(self.confirm_button[0], self.confirm_button[1])

class MainApp:
    def __init__(self, config_path="config.yaml"):
        self.config = self._load_config(config_path)
        self.driver = self._initialize_driver()
        self.login_page = LoginPage(self.driver)
        self.trade_page = TradePage(self.driver)

    def _load_config(self, config_path):
        with open(config_path, "r") as file:
            return yaml.safe_load(file)

    def _initialize_driver(self):
        desired_caps = {
            "platformName": self.config["appium"]["platformName"],
            "platformVersion": self.config["appium"]["platformVersion"],
            "deviceName": self.config["appium"]["deviceName"],
            "appPackage": self.config["app"]["appPackage"],
            "appActivity": self.config["app"]["appActivity"],
            "noReset": self.config["app"]["noReset"]
        }
        driver = webdriver.Remote(self.config["appium"]["server"], desired_caps)
        return driver

    def login(self):
        username = self.config["login"]["username"]
        password = self.config["login"]["password"]
        self.login_page.login(username, password)
        print("Login successful!")

    def perform_trade(self, stock_code, amount, trade_type="buy"):
        self.trade_page.navigate_to_trade_page()
        if trade_type == "buy":
            self.trade_page.perform_buy(stock_code, amount)
            print(f"Performed buy for {amount} shares of {stock_code}")
        elif trade_type == "sell":
            self.trade_page.perform_sell(stock_code, amount)
            print(f"Performed sell for {amount} shares of {stock_code}")
        else:
            print("Invalid trade type. Use 'buy' or 'sell'.")

    def quit_driver(self):
        if self.driver:
            self.driver.quit()
            print("Driver quit.")

if __name__ == "__main__":
    app = MainApp()
    try:
        app.login()
        # Example trade operations
        # app.perform_trade("000001", 100, "buy")
        # app.perform_trade("000002", 50, "sell")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        app.quit_driver()
