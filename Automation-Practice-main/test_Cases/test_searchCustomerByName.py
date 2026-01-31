import pytest
import time
from selenium import webdriver
from PageObjects.LoginPage import LoginPage
from utilities.readProperties import ReadConfig
from utilities.customLogger import LogGeneration
from utilities import XLUtils


class Test_SearchCustomerByName_005:
    baseURL = ReadConfig.getApplication()  
    username = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()
    logger = LogGeneration.loggeneration()

    def test_searchCustomerByName(self,setup):
        self.logger.info("*******Search Customer By Name_005*******")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        
        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("******Login Successful*****")

        self.logger.info("******Starting search Customer By Email*****")

        self.addcust = AddCustomer(self.driver)
        self.addcust.clickOnCustomerMenu()
        self.addcust.clickOnCustomerMenuItem()
        self.logger.info("*******Searching customer By Name******")

        searchCust = SearchCustomer(self.driver)
        searchCust.setFirstName("Victoria")
        searchCust.setLastName("Terces")
        searchCust.clickSearch()
        time.sleep(5)

        status=searchCust.searchCustomerByName("Victoria Terces")
        assert True==status
        self.logger.info("******SearchCustomerByName_005 Finish*****")
        self.driver.close()




        



