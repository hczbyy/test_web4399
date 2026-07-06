#练习悬浮
import allure
import pytest
from init_edge import main_peak

@allure.feature("测试鼠标悬浮")
def test_hover():
    ap = main_peak()
    ap.get_web()
    ap.hover_element()
    allure.attach(body=ap.driver.get_screenshot_as_png(),
                  name="悬浮后截图",
                  attachment_type=allure.attachment_type.PNG
                  )