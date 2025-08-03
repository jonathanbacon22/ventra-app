import os
import glob
import subprocess
from pathlib import Path
import pandas as pd


download_path = str(Path.home() / "Downloads")
xlsx_files = glob.glob(os.path.join(download_path, "*.xlsx"))
latest_file = max(xlsx_files, key=os.path.getctime)

output_dir = download_path  
command = [
    "/Applications/LibreOffice.app/Contents/MacOS/soffice",
    "--headless",
    "--convert-to", "csv",
    "--outdir", output_dir,
    latest_file
]

subprocess.run(command, check=True)
csv_file = latest_file.replace(".xlsx", ".csv")
print(f"✅ Converted to CSV: {csv_file}")

df = pd.read_csv(csv_file)
print(df.head())