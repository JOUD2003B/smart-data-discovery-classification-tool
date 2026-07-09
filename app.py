import streamlit as st
import pandas as pd
import os

from reader import read_file
from detector import detect_sensitive_data
from classifier import classify_file, calculate_risk_score


st.title("Data Classification Scanner")

folder_path = st.text_input("Enter folder path", "Test_Files")

if st.button("Scan Files"):

    data = []

    for root, dirs, files in os.walk(folder_path):
        for file in files:
            file_path = os.path.join(root, file)
            extension = os.path.splitext(file)[1]
            size_mb = os.path.getsize(file_path) / (1024 * 1024)

            content = read_file(file_path, extension)
            findings = detect_sensitive_data(content)
            classification = classify_file(findings)
            risk_score = calculate_risk_score(findings)

            data.append({
                "File Name": file,
                "Extension": extension,
                "Size (MB)": round(size_mb, 2),
                "Findings": ", ".join(findings),
                "Classification": classification,
                "Risk Score": risk_score,
                "Path": file_path
            })

    df = pd.DataFrame(data)

    st.success("Scan completed successfully")

    st.metric("Total Files", len(df))

    st.dataframe(df)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Results CSV",
        csv,
        "results.csv",
        "text/csv"
    )