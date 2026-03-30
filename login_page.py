import time
from appium.webdriver.common.appiumby import AppiumBy
from base_page import BasePage
from otp_helper import get_google_auth_code


class LoginPage(BasePage):

    LOGIN_BUTTON = (AppiumBy.XPATH, '//android.view.View[@content-desc="登录"]')
    USERNAME_INPUT = (AppiumBy.XPATH, '//android.widget.EditText')
    PASSWORD_INPUT = (AppiumBy.XPATH, '(//android.widget.EditText)')
    LOGIN_NEXT_BUTTON = (AppiumBy.XPATH, '//android.view.View[@content-desc="下一步"]')
    LOGIN_ENDING_BUTTON= (AppiumBy.XPATH, '//android.view.View[@content-desc="登录"]')
    OTP_INPUT = (AppiumBy.XPATH, '//android.widget.EditText')


    # 2. 页面动作：执行具体的业务操作
    def login(self, username, password, otpkey):

        print("👉 点击初始页面的登录按钮")
        self.click_element(self.LOGIN_BUTTON)

        time.sleep(2)

        print(f"👉 正在输入账号: {username}")
        self.send_keys(self.USERNAME_INPUT, username)

        print(f"👉 正在点击下一步")
        self.click_element(self.LOGIN_NEXT_BUTTON)

        time.sleep(2)

        print(f"👉 正在输入密码: {password}")
        self.send_keys(self.PASSWORD_INPUT, password)

        print("👉 正在点击最后的登录")
        self.click_element(self.LOGIN_ENDING_BUTTON)

        print("⏳ 等待页面彻底切换...")
        time.sleep(3)

        print("⚙️ 正在通过密钥动态计算 Google 验证码...")
        current_code = get_google_auth_code(otpkey)
        print(f"✅ 计算成功！当前实时验证码为: {current_code}")

        print("👉 正在输入otp验证码...")
        self.send_keys_without_clear(self.OTP_INPUT, current_code)