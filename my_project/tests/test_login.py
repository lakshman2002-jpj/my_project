import pytest
from locators.login_locators import LoginLocators
from utils.screenshot import take_screenshot
from selenium.webdriver.common.by import By
import os
import time

@pytest.mark.usefixtures("my_chrome_driver")
class TestLogin:

    # 1️ Invalid username – correct password
    
    def test_invalid_username(self):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys("wrong_user")
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys("Password123")
        self.driver.find_element(*LoginLocators.LOGIN_BTN).click()

        self.driver.implicitly_wait(10)
        error_elem = self.driver.find_element(*LoginLocators.INVALID_MESG)
        self.driver.execute_script("arguments[0].scrollIntoView();", error_elem)

        assert error_elem.text == "Your username is invalid!", "Test case Failed"
        print("Invalid_Username!")
        take_screenshot(self.driver, "Invalid_Username")

    # 2️ Valid username – invalid password
    def test_invalid_password(self):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys("student")
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys("Password")
        self.driver.find_element(*LoginLocators.LOGIN_BTN).click()

        self.driver.implicitly_wait(10)
        error_elem = self.driver.find_element(*LoginLocators.INVALID_MESG)
        self.driver.execute_script("arguments[0].scrollIntoView();", error_elem)

        assert error_elem.text == "Your password is invalid!", "Test case Failed"
        print(error_elem.text)
        take_screenshot(self.driver, "Invalid_Password")

    # 3️ Both username and password invalid
    def test_invalid_credentials(self):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys("wrong_user")
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys("wrong_pass")
        self.driver.find_element(*LoginLocators.LOGIN_BTN).click()

        self.driver.implicitly_wait(10)
        error_elem = self.driver.find_element(*LoginLocators.INVALID_MESG)
        self.driver.execute_script("arguments[0].scrollIntoView();", error_elem)

        assert error_elem.text == "Your username is invalid!", "Test case Failed"
        print(error_elem.text)
        take_screenshot(self.driver, "Invalid_Credentials")

    # 4️ Both username and password blank
    def test_blank_credentials(self):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys(" ")
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys(" ")
        self.driver.find_element(*LoginLocators.LOGIN_BTN).click()

        self.driver.implicitly_wait(10)
        error_elem = self.driver.find_element(*LoginLocators.INVALID_MESG)
        self.driver.execute_script("arguments[0].scrollIntoView();", error_elem)

        assert error_elem.text == "Your username is invalid!", "Test case Failed"
        print(error_elem.text)
        take_screenshot(self.driver, "blank_Credentials")

    # 5️ Valid credentials – successful login
    def test_successful_login(self):
        self.driver.find_element(*LoginLocators.USERNAME).send_keys("student")
        self.driver.find_element(*LoginLocators.PASSWORD).send_keys("Password123")
        self.driver.find_element(*LoginLocators.LOGIN_BTN).click()

        self.driver.implicitly_wait(10)
        welcome_msg = self.driver.find_element(By.CLASS_NAME, "post-title")
        self.driver.execute_script("arguments[0].scrollIntoView();", welcome_msg)

        assert "Logged In Successfully" in welcome_msg.text
        print(welcome_msg.text)
        take_screenshot(self.driver, "Successful_Login")
      

    def test_file_download_json(self):
        # go straight to the page that lists the files
        self.driver.get("https://the-internet.herokuapp.com/download")
        self.driver.implicitly_wait(3)

        # click the link that downloads example.json
        self.driver.find_element(*LoginLocators.DOWNLOAD_FILE_JSON).click()

        # give the browser a moment to finish the download
        time.sleep(3)                     # increase if the download is slow

        # expected location of the file
        download_path = os.path.join(os.getcwd(), "downloads", "example.json")

        # screenshot for the report
        take_screenshot(self.driver, "File_Download_JSON_Successful")

        # verify the file exists
        assert os.path.exists(download_path), "example.json was not downloaded"


    def test_file_download_gemini(self):
        self.driver.get("https://the-internet.herokuapp.com/download")
        self.driver.implicitly_wait(3)

        self.driver.find_element(*LoginLocators.DOWNLOAD_FILE).click()

        time.sleep(3)                     # wait for download

        download_path = os.path.join(os.getcwd(), "downloads", "Gemini.png")

        take_screenshot(self.driver, "File_Download_Gemini_Successful")

        assert os.path.exists(download_path), "Gemini.png was not downloaded"    

    def test_file_upload(self):
        self.driver.get("https://the-internet.herokuapp.com")
        self.driver.implicitly_wait(3)
        self.driver.find_element(*LoginLocators.UPLOAD_FILE).click()
        self.driver.implicitly_wait(3)

        # Build the absolute path to the file you want to upload
        upload_path = os.path.join(os.getcwd(), "uploadfiles", "Gemini.png")

        # Choose the file
        self.driver.find_element(*LoginLocators.CHOOSE_FILE).send_keys(upload_path)

        # Click the upload button
        self.driver.find_element(*LoginLocators.UPLOAD_BUTTON).click()

        # Give the page a moment to show the success message
        time.sleep(2)

       # Grab the success text
        success_elem = self.driver.find_element(*LoginLocators.UPLOAD_SUCCESSE)
        success_msg = success_elem.text

        # Screenshot for the report
        take_screenshot(self.driver, "File_uploaded_Successful")

        # Verify the message
        assert success_msg == "File Uploaded!", "File Uploaded Failed"


    def test_scrolle_file(self):
        # go straight to the page that lists the files
        self.driver.get("https://the-internet.herokuapp.com")
        
        self.driver.implicitly_wait(5)
        self.driver.find_element(*LoginLocators.DOWNLOAD).click()
        self.driver.implicitly_wait(5)

        welcome_msg = self.driver.find_element(By.LINK_TEXT, "valid_image.gif")
        self.driver.execute_script("arguments[0].scrollIntoView();", welcome_msg)
        # scroll down by 200 px (you can change the number to any pixel value)
        #self.driver.execute_script("window.scrollBy(0, 200);")

        # or scroll to an absolute position, e.g., 500 px from the top
        #self.driver.execute_script("window.scrollTo(200, 500);")
        
        self.driver.implicitly_wait(3)

        take_screenshot(self.driver, "scrolle_successfuly")
            

