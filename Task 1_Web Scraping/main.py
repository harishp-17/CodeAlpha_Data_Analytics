"""
CodeAlpha Data Analytics Internship
Task 1: Web Scraping
Author: Harish
Description: Extracting the list of programming languages from Wikipedia 
             and creating a structured custom dataset.
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_programming_languages():
    # Step 1: Define Target URL and Browser Headers
    url = "https://en.wikipedia.org/wiki/List_of_programming_languages"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    print("Initiating connection to Wikipedia...")
    response = requests.get(url, headers=headers, timeout=10)
    
    # Step 2: Check Connection Status
    if response.status_code == 200:
        print("Connection successful! Parsing HTML content...")
        soup = BeautifulSoup(response.text, 'html.parser')
        
        languages_data = []
        
        # Step 3: Identify and extract data blocks
        div_blocks = soup.find_all('div', class_='div-col')
        
        for block in div_blocks:
            li_tags = block.find_all('li')
            for li in li_tags:
                lang_name = li.text.strip()
                
                # Data Enrichment: Storing language name and its length
                languages_data.append({
                    'Language_Name': lang_name,
                    'Name_Length': len(lang_name)
                })
                
        # Step 4: Convert to DataFrame and Save as CSV
        df = pd.DataFrame(languages_data)
        output_filename = 'codealpha_scraped_languages.csv'
        df.to_csv(output_filename, index=False)
        
        print("\n=== TASK 1 COMPLETED SUCCESSFULLY ===")
        print(f"Total Languages Scraped: {len(df)}")
        print(f"Dataset Saved As: '{output_filename}'")
        
        print("\n--- Data Preview ---")
        print(df.head())
        
    else:
        print(f"Failed to retrieve data. HTTP Status Code: {response.status_code}")

if __name__ == "__main__":
    scrape_programming_languages()