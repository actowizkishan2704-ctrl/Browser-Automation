from playwright.sync_api import sync_playwright
import time
from rich import print

def handle_response(response):
  if response.status == 200:
    if "hotels/list?" in response.url:
      print(response.url)
      # print(response.text())
    if "fetchHotelList" in response.url:
      print(response.url)
      print(response.json())

with sync_playwright() as p:
    browser=p.chromium.launch(headless=False,slow_mo=1000)
    page=browser.new_page()
    page.goto("https://in.trip.com/")
    page.get_by_role("textbox",name="where to?").type("Mumbai",delay=300)
    page.keyboard.press("Enter")
    page.keyboard.press("Enter")
    page.locator("//div[@class='IY9SIEXd0vtkh3kfDCcf']").click(button="left")
    page.locator("//div[@class='c-calendar-month']").nth(0).locator("//td//span[@class='day' and text()='14']").click(button="left")
    page.locator("//div[@class='c-calendar-month']").nth(1).locator("//td//span[@class='day' and text()='9']").click(button="left")
    page.keyboard.press("Enter")
    page.locator("//div[@class='Pc63Ptvp_pxmiHwDEpx8']").click(button="left")
    page.locator("//div[@class='Gk8NmIJnP8Bg7Q3UeOG_']//i[@class='hotel_desktop_trip- ic ic-plusline ic_plusline FH7qx3D14vt4UEEaMvFX']").click(button='left', click_count=0)
    page.locator("//div[@class='GZ0GQjQ9BvJ0MtIjBzyQ']//i[@class='hotel_desktop_trip- ic ic-plusline ic_plusline FH7qx3D14vt4UEEaMvFX']").click(button='left', click_count=9)
    page.get_by_role("button",name="Done").click(button="left")
    page.keyboard.press("Enter")
    page.on("response",handle_response)
    page.get_by_role("button",name="Search").nth(1).click(button="left")
    # page.locator("//div[@class='hotel-title']//a/@href")
    
    
    
    browser.close()
    # page.locator("//span[@class='tripui-online-btn-content-children' and text()='Search']").click(button="left")
    # time.sleep(2)

    # # next page content
    # hotel_content = page.content()
    # with open("hotel_data.html", 'w', encoding='utf-8') as f:
    #   f.write(hotel_content)

    # first_page_url = []

    # urls = page.locator("//div[@class='hotel-list']//div[@class='hotel-title']/a").all()

    # for url in urls:
    #   first_page_url.append("https://in.trip.com" + url.get_attribute("href"))

    # print(len(first_page_url))

    # # urls = page.locator("//div[@class='hotel-list']//div[@class='hotel-title']/a").nth(-1).scroll_into_view_if_needed()

    # for i in range(1):
    #   print("page", i)
    #   page.on("response", handle_response)
    #   page.keyboard.press("End")
    #   print("waiting time .......")
    #   time.sleep(5)
    #   print("wating time close.....")

    # time.sleep(60)
    # browser.close()