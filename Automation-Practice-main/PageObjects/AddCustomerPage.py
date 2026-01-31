import time
from selenium.webdriver.support.ui import Select


class AddCustomer:

    lnkCustomers_menu_xpath = "//a[@href='#']//p[contains(text(),'Customers')]"
    lnkCustomers_menuitem_xpath = "//a[@href='/Admin/Customer/List']//p[contains(text(),'Customers')]"
    
    btn_Addnew_xpath = "//a[normalize-space()='Add new']"
    
    textEmail_xpath =  "//input[@id='Email']"
    txtPassword_xpath = "//input[@id='Password']"
    
    
    txtFirstName_xpath = "//input[@id='FirstName']"
    txtLastName_xpath = "//input[@id='LastName']"
    
    txtCustomerRoles_xpath = "//ul[@class='select2-selection__rendered']"
    lstitemAdministrators_xpath = "//li[contains((text),'Administrators')]"
    lstitemRegistered_xpath = "//li[contains((text),'Registered')]"
    lstitemGuests_xpath = "//li[contains((text),'Guests')]"
    lstitemVendors_xpath = "//li[contains((text),'Vendors')]"

    drpManagerOfVendor_xpath = "//span[@id='select2-VendorId-container']"

    rdMaleGender_id = 'Gender_Male'
    rdFemaleGender_id = 'Gender_Female'

    txtCompanyName_xpath = "//input[@id='Company']"
    txtAdminComment_xpath = "//textarea[@id='AdminComment']"
    
    btnSave_xpath = "//button[@name='save']"

    def __init__(self,driver):
        self.driver = driver

    def clickOnCustomerMenu(self):
        self.driver.find_element_by_xpath(lnkCustomers_menu_xpath).click()

    def clickOnCustomerMenuItem(self):
        self.driver.find_element_by_xpath(lnkCustomers_menuitem_xpath).click()

    def clickOnAddnew(self):
        self.driver.find_element_by_xpath(self.btn_Addnew_xpath).click()

    def setEmail(self):
        self.find_element_by_xpath(self.textEmail_xpath).send_keys(email)

    def setPassword(self):
        self.find_element_by_xpath(self. txtPassword_xpath).send_keys(password)                  

    def setCustomerRoles(self,role):
        self.driver.find_element_by_xpath(self.txtCustomerRoles_xpath).click()
        time.sleep(3)
        if role=='Registered':
            self.listitem = self.driver.find_element_by_xpath(self.lstitemRegistered_xpath)
        elif role=='Administrators':
            self.listitem = self.driver.find_element_by_xpath(self.lstitemAdministrators_xpath)
        elif role=='Guests':
            # Here user can be Registered or Guest, only one

            time.sleep(3)
            self.driver.find_element_by_xpath("//span[@role='presentation'][normalize-space()='×']").click()
            self.listitem = self.driver.find_element_by_xpath(self.lstitemGuests_xpath)
        elif role=='Registered':
            self.listitem = self.driver.find_element_by_xpath(self.lstitemRegistered_xpath)
        
        elif role=='Vendors':
            self.listitem = self.driver.find_element_by_xpath(self.lstitemVendors_xpath)

        else:
            self.listitem = self.driver.find_element_by_xpath(self.lstitemGuests_xpath)


    def setGender(self,gender):
        if gender=='male':
            self.driver.find_element_by_id(self.rdMaleGender_id).click()

        elif gender=='Female':
            self.driver.find_element_by_id(self.rdFemaleGender_id).click()

        else:
            self.driver.find_element_by_id(self.rdMaleGender_id).click()
            time.sleep(3)
            self.driver.execute_script("arguments[0].click();",self.listitem)


    def setFirstName(self,fname):
        self.driver.find_element_by_xpath(self.txtFirstName_xpath).send_keys(fname)

    def setLastName(self,lname):
        self.driver.find_element_by_xpath(self.txtLastName_xpath).send_keys(lname)

    def setCOmpanyName(self,comname):
        self.driver.find_element_by_xpath(self.txtCompanyName_xpath).send_keys(comname)

    def setAdminComment(self,comment):
        self.driver.find_element_by_xpath(self. txtAdminComment_xpath).send_keys(comment)

    def clickOnSave(self):
        self.driver.find_element_by_xpath(self.btnSave_xpath).click()    

    def setManagerOfVendor(self,value):
        drp = Select(self.driver.find_element_by_xpath(self.drpManagerOfVendor_xpath))
        drp.select_by_visible_text(value)

    
