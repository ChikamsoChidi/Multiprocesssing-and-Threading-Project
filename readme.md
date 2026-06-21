# Cat Image Scraper & Resizer Pipeline

This project provides a complete pipeline to scrape, download, and resize cat images from Wikimedia Commons. It includes a dynamic web scraper using Playwright and two different approaches for image resizing: a standard sequential script and a high-performance multiprocessing script to compare execution times.

---

## Features

* **Dynamic Web Scraping:** Uses Playwright to automate scrolling and clicking the "Load more" button on Wikimedia Commons to gather exactly 700 unique cat image URLs.
* **Polite Downloading:** Implements custom headers and download delays to respect Wikimedia's servers and prevent rate-limiting.
* **Sequential Resizing:** A straightforward approach using Pillow to resize images to $100 \times 100$ pixels one by one.
* **Multiprocessed Resizing:** Utilizes a `ProcessPoolExecutor` to leverage multiple CPU cores for significantly faster batch image processing.
* **Performance Benchmarking:** Automatically logs the execution time of both resizing methods into text files for easy performance comparison.

---

## Project Structure

* `image_scraper.py`: Handles the automated browser navigation, link collection, and sequential image downloading.
* `resizer.py`: Iterates through the downloaded images one by one, resizes them, and logs the total execution time.
* `resizer_multiprocessed.py`: Uses parallel processing to speed up the image resizing workflow and logs its total execution time.

---

## Prerequisites

Before running the scripts, ensure you have Python installed along with the required libraries.

### 1. Install Dependencies

You can install the required Python packages using pip:

```bash
pip install beautifulsoup4 requests playwright pillow lxml

```

### 2. Install Playwright Browsers

Playwright requires its own browser binaries to run headless Chromium. Install them by running:

```bash
playwright install chromium

```

---

## Usage

### Step 1: Scrape and Download Images

Run the scraper script to collect and save 700 cat images into a folder named `downloaded_cats`.

```bash
python image_scraper.py

```

### Step 2: Resize Images (Choose a Method)

#### Option A: Sequential Processing

To resize the images sequentially and save them to `Resized images`, run:

```bash
python resizer.py

```

*This will output the total time taken to `time.txt`.*

#### Option B: Multiprocessed Parallel Processing

To utilize your system's CPU cores to resize the images in parallel and save them to `Resized images (Multiprocessed)`, run:

```bash
python resizer_multiprocessed.py

```

*This will output the total time taken to `time_from_multiprocessing.txt`.*

---

## Configuration Note

* **Polite Scraping:** The scraper includes a 2 second delay between image downloads. If you wish to speed up or slow down the download process, you can adjust the `time.sleep(2)` value in the scraping loop.
* **Image Dimensions:** Both resizing scripts default to a resolution of $100 \times 100$ pixels. You can change the tuple in the `.resize((100, 100))` method to match your desired output dimensions.