import requests
from bs4 import BeautifulSoup
import pandas as pd
from io import BytesIO

def get_excel_link(page_url):
    """Fetch Excel download link from WJP page safely."""
    res = requests.get(page_url)
    res.raise_for_status()
    soup = BeautifulSoup(res.text, "html.parser")

    for a in soup.find_all("a", href=True):
        href = a["href"]
        if href.endswith(".xlsx"):
            # If link already absolute
            if href.startswith("http"):
                return href
            # If relative
            else:
                return "https://worldjusticeproject.org" + href
    return None

def download_wjp_excel(page_url, out_csv_path):
    print(f"Fetching Excel link from: {page_url}")
    excel_url = get_excel_link(page_url)
    if not excel_url:
        raise ValueError("❌ Could not find Excel file link on the page.")
    print(f"✅ Found Excel file: {excel_url}")
    
    # Download Excel file
    r = requests.get(excel_url)
    r.raise_for_status()

    xls = pd.ExcelFile(BytesIO(r.content), engine='openpyxl')
    print("Sheets found:", xls.sheet_names)
    
    frames = []
    for sheet in xls.sheet_names:
        df = pd.read_excel(BytesIO(r.content), sheet_name=sheet, engine='openpyxl')
        df['sheet_name'] = sheet
        frames.append(df)
    
    full_df = pd.concat(frames, ignore_index=True)
    full_df.columns = [c.strip() for c in full_df.columns]
    full_df.to_csv(out_csv_path, index=False, encoding='utf-8')
    print(f"✅ Saved CSV: {out_csv_path} | Shape: {full_df.shape}")

if __name__ == "__main__":
    page_url = "https://worldjusticeproject.org/our-work/research-and-data/wjp-rule-law-index-2021/current-historical-data"
    output_csv = "wjp_rule_of_law_2021_historical.csv"
    download_wjp_excel(page_url, output_csv)
