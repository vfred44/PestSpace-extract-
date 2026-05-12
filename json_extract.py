# %%
import json
import pandas as pd

# %%
# Extract information from json file:

input_file = "/Users/fredvaartnou/Downloads/PS Estonia - 2026-04-21 12_23_11.470631+00_00.json"
output_file = "/Users/fredvaartnou/Desktop/PestSpace_extracted.csv"

# Load full JSON
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

results = []

# Iterate over all sampling areas
for area in data.get("sampling_areas", []):
    for event in area.get("sampling_events", []):
        for sample in event.get("material_samples", []):
            
            # interactions > interacting_object.name
            interacting_object_name = ""
            for interaction in sample.get("interactions", []):
                interacting_obj = interaction.get("interacting_object", {})
                if isinstance(interacting_obj, dict):
                    interacting_object_name = interacting_obj.get("name", "")
                    break  # take only first
            
            # material_sample.name
            name = sample.get("name", "")
            
            # measurements > first value if available
            measurements = sample.get("measurements", [])
            values = next((m.get("value", "") for m in measurements
                     if isinstance(m, dict) and isinstance(m.get("measurement"), dict)
                     and m["measurement"].get("name")=="Disease name"),
                "")
            
            # files > all download_links
            files = sample.get("files", [])
            download_links = [f.get("download_link", "") for f in files if isinstance(f, dict)]
            
            results.append({
                "interacting_object_name": interacting_object_name,
                "name": name,
                "value": values,
                "download_links": download_links
            })
# %%

# Convert to CSV file:
df = pd.DataFrame(results).explode("download_links")

# Remove rows without download_links:
df = df.dropna(subset=["download_links"])

# Remove rows where value is empty:
df = df[df["value"].str.strip() !=""]

# %%
# Remove variety from plant name:
df = df.replace(r".*Vicia faba.*", "Vicia faba", regex=True)
df = df.replace(r".*Triticum aestivum.*", "Triticum aestivum", regex=True)

#Ascochyta bligh > Ascochyta blight
df["value"] = df["value"].replace("Ascochyta bligh", "Ascochyta blight")

# Give missing plant names according to disease:
#df.loc[(df["value"] == "Septoria tritici blotch") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"
#df.loc[(df["value"] == "Tan spot") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"
#df.loc[(df["value"] == "Stagonospora blotch") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"
#df.loc[(df["value"] == "Brown rust") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"
#df.loc[(df["value"] == "Pink snow mould") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"
#df.loc[(df["value"] == "Yellow rust") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Triticum aestivum"

# df.loc[(df["value"] == "Chocolate spot") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Downy mildew") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Alternaria blight") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Stemphylium blight") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Ascochyta blight") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Fusarium head blight") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Powdery mildew") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Rhizoctonia root rot") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Rust") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"
# df.loc[(df["value"] == "Stemphylium blight") & (df["interacting_object_name"].isna() | (df["interacting_object_name"] == "")), "interacting_object_name"] = "Vicia faba"

# Rename columns:
df.columns = ["Plant", "ID", "Disease", "Image"]

# Replace spaces with _ :
df = df.replace(" ", "_", regex = True)

# Save as CSV:
df.to_csv(output_file, index=False, encoding="utf-8")
# %%