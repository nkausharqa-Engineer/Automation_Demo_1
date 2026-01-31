import pytest
from selenium import webdriver
from PageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGeneration
from utilities import XLUtils
import time



# class Test_001_Login:
#     baseURL = ReadConfig.getApplication()  
#     username = ReadConfig.getUseremail()
#     password = ReadConfig.getPassword()
    
#     logger = LogGeneration.loggeneration()

#     def test_homePageTitle(self,setup):
        
#         self.logger.info("*********Test_001_Login*********")
#         self.logger.info("*********Verifying Homepage Title*********")
#         self.driver = setup
#         self.driver.get(self.baseURL)
#         act_title = self.driver.title
    
#         if act_title == "nopCommerce demo store. Login":
#             assert True
#             self.driver.close()
#             self.logger.info("*********Homepage Title test is Pass*********")
            
#         else:
#             self.driver.save_screenshot(".\\Screenshots\\"+"test_homePageTitle.png")
#             self.driver.close()
#             self.logger.info("*********Homepage Title test is Failed*********")
#             assert False

#     def test_Login(self,setup):
#         self.logger.info("*********Verifying Login test*********")
#         self.driver = setup
#         self.driver.get(self.baseURL)
#         self.lp = LoginPage(self.driver)
#         self.lp.setUserName(self.username)
#         self.lp.setPassword(self.password)
#         self.lp.clickLogin()
#         act_title = self.driver.title

#         if act_title == "Dashboard / nopCommerce administration":
#             assert True
#             self.driver.close()
#             self.logger.info("*********Login test is Pass*********")
#         else:
#             self.driver.save_screenshot(".\\Screenshots\\"+"test_Login.png")
#             self.driver.close()
#             self.logger.info("*********Login test is Failed*********")
#             assert False    

'''        
class Test_002_DDT_Login:
    baseURL = ReadConfig.getApplication()  
    path=".//TestData/LoginData.xlsx"
    
    logger = LogGeneration.loggeneration()

    def test_Login_ddt(self,setup):
        self.logger.info("***********Test_002_DDT_Login************")
        self.logger.info("*********Verifying Login DDT test*********")
        self.driver = setup
        self.driver.get(self.baseURL)
        self.lp = LoginPage(self.driver)

        self.rows=XLUtils.getRowCount(self.path,'Sheet1')
        print("Number of row in a excel:", self.rows)

        lst_status=[]       # Empty list variable

        for r in range(2,self.rows+1):
            self.user=XLUtils.readData(self.path,'Sheet1',r,1)
            self.password=XLUtils.readData(self.path,'Sheet1',r,2)
            self.expected=XLUtils.readData(self.path,'Sheet1',r,3)

            self.lp.setUserName(self.user)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(25)

            act_title=self.driver.title
            exp_title="Dashboard / nopCommerce administration"


            if act_title==exp_title:
                if self.exp=="Pass":
                    self.logger.info("******Pass****")
                    self.lp.clickLogout()
                    lst_status.append("Pass")

                elif self.exp=="Fail":
                    self.logger.info("******Fail****")
                    self.lp.clickLogout()
                    lst_status.append("Pass")

                elif act_title!=exp_title:
                    if self.exp=="Pass":
                        self.logger.info("****Failed****")
                        lst_status.append("Fail")
                    elif self.exp=="Fail":
                        self.logger.info("****Passed****")
                        lst_status.append("Pass")
                    

        if "Fail" not in lst_status:
            self.logger.info("******Login DDT test Passed******")
            self.driver.close()
            assert False
        
        else:
            self.logger.info("******Login DDT test failed*****")
            self.driver.close()
            assert False

            self.logger.info("*******End of Login DDT Test******")
            self.logger.info("*******Completed TC_LoginDDT_002******") 
        
'''


class Test_002_DDT_Login:
    baseURL = ReadConfig.getApplication()
    path = ".//TestData/LoginData.xlsx"

    logger = LogGeneration.loggeneration()

    def test_Login_ddt(self, driver):
        self.logger.info("***********Test_002_DDT_Login************")
        self.logger.info("*********Verifying Login DDT test*********")

        self.driver = driver
        self.driver.get(self.baseURL)
        self.lp = LoginPage(self.driver)
        time.sleep(5)

        self.rows = XLUtils.getRowCount(self.path, 'Sheet1')
        print("Number of rows in excel:", self.rows)

        lst_status = []

        for r in range(2, self.rows + 1):
            self.user = XLUtils.readData(self.path, 'Sheet1', r, 1)
            self.password = XLUtils.readData(self.path, 'Sheet1', r, 2)
            self.expected = XLUtils.readData(self.path, 'Sheet1', r, 3)

            self.lp.setUserName(self.user)
            self.lp.setPassword(self.password)
            self.lp.clickLogin()
            time.sleep(25)

            act_title = self.driver.title
            exp_title = "Dashboard / nopCommerce administration"

            if act_title == exp_title:
                if self.expected == "Pass":
                    self.lp.clickLogout()
                    lst_status.append("Pass")
                elif self.expected == "Fail":
                    self.lp.clickLogout()
                    lst_status.append("Fail")
            else:
                if self.expected == "Pass":
                    lst_status.append("Fail")
                elif self.expected == "Fail":
                    lst_status.append("Pass")

        if "Fail" not in lst_status:
            self.logger.info("******Login DDT test Passed******")
            assert True
        else:
            self.logger.info("******Login DDT test Failed******")
            assert False
