import os
import time
import requests
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

def download_cats_program():
    output_folder = "downloaded_cats"
    os.makedirs(output_folder, exist_ok=True)
    
    target_count = 700
    url = "https://commons.wikimedia.org/w/index.php?search=cats&title=Special%3AMediaSearch&type=image"
    
    # We use a custom header for the actual downloads to be respectful to Wikimedia
    download_headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("networkidle")
        
        image_urls = set()
        print("Scrolling and gathering image links...")
        
        #### HANDLING DYNAMIC LOADING
        # Keep scrolling until we find enough image URLs
        while len(image_urls) < target_count:
            # Scroll down to the bottom of the page
            page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
            
            # Wait a brief moment for the new images to load into the DOM
            page.wait_for_timeout(1500)
            
            # --- FIND AND CLICK THE "LOAD MORE" BUTTON ---
            # Targets the specific class and text provided
            load_more_button = page.locator("button.sdms-load-more:has-text('Load more')")
            
            if load_more_button.is_visible():
                print("Result: Found the 'Load more' button! Clicking it now...")
                load_more_button.click()
                # Give the network an extra moment to fetch the new batch of items
                page.wait_for_timeout(2000) 
            else:
                print("Result: 'Load more' button is not visible on the page right now.")
            # ---------------------------------------------
            
            # Parse the current state of the page
            soup = BeautifulSoup(page.content(), "lxml")
            
            # MediaSearch images generally live inside container divs or standard img tags.
            # We look for the 'src' attribute of the thumbnail images.
            for img in soup.find_all("img"):
                src = img.get("src")
                if src and src.startswith("https://upload.wikimedia.org"):
                    image_urls.add(src)
            
            print(f"Discovered {len(image_urls)} unique images so far...\n")
            
        browser.close()
        
    # Convert set to a list and slice exactly the number you want
    final_urls = list(image_urls)[:target_count]
    print(f"\nGathered {len(final_urls)} links. Starting download...")

    # --- DOWNLOADING THE IMAGES ---
    for index, img_url in enumerate(final_urls, start=1):
        try:
            response = requests.get(img_url, headers=download_headers, timeout=10)
            if response.status_code == 200:
                # Generate a clean filename (e.g., cat_001.jpg)
                file_extension = img_url.split(".")[-1].split("/")[0] # dynamic extension safety
                if len(file_extension) > 4 or not file_extension.isalnum():
                    file_extension = "jpg" # fallback
                    
                file_name = f"cat_{index:03d}.{file_extension}"
                file_path = os.path.join(output_folder, file_name)
                
                with open(file_path, "wb") as f:
                    f.write(response.content)
                
                print(f"[{index}/{target_count}] Downloaded: {file_name}")
                
                # Polite pause to prevent getting IP banned/rate-limited
                time.sleep(2) 
            else:
                print(f"Skipping {img_url}: Status code {response.status_code}")
        except Exception as e:
            print(f"Failed to download image {index}: {e}")

    print(f"\nDone! Checked out your '{output_folder}' directory.")

if __name__ == "__main__":
    download_cats_program()