import pytest
from selenium import webdriver
from PageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGeneration
from utilities import XLUtils
import time

class Test_SearchCustomerByEmail_004:
    baseURL = ReadConfig.getApplication()  
    username = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()
    logger = LogGeneration.loggeneration()

    def test_searchCustomerByEmail(self,setup):
        self.logger.info("*******Search Customer By Email_004*******")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        
        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("******Login Successful*****")

        self.logger.info("******Starting search customer By Email*****")

        self.addcust = AddCustomer(self.driver)
        self.addcust.clickOnCustomerMenu()
        self.addcust.clickOnCustomerMenuItem()
        self.logger.info("*******Searching customer By emailID******")

        searchCust = SearchCustomer(self.driver)
        searchCust.setEmail("james_pan@nopCommerce.com")
        searchCust.clickSearch()
        time.sleep(5)

        status=searchCust.searchCustomerByEmail("james_pan@nopCommerce.com")
        assert True==status
        self.logger.info("******SearchCustomerByEmail_004 Finish*****")
        self.driver.close()



