from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        # 初始化一个显式等待，最多等 10 秒
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click_element(self, locator):
        element = self.find_element(locator)
        element.click()

    def send_keys(self, locator, text):
        # 第一步：找到元素并点击激活光标
        self.find_element(locator).click()

        # 第二步：重新找一次元素（防止点击后页面重绘），并清空历史缓存数据
        self.find_element(locator).clear()

        # 第三步：再重新找一次元素（防止清空后页面又重绘），最后输入我们要的文本
        self.find_element(locator).send_keys(text)

    def send_keys_without_clear(self, locator, text):
        # 第一步：点击激活
        self.find_element(locator).click()
        # 第二步：重新获取最新鲜的元素，直接硬塞进去，不调用 clear()！
        self.find_element(locator).send_keys(text)