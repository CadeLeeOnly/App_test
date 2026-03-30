import time

from app_core import MainApp
from login_page import LoginPage


if __name__ == "__main__":
    app = None
    try:
        app = MainApp()
        print("✅ Appium driver 初始化成功，App 已启动！")

        login_page = LoginPage(app.driver)
        test_user = app.config["login"]["username"]
        test_pwd = app.config["login"]["password"]
        test_otp = app.config["login"]["otpkey"]
        login_page.login(test_user, test_pwd, test_otp)

        print("✅ 登录动作执行完毕！")





        input("👀 请观察模拟器，确认完毕后，在这里按回车键退出...")

    except Exception as e:
        print(f"❌ 发生错误: {e}")

        input("👀 请观察模拟器，确认完毕后，在这里按回车键退出...")
    finally:
        if app:
            app.quit_driver()
            print("👋 测试结束，资源已释放。")