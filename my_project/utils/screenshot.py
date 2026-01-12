from selenium import webdriver
import time
import os

def take_screenshot(driver: webdriver.Chrome, name: str):
    """Save a PNG screenshot to ./screenshots/<name>_<timestamp>.png"""
    timestamp = int(time.time())
    filename = f"{name}_{timestamp}.png"
    path = os.path.join("screenshots", filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    driver.save_screenshot(path)