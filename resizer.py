from pathlib import Path
from PIL import Image
import time

# Set start time
start_time = time.time()

# Go to image folder
image_dir = "downloaded_cats"
folder = Path(image_dir)

# Open a new folder
resized_folder = Path("Resized images")
resized_folder.mkdir(exist_ok=True)

#get file names of images
images = [f.name for f in folder.iterdir() if f.name.endswith(".jpg")]

#iterate through the list
for image_name in images:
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

# time after the program runs 
finish_time = time.time()

# Calculate time difference
time_diff = finish_time - start_time
print(time_diff)

with open("time.txt", "w") as file:
    file.write(str(time_diff))