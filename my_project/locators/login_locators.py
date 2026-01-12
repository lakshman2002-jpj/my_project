from selenium.webdriver.common.by import By

class LoginLocators:
    USERNAME   = (By.ID, "username")
    PASSWORD   = (By.ID, "password")
    LOGIN_BTN  = (By.ID, "submit")
    # The error message on this page has the class “show” – adjust if it changes
    INVALID_MESG = (By.CSS_SELECTOR, ".show")
    DOWNLOAD =(By.LINK_TEXT,"File Download")

    DOWNLOAD_FILE_JSON = (By.LINK_TEXT, "example.json")
    DOWNLOAD_FILE = (By.LINK_TEXT, "Gemini.png")


    UPLOAD_FILE      = (By.LINK_TEXT, "File Upload")
    CHOOSE_FILE      = (By.ID, "file-upload")
    UPLOAD_BUTTON    = (By.ID, "file-submit")
    UPLOAD_SUCCESSE =(By.TAG_NAME,"h3")   