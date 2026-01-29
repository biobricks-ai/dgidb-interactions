import requests
import os

def download_file(url, dest_path):
    print(f"Downloading {url} to {dest_path}")
    response = requests.get(url, stream=True)
    response.raise_for_status()
    with open(dest_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)

def main():
    base_url = "https://dgidb.org/data/latest/"
    files = ["interactions.tsv", "drugs.tsv", "genes.tsv"]
    download_dir = "download"
    
    os.makedirs(download_dir, exist_ok=True)
    
    for filename in files:
        url = base_url + filename
        dest_path = os.path.join(download_dir, filename)
        try:
            download_file(url, dest_path)
        except Exception as e:
            print(f"Failed to download {filename}: {e}")
            # We don't fail the whole script if auxiliary files fail, but interactions is critical
            if filename == "interactions.tsv":
                raise e

if __name__ == "__main__":
    main()
