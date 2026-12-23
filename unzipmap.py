import gzip
import shutil

gz_file = "planet_88.292_22.541_0b13afd8.osm.gz"   # downloaded file from BBBike
out_file = "map.osm"

with gzip.open(gz_file, "rb") as src, open(out_file, "wb") as dst:
    shutil.copyfileobj(src, dst)

print("Done. Created", out_file)