import allure
import pytest
from init_edge import main_peak
game_list = ["烽火枪战","造梦西游三","植物大战僵尸"]

@pytest.mark.parametrize("game_name",game_list)

@allure.feature("搜索进行中")
def test_game_search(game_name):
    game = main_peak()
    game.get_web()
    allure.attach(body=game.driver.get_screenshot_as_png(),
                  name="登录后页面",
                  attachment_type=allure.attachment_type.PNG
                  )
    game.search_game(game_name)
    allure.attach(body=game.driver.get_screenshot_as_png(),
                  name=f"搜索{game_name}后页面",
                  attachment_type=allure.attachment_type.PNG
                  )