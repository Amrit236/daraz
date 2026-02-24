# from playwright.sync_api import sync_playwright
# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=false)
#     page=browser.new_page()
#     page.goto("http://www.daraz.com.np)

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://www.daraz.com.np")
    page.type("input[name='q']","laptop")
    page.click(".search-box__button--1oH7")
    page.click(".picture-wrapper.jBwCF")
    page.click(".next-number-picker-input-wrap")
    # quantity asgfgh

    page.click(".next-icon.next-icon-add.next-icon-medium")
    # Add to card
    page.click("text=Add to Cart")

    # accepts the alter dialog
    page.once("dialog",lambda dialog:dialog.accept())
    page.locator("text=phone number").click()


    # waits for user input before closing the browser
    input("press enter to a close a browser...")
    print(input("enter any key"))
   
    
    