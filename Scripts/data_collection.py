import os
import time
import webbrowser
from scapy.all import sniff, wrpcap

# I am defining the 10 news websites my professor listed for the Website Fingerprinting task.
# I selected the first 10 from the assignment list to build my dataset.
WEBSITES = {
    "BBC": "https://www.bbc.co.uk",
    "MSN": "https://www.msn.com",
    "CNN": "https://www.cnn.com",
    "GoogleNews": "https://www.news.google.com",
    "DailyMail": "https://www.dailymail.co.uk",
    "NYTimes": "https://www.nytimes.com",
    "TheGuardian": "https://www.theguardian.com",
    "FoxNews": "https://www.foxnews.com",
    "YahooFinance": "https://www.finance.yahoo.com",
    "YahooNews": "https://www.news.yahoo.com"
}

# I need to set up the correct path to save my .pcap files.
# First, I get the directory where this script is currently running from.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Then, I navigate one level up and target the 'Raw_Captures' folder that I created.
BASE_DIR = os.path.join(SCRIPT_DIR, "..", "Raw_Captures")

def capture_traffic(site_name, url, iteration):
    # I am checking if the specific folder for this website exists. If not, I create it.
    site_dir = os.path.join(BASE_DIR, site_name)
    if not os.path.exists(site_dir):
        os.makedirs(site_dir)

    # I am formatting the filename to keep track of iterations easily.
    file_name = os.path.join(site_dir, f"capture_{iteration}.pcap")

    print(f"[*] Starting capture for {site_name} (Attempt {iteration}/10)...")
    
    # I use the webbrowser module to automatically open the target URL.
    webbrowser.open(url)
    
    # Now, I sniff the network traffic. 
    # I am using the BPF filter 'tcp port 443' to only capture HTTPS traffic. 
    # This addresses the assignment hint to avoid capturing irrelevant background traffic!
    # I set the timeout to 15 seconds, which should give the webpage enough time to load fully.
    packets = sniff(filter="tcp port 443", timeout=15)
    
    # Finally, I save all the captured HTTPS packets into the pcap file.
    wrpcap(file_name, packets)
    print(f"[+] Successfully saved {len(packets)} packets to {file_name}\n")
    
    # I am adding a small 3-second delay here before the next iteration 
    # so my computer and browser have time to breathe and don't freeze.
    time.sleep(3)

if __name__ == "__main__":
    print("--- Starting the Automated Data Collection for Homework #2 ---")
    
    # The assignment requires me to visit each website 10 times.
    # I am using a loop from 1 to 10 for the iterations.
    for i in range(1, 11):
        for name, link in WEBSITES.items():
            capture_traffic(name, link, i)
            
    print("--- All done! I have successfully collected my entire dataset. ---")