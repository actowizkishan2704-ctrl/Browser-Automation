from playwright.sync_api import sync_playwright
import time
from parsel import Selector
from rich import print



with sync_playwright() as p:
    browser=p.chromium.launch_persistent_context("booking_details",slow_mo=300,headless=False)
    page=browser.pages[0]
    page.goto("https://www.zomato.com/ahmedabad/restaurants")
    page.get_by_placeholder("Search for restaurant, cuisine or a dish").click()
    page.get_by_placeholder("Search for restaurant, cuisine or a dish").type("nook by grace",delay=200)
    time.sleep(1)
    page.keyboard.press("ArrowDown")
    page.keyboard.press("Enter")
    
    page.get_by_role("button",name="Book a table").click()
    page.get_by_text("Today").nth(1).click()
    page.get_by_text("Sat, 04 Jul", exact=True).click()
    page.get_by_text("1 guest").click()  
    page.get_by_text("2 guests",exact=True).click()  
    page.get_by_text("Lunch").click()
    page.get_by_text("Dinner").click()
    page.get_by_text("8:45 PM").click()
    page.locator("//div[@class='sc-bFADNz eseAyo']").nth(0).click()
    page.get_by_text("Proceed to cart").click()
    page.get_by_text("Proceed to payment").click()    
    page.locator("//span[@class='sc-1kx5g6g-2 jetOJt']").click()
    time.sleep(5)
    browser.close()
    
    
    