import threading 
import time 
from PIL import Image
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor

start_time = time.time()

# Image directory
image_dir = "downloaded_cats"
folder = Path(image_dir)

# Folder for new images
resized_folder = Path("Resized images (threaded)")
resized_folder.mkdir(exist_ok=True)

def resizer(image_name):
    """Takes an image, resizes it and returns it to a new folder"""
    try:
        #resize image
        image = Image.open(folder/image_name)
        # Resize the image
        new_image = image.resize((100,100))
        #Save the new image in the new folder
        new_image.save(resized_folder/image_name)
        #print save message
        print(f"Saved {image_name} to the folder {resized_folder}")
    except Exception as e:
        #Catch any errors you find
        print(f"Could not resize {image_name}: Error:\n{e}")

if __name__ == "__main__":
    #get file names of images
    images = [f.name for f in folder.iterdir() if f.name.endswith(".jpg")]

    with ProcessPoolExecutor() as executor:
        results = executor.map(resizer, images)

finish_time = time.time()
time_diff = finish_time - start_time

with open("time_from_multiprocessing.txt", "w") as file:
    file.write(str(time_diff))