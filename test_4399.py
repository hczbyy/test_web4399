#登录4399，并点开双人游戏，打开指定游戏
import allure
import pytest
from init_edge import main_peak
from read_config import get_account_data
all_data = get_account_data()
T_user_data = all_data["valid_user"]
@pytest.fixture(scope="module")
def test_game_init():
    game =main_peak()
    yield game
    try:
        game.driver.quit()
    except:
        pass

@allure.title("selenium自动化测试4399")
@allure.feature("自动输密码账号登录网页")
def test_login_web(test_game_init):
    test_game_init.get_web()
    current_screen = test_game_init.driver.get_screenshot_as_png()
    allure.attach(body=current_screen,
                  name="登录前截图",
                  attachment_type=allure.attachment_type.PNG
                  )
    test_game_init.login_web(T_user_data["username"],T_user_data["password"]) # 可手动输入账号密码
    allure.attach(body=test_game_init.driver.get_screenshot_as_png(),
                  name="登录后截图",
                  attachment_type=allure.attachment_type.PNG
                  )


@allure.feature("自动打开指定游戏")
def test_click_game(test_game_init):
    test_game_init.play_slbhrsj()
    allure.attach(body=test_game_init.driver.get_screenshot_as_png(),
                  name="打开游戏后截图",
                  attachment_type=allure.attachment_type.PNG
                  )

@allure.feature("测试鼠标悬浮")
def test_hover(test_game_init):
    test_game_init.hover_element()
    allure.attach(body=test_game_init.driver.get_screenshot_as_png(),
                  name="悬浮后截图",
                  attachment_type=allure.attachment_type.PNG
                  )