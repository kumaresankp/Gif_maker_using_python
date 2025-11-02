from PIL import Image
import os 


# folder_path where all the image contains
folder_path = "images"

file_names = []
for file in os.listdir(folder_path):
    if file.endswith('.png') or file.endswith('.jpg'):
        file_names.append(file)
        
        
file_names.sort()

# open all the images and store it as frames
frames = []
for file in file_names:
    image_path = os.path.join(folder_path,file)
    image = Image.open(image_path)
    frames.append(image)

# create the gif
frames[0].save(
    "gif_maker_using_python.gif",
    save_all=True,
    append_images=frames[1:],
    duration=200,
    loop=0
)

print("Done")