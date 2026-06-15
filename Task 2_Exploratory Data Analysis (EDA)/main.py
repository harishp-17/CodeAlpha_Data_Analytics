"""
CodeAlpha Data Analytics Internship
Task 2: Exploratory Data Analysis (EDA)
Author: Harish
Description: Analyzing structural distribution, checking for missing values, 
             and identifying patterns/outliers within the scraped programming languages dataset.
"""

import pandas as pd
import numpy as np

def perform_exploratory_data_analysis():
    # Step 1: Load the custom dataset generated from Task 1
    input_file = 'codealpha_scraped_languages.csv'
    
    try:
        df = pd.read_csv(input_file)
        print(f"SUCCESS: Dataset '{input_file}' loaded successfully.\n")
    except FileNotFoundError:
        print(f"ERROR: '{input_file}' not found. Please ensure Task 1 script has been executed.")
        return

    # =========================================================================
    # Q1: What is the structural framework and dimensional layout of the data?
    # =========================================================================
    print("==================================================")
    print("1. DATASET DIMENSIONALITY & STRUCTURAL OVERVIEW")
    print("==================================================")
    print(f"Total Rows (Records): {df.shape[0]}")
    print(f"Total Columns (Features): {df.shape[1]}")
    print("\n--- Data Schema and Types ---")
    print(df.dtypes)
    
    # =========================================================================
    # Q2: Are there any data anomalies, null blocks, or missing structural elements?
    # =========================================================================
    print("\n==================================================")
    print("2. DATA QUALITY AUDIT & ANOMALY DETECTION")
    print("==================================================")
    missing_values = df.isnull().sum()
    print("Missing Values Per Column:")
    print(missing_values)
    
    # Check for empty spaces or duplicate entries
    duplicate_count = df.duplicated().sum()
    print(f"Duplicate Programming Language Records Found: {duplicate_count}")

    # =========================================================================
    # Q3: What is the mathematical and descriptive statistical profile of the numerical values?
    # =========================================================================
    print("\n==================================================")
    print("3. DESCRIPTIVE STATISTICAL PROFILE (Name_Length)")
    print("==================================================")
    summary_stats = df.describe()
    print(summary_stats)
    
    # Target calculations for descriptive distribution profiling
    mean_length = df['Name_Length'].mean()
    median_length = df['Name_Length'].median()
    max_length = df['Name_Length'].max()
    min_length = df['Name_Length'].min()
    
    print(f"\nMean Character Length: {mean_length:.2f}")
    print(f"Median Character Length: {median_length}")
    print(f"Shortest Name Length: {min_length}")
    print(f"Longest Name Length: {max_length}")

    # =========================================================================
    # Q4: What patterns exist among data distribution extremes? (Extreme Outliers)
    # =========================================================================
    print("\n==================================================")
    print("4. DATA DISTRIBUTION EXTREMES & INSIGHTS")
    print("==================================================")
    
    # Identifying the records matching the extremes
    shortest_names = df[df['Name_Length'] == min_length]['Language_Name'].tolist()
    longest_names = df[df['Name_Length'] == max_length]['Language_Name'].tolist()
    
    print(f"Languages with the Shortest Name ({min_length} chars): {shortest_names[:5]} ...")
    print(f"Languages with the Longest Name ({max_length} chars): {longest_names}")
    
    # Grouping names by single character prefixes to view naming pattern counts
    print("\n--- Top 5 Naming Frequency Letter Groups ---")
    df['Initial_Letter'] = df['Language_Name'].str[0].str.upper()
    print(df['Initial_Letter'].value_counts().head(5))

    print("\n=== TASK 2 EDA PIPELINE COMPLETED SUCCESSFULLY ===")

if __name__ == "__main__":
    perform_exploratory_data_analysis()