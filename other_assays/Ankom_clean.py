"""
clean the ankom batch data
Ting Zheng
09/09/2025
"""

import os, sys, glob
import pandas as pd


# get all subfolders:
dir_in = r'D:\GoogleDrive\Projects_ongoing\CA_2023\2024_fielddata\Carissa\ankom'
subfolders = [f.path for f in os.scandir(dir_in) if f.is_dir()]

for i, subfolder in enumerate(subfolders):
    # get date info
    date = os.path.basename(subfolder)
    files = glob.glob(os.path.join(subfolder, '*.csv'))
    for j, file in enumerate(files):
        basename = os.path.basename(file)
        batch = basename.split('_')[2]
        df = pd.read_csv(file)
        df['date'] = date
        df['batch'] = batch
        if (i == 0) & (j == 0):
            df_ankom = df
        else:
            df_ankom = pd.concat([df_ankom, df], axis=0, ignore_index=True)

df_ankom.to_csv(f'{dir_in}/ankom_results.csv', index=False)


