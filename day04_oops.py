from idlelib.debugger_r import close_subprocess_debugger


class Basetest:
    total_tests=0

    def __init__(self, test_id, test_name, status):
        self.test_id = test_id
        self.test_name = test_name
        self.status = None

    def execute(self,test_result):
        self.status = test_result
    def display(self):
        print(self.test_id, '-',self.test_name,'-', self.status)
test_input = [["TC01","Login Test","Pass" ],["TC02","Logout Test","Fail" ],["TC03","Product Search","Pass" ]]
for data in test_input:
    test = Basetest(*data)
    test.execute(data[-1])
    test.display()
    Basetest.total_tests+=1
print(Basetest.total_tests)



#program 2
class BrowserConfig:
    environment = "QA"
    __timeout = 10
    def __init__(self,browser, timeout):
        self.browser = browser
        self.timeout = timeout
    def get_timeout(self):
        return self.__timeout
    def set_timeout(self):
        if self.timeout > 0:
            self.__timeout = self.timeout
    @classmethod
    def update_environment(cls,environment):
        cls.environment = environment

input_list = [{"browser":"chrome","timeout":100},{"browser":"firefox","timeout":-1}]
for data in input_list:
    browser_obj = BrowserConfig(browser=data["browser"], timeout=data["timeout"])
    browser_obj.set_timeout()
    print(browser_obj.get_timeout())
    browser_obj.update_environment("QAOPS")
    print(browser_obj.environment)