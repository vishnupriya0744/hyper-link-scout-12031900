import re
import sys
import requests

def extract_links(file_path):
    # Pattern to match [text](url)
    link_pattern = r'\[.*?\]\((https?://.*?)\)'
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            return list(set(re.findall(link_pattern, content)))
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)

def check_links(links):
    print(f"[*] Found {len(links)} unique links. Starting validation...")
    broken_count = 0
    
    # ANSI colors for terminal output
    GREEN = '\033[92m'
    RED = '\033[91m'
    RESET = '\033[0m'

    for link in links:
        try:
            # Using HEAD request is faster as it doesn't download the body
            response = requests.head(link, timeout=5, allow_redirects=True)
            status = response.status_code
            if status < 400:
                print(f"[{GREEN}{status}{RESET}] OK   - {link}")
            else:
                print(f"[{RED}{status}{RESET}] FAIL - {link}")
                broken_count += 1
        except requests.RequestException:
            print(f"[{RED}ERR{RESET}] FAIL - {link}")
            broken_count += 1
            
    return broken_count

def main():
    if len(sys.argv) < 2:
        print("Usage: python link_scout.py <filename.md>")
        return
    
    file_to_scan = sys.argv[1]
    links = extract_links(file_to_scan)
    
    if not links:
        print("No valid HTTP/HTTPS links found.")
        return

    broken = check_links(links)
    
    print("\n--- Scan Summary ---")
    print(f"Total Unique Links: {len(links)}")
    print(f"Broken Links      : {broken}")
    
    if broken > 0:
        sys.exit(1)

if __name__ == "__main__":
    main()