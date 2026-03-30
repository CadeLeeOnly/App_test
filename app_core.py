import yaml
from appium import webdriver
from appium.options.common.base import AppiumOptions

class MainApp:
    def __init__(self, config_path="config.yaml"):
        self.config = self._load_config(config_path)
        self.driver = self._initialize_driver()

    def _load_config(self, config_path):
        with open(config_path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    def _initialize_driver(self):
        options = AppiumOptions()
        desired_caps = {
            "platformName": self.config["appium"]["platformName"],
            "platformVersion": str(self.config["appium"]["platformVersion"]),
            "deviceName": self.config["appium"]["deviceName"],
            "appPackage": self.config["app"]["appPackage"],
            "appActivity": self.config["app"]["appActivity"],
            "noReset": self.config["app"]["noReset"]
        }
        options.load_capabilities(desired_caps)
        driver = webdriver.Remote(self.config["appium"]["server"], options=options)
        return driver

    def quit_driver(self):
        if hasattr(self, 'driver') and self.driver:
            self.driver.quit()
            print("Driver quit.")