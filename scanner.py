import os
import pandas as pd

from reader import read_file
from detector import detect_sensitive_data
from classifier import classify_file, calculate_risk_score
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()

folder_path = filedialog.askdirectory(title="Select Folder")

data = []


for root, dirs, files in os.walk(folder_path):
    for file in files:
        file_path = os.path.join(root, file)

        extension = os.path.splitext(file)[1]

        content = read_file(file_path, extension)

        findings = detect_sensitive_data(content)

        classification = classify_file(findings)

        risk_score = calculate_risk_score(findings)

        size_mb = os.path.getsize(file_path) / (1024 * 1024)

        data.append({
            "File Name": file,
            "Extension": extension,
            "Size (MB)": round(size_mb, 2),
            "Path": file_path,
            "Findings": ", ".join(findings),
            "Classification": classification, 
            "Risk Score": risk_score
        })


df = pd.DataFrame(data)

print(df)

df.to_csv("Output/results.csv", index=False)