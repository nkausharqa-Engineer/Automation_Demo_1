class SearchCustomer:
    txtEmail_id = "SearchEmail"
    txtFirstName_id= "SearchFirstName" 
    txtLastName_id = "SearchLastName"
    btnSearchCustomer_id = "search-customers"

    tblSearchResults_xpath = "//div[@id='customers-grid_wrapper']"
    
    table_xpath = "//table[@id='customers-grid']"
    tableRows_xpath = "//tbody/tr[3]"
    tableColumns_xpath = "//div[@class='dt-scroll-head']//th[1]"


    def __init__(self,driver):
        self.driver = driver

    def setEmail(self,email):
        self.driver.find_element_by_id(self.txtEmail_id).clear()
        self.driver.find_element_by_id(self.txtEmail_id).send_keys(email)

    def setFirstName(self,fname):
        self.driver.find_element_by_id(self.txtFirstName_id).clear()
        self.driver.find_element_by_id(self.txtFirstName_id).send_keys(fname)

    def clickSearch(self):
        self.find_element_by_id(self.btnSearchCustomer_id) 

    def getNoOfRows(self):
        return len(self.driver.find_element_by_xpath(self.tableRows_xpath))

    def getNoOfColumns(self):
        return len(self.driver.find_element_by_xpath(self.tableColumns_xpath))   

    def searchCustomerByEmail(self,email):
        flag=False
        for r in range(1,self.getNoOfRows()+1):
            table=self.driver.find_element(self.table_xpath)
            
            emailid=table.find_element_by_xpath("//div[@class='dt-scroll-headInner']//span[@class='dt-column-title'][normalize-space()='Email']").text

            if name=='Email':
                 flag=True
                 break
        return flag


    
    def searchCustomerByName(self,name):
        flag=False
        for r in range(1,self.getNoOfRows()+1):
            table=self.driver.find_element(self.table_xpath)
            
            emailid=table.find_element_by_xpath("//div[@class='dt-scroll-headInner']//span[@class='dt-column-title'][normalize-space()='Name']").text

            if name=='Name':
                 flag=True
                 break
        return flag



        

        
    



       
               


