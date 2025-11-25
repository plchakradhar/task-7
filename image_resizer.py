import os
from PIL import Image

input_folder = "images"
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

NEW_SIZE = (300, 300)

for filename in os.listdir(input_folder):
    try:
        if filename.lower().endswith((".jpg", ".jpeg", ".png")):
            img_path = os.path.join(input_folder, filename)
            img = Image.open(img_path)
            img_resized = img.resize(NEW_SIZE)

            new_filename = os.path.splitext(filename)[0] + ".png"
            save_path = os.path.join(output_folder, new_filename)

            img_resized.save(save_path)
            print(f"Processed: {filename} → {new_filename}")

    except Exception as e:
        print(f"Error processing {filename}: {e}")