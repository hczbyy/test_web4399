from selenium.webdriver import Edge
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import random
import time

class main_peak():
    # 定位器
    login_btn = (By.ID, "login_tologin") #登录按钮
    login_way = ((By.XPATH, "//*[contains(text(),'账号密码登录')]")) #登录方式
    input_user = (By.ID, "username")#输账号
    input_pw = (By.ID, "j-password")#输密码
    login_btn1 = (By.ID, "j-login-submit-btn") #点击确认登录
    us_b = (By.XPATH,"//a[@class='acc']")#
    double_man_btn = (By.XPATH,"//a[@href='/special/1.htm']")#双人页面
    game_btn =  (By.XPATH,"//a[@href='/flash/262773.htm']")#对应游戏
    begin_btn = (By.XPATH, "//a[@class='play' and text()='开始游戏']")#点开始
    search_path = (By.XPATH,"//input[@value='搜索小游戏']")
    search_btn = (By.XPATH,"//input[@type='submit']")
    used_game = (By.ID, "showplay1")
    more_btn = (By.CSS_SELECTOR,'a[class="d1"][text="更多"]')
    def __init__(self):
        # 在实例化时自动初始化浏览器
        self.init_edge()

    def init_edge(self):
        edge_opt = EdgeOptions()
        # ========== 核心反爬防检测参数 ==========
        edge_opt.add_argument("--disable-blink-features=AutomationControlled")
        edge_opt.add_experimental_option("excludeSwitches", ["enable-automation"])
        edge_opt.add_experimental_option("useAutomationExtension", False)

        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.default_content_setting_values.password_protect": 2,
            "profile.content_settings.exceptions.password_protect": {
                "https://www.4399.com,*": {"setting": 2}
            }
        }
        edge_opt.add_experimental_option("prefs", prefs)

        # 无痕、窗口固定尺寸
        edge_opt.add_argument("--incognito")
        edge_opt.add_argument("--window-size=1920,1080")
        # 禁用GPU，避免页面渲染空白
        edge_opt.add_argument("--disable-gpu")
        # 完整加载策略
        edge_opt.page_load_strategy = "normal"


        # 随机真实Edge UA
        edge_ua_list = [
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36 Edg/129.0.0.0",
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36 Edg/127.0.0.0"
        ]
        edge_opt.add_argument(f"user-agent={random.choice(edge_ua_list)}")

        # 自动安装驱动
        self.driver = Edge(
            service=EdgeService(EdgeChromiumDriverManager().install()),
            options=edge_opt
        )
        self.wait = WebDriverWait(self.driver, 15)
        self.action = ActionChains(self.driver)

        # CDP注入，隐藏自动化标识
        self.driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
            "source": """
                Object.defineProperty(navigator, 'webdriver', {get: () => undefined});
                Object.defineProperty(navigator, 'plugins', {get: () => [1,2,3,4]});
                Object.defineProperty(navigator, 'languages', {get: () => ['zh-CN', 'zh']});
                delete navigator.webdriver;
                Object.defineProperty(navigator, 'chrome', {get: () => true});
                delete window.cdc_adoQpoasnfa76pfcZLmcfl_Array;
                delete window.cdc_adoQpoasnfa76pfcZLmcfl_Promise;
                delete window.cdc_adoQpoasnfa76pfcZLmcfl_Symbol;
            """
        })


    def get_web(self):
        self.driver.get("https://www.4399.com/")
        self.driver.maximize_window()

    def get_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click_element(self, locator):
        self.get_element(locator).click()

    def send_element(self, locator, text):
        self.get_element(locator).send_keys(text)

    def hover_element(self):
        ele1 =self.get_element(self.used_game)
        ActionChains(self.driver).move_to_element(ele1).perform()
        time.sleep(3)
        self.click_element(self.more_btn)

    #测试用例一自动登录
    def login_web(self, username="", password=""): #输入账号密码

        self.click_element(self.login_btn)  # 点击登录按钮

        # 等待一段时间让弹窗加载
        time.sleep(2)  # 临时，等待弹窗出现
        self.click_element(self.login_way)

        #先寻找当前框看看能不能定位到
        try:
            username_input = self.get_element(self.input_user)
        except:
            # 当前框没有定位到则遍历所有 iframe
            iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
            for iframe in iframes:
                self.driver.switch_to.frame(iframe)
                try:
                    username_input = self.get_element(self.input_user)
                    break
                except:
                    self.driver.switch_to.default_content()
            else:
                raise Exception("未找到账号输入框")

        #  输入账号密码并登录
        username_input.send_keys(username)
        # 密码框和登录按钮通常在同一frame里
        self.send_element(self.input_pw,password)
        self.click_element(self.login_btn1)
        self.driver.switch_to.default_content()



        #打开双人页面里的游戏
    #打开指定游戏
    def play_slbhrsj(self):
        self.click_element(self.double_man_btn)#跳转双人页面，再找到对应游戏
        self.click_element(self.game_btn)
        self.click_element(self.begin_btn)
        time.sleep(1)

    def search_game(self,text):
        self.send_element(self.search_path,text)
        time.sleep(3)
        self.click_element(self.search_btn)

