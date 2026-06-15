"""
CodeAlpha Data Analytics Internship
Task 3: Data Visualization
Author: Harish
Description: Transforming processed exploratory statistics into production-grade 
             visual formats (Distribution Plots & Categorical Frequency Charts).
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_production_visualizations():
    # Step 1: Load the custom dataset asset
    input_file = 'codealpha_scraped_languages.csv'
    
    try:
        df = pd.read_csv(input_file)
        print(f"SUCCESS: Data structural bridge established from '{input_file}'.")
    except FileNotFoundError:
        print(f"ERROR: '{input_file}' not found. Please verify upstream pipelines.")
        return

    # Data Enrichment: Extract structural categorical metrics for visualization mapping
    df['Initial_Letter'] = df['Language_Name'].str[0].str.upper()
    
    # Configure global visual aesthetic frameworks
    sns.set_theme(style="whitegrid")
    plt.rcParams.update({'font.size': 11, 'axes.labelsize': 12, 'axes.titlesize': 14})

    # =========================================================================
    # VISUAL GRAPH 1: Statistical Numerical Density Spread (Histogram + KDE)
    # =========================================================================
    print("\nLOG: Generation active for Plot 1 [Price/Name Statistical Distribution]...")
    plt.figure(figsize=(10, 6))
    
    # Render modern structural kernel density estimation overlay (KDE)
    sns.histplot(data=df, x='Name_Length', color='#2b5c8f', kde=True, bins=30, alpha=0.85)
    
    # Mathematical Reference Annotations
    mean_val = df['Name_Length'].mean()
    plt.axvline(mean_val, color='#d9534f', linestyle='--', linewidth=2, label=f'Mean Length: {mean_val:.2f}')
    
    plt.title('Statistical Distribution Blueprint of Programming Language Name Lengths', pad=15)
    plt.xlabel('Character Length of Language Entities (Metric Units)')
    plt.ylabel('Volumetric Frequency Distribution (Row Counts)')
    plt.legend(loc='upper right')
    plt.tight_layout()
    
    # Export execution asset to file disk infrastructure
    visual_output_1 = 'programming_language_distribution_plot.png'
    plt.savefig(visual_output_1, dpi=300)
    plt.close()
    print(f"SUCCESS: Plot asset serialized to: '{visual_output_1}'")

    # =========================================================================
    # VISUAL GRAPH 2: Categorical Taxonomic Top Frequency Metrics (Bar Plot)
    # =========================================================================
    print("LOG: Generation active for Plot 2 [Top Naming Frequency Categorical Layout]...")
    plt.figure(figsize=(10, 6))
    
    # Isolate top 10 highest frequency initial categories
    top_frequencies = df['Initial_Letter'].value_counts().head(10).reset_index()
    top_frequencies.columns = ['Alphabetical_Group', 'Total_Count']
    
    # Render advanced categorical palette layout
    sns.barplot(data=top_frequencies, x='Alphabetical_Group', y='Total_Count', palette='Blues_r', hue='Alphabetical_Group', legend=False)
    
    plt.title('Top 10 Categorical Frequency Spectrum of Programming Language Prefixes', pad=15)
    plt.xlabel('Alphabetical Taxonomy Grouping Prefix')
    plt.ylabel('Volumetric Population Size (Languages)')
    plt.tight_layout()
    
    # Export execution asset to file disk infrastructure
    visual_output_2 = 'programming_language_prefix_frequencies.png'
    plt.savefig(visual_output_2, dpi=300)
    plt.close()
    print(f"SUCCESS: Plot asset serialized to: '{visual_output_2}'")
    
    print("\n=== TASK 3 VISUALIZATION PIPELINE FULLY COMPLETED ===")

if __name__ == "__main__":
    generate_production_visualizations()