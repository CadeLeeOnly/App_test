import pyotp

def get_google_auth_code(secret_key):
    """
    接收 Google 验证器的纯文本密钥，返回实时的 6 位验证码
    """
    # 消除可能存在的空格并转大写，防止 yaml 配置格式不规范导致报错
    clean_key = secret_key.replace(" ", "").upper()
    totp = pyotp.TOTP(clean_key)
    return totp.now()