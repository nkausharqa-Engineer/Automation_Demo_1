import pytest
import time
from PageObjects.LoginPage import LoginPage
from PageObjects.AddCustomerPage import AddCustomer
from utilities.customLogger import LogGeneration
import string
import random


class Test_003_AddCustomer:
    baseURL = ReadConfig.getApplication()
    username = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()
    logger = LogGeneration.loggeneration()


    def Test_AddCustomer(self,setup):
        self.logger.info("******Test_003_AddCustomer******")
        self.driver=setup
        self.driver.get(self.baseURL)
        self.driver.maximize_window()

        self.lp = LoginPage(self.driver)
        self.lp.setUserName(self.username)
        self.lp.setPassword(self.password)
        self.lp.clickLogin()
        self.logger.info("******Login successful*****")

        self.logger.info("*******Starting Add Customer Test******")
       
        self.addcust = AddCustomer(self.driver)   #Object
        self.addcust.clickOnCustomerMenu()
        self.addcust.clickOnCustomerMenuItem()


        self.addcust.clickOnAddnew()

        self.logger.info("******Providing customer info*****")

        self.email = random_generator() + "@gmail.com"
        self.addcust.setEmail(self.email)
        self.addcust.setPassword("test123")
        self.addcust.setCustomerRoles("Guests")
        self.addcust.setManagerOfVendor("Vendor 2")
        self.addcust.setGender("Male")
        self.addcust.setFirstName("N")
        self.addcust.setLastName("K")
        self.addcust.setCOmpanyName("BusyQA")
        self.addcust.setAdminComment("This is for Testing..........")
        self.addcust.clickOnSave()

        self.logger.info("*******Saving Customer Info*******")

        self.logger.info("*******Add Customer validating Started******")

        self.msg = self.driver.find_element_by_tag_name("body").text

        print(self.msg)
        if 'customer has been added successfully.' in self.msg:
            assert True==True
            self.logger.error("*******Add Customer Test Passed*******")
        else:
            self.driver.save_screenshot(".\\Screenshots\\" + "test_addCustomer_scr.png")       #screenshot
            assert True==False


        self.addcust.close()
        self.logger.info("******Ending Home Page Title Test*****")

    def random_generator(size=10,chars=string.ascii_lowercase + string.digits):
        return ''.join(random.choice(chars) for x in range(size))    


        









