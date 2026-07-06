本项目为个人练习自动化测试，测试4399网站的登录账号，搜索游戏，点击游戏，悬浮一些标签
python（po框架） + selenium + pytest（设置parametrize参数，登录不同账号和搜索不同例子） + allure
pytest	7.1.2
python	3.10.9
selenium 4.45.0
allure-pytest 2.13.5

read_config.py为账号密码读取文件，作用为读取config里yaml文件从而实现数据代码分离
init_edge.py 里 init_edge（）作用为躲避网站反爬，该项目仅为练习，只测试功能，不能大量爬取和高频率操作
test_4399.py,测试了登录和打开指定游戏《冰火人世界》
test_h.py 测试了按键悬浮
test_login.py 用正确或错误账号密码登录并截图
test_search.py 搜索指定游戏
