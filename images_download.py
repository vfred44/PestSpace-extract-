# %%
import pandas as pd
import os
import requests

# %%

input_file = "/Users/fredvaartnou/Desktop/PestSpace_extracted.csv"

df = pd.read_csv(input_file, sep=",", encoding="utf-8")

# %%
# Create folders and save pictures:

for image, id, plant, disease in zip(df["Image"], df["ID"], df["Plant"], df["Disease"]):

    # Create subfolder for the plant and disease
    base_dir = os.path.join("/Users/fredvaartnou/Desktop/images", str(plant), str(disease), str(id))
    os.makedirs(base_dir, exist_ok=True)

    # Start with a base filename
    counter = 1
    while True:
        if counter == 1:
            filename = f"{id}_{plant}_{disease}.jpg"
        else:
            filename = f"{id}_{plant}_{disease}_{counter}.jpg"

        save_path = os.path.join(base_dir, filename)

        # Break loop if filename does not exist
        if not os.path.exists(save_path):
            break

        counter += 1

    # Download and save the image
    try:
        response = requests.get(image)
        response.raise_for_status()  # raise error if request fails
        with open(save_path, "wb") as f:
            f.write(response.content)
    except Exception as e:
        print(f"Failed to download {image}: {e}")

# %%
