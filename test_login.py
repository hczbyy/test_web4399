#用@pytest.mark.parametrize 设置参数用输入正例，和负例并保存点击登录后截图
import allure
import pytest
from init_edge import main_peak
from read_config import get_account_data
t_uer = []
t_pw = []
all_data = get_account_data()
T_user_data = all_data["valid_user"]#正确的账号密码
F_user_data = all_data["invalid_users"] #错误的账号密码
t_uer.append(T_user_data["username"])
t_pw.append(T_user_data["password"])
t_uer.append(F_user_data["user"])
t_pw.append(F_user_data["pwd"])

case_data = list(zip(t_uer,t_pw))
@pytest.mark.parametrize("username,pwd",case_data)
@allure.feature("登录模式")

def test_login_web(username,pwd):
    ap = main_peak()
    ap.get_web()
    ap.login_web(username=username,password=pwd)
    allure.attach(body=ap.driver.get_screenshot_as_png(),
                  name="登录后截图",
                  attachment_type = allure.attachment_type.PNG)
    print(f"你的账号{username},你的密码{pwd}")

