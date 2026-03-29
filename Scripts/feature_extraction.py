import os
import numpy as np
import pandas as pd
from scapy.all import rdpcap

# I am setting up the paths to locate my captured data and define the output destination.
# My .pcap files are stored in 'Raw_Captures', and I want the final CSV to be in this main directory.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DATA_DIR = os.path.join(SCRIPT_DIR, "Raw_Captures")
OUTPUT_FILE = os.path.join(SCRIPT_DIR, "Final_Dataset.csv")

def extract_features_from_pcap(file_path, label):
    # I use the rdpcap function from Scapy to load the packets for analysis.
    try:
        packets = rdpcap(file_path)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

    if len(packets) == 0:
        return None

    # To differentiate between Uplink and Downlink, I identify my machine's IP.
    # I'm assuming the source IP of the first packet is my local IP address.
    local_ip = packets[0][1].src
    
    up_sizes = []
    down_sizes = []
    up_times = []
    down_times = []
    
    last_up_time = None
    last_down_time = None

    for pkt in packets:
        # I only process packets that have an IP layer to ensure I get valid size and time data.
        if 'IP' in pkt:
            pkt_size = len(pkt)
            arrival_time = float(pkt.time)
            
            # Uplink: These are the packets I sent out to the server. [cite: 749]
            if pkt[1].src == local_ip:
                up_sizes.append(pkt_size)
                if last_up_time is not None:
                    up_times.append(arrival_time - last_up_time)
                last_up_time = arrival_time
            # Downlink: These are the packets the server sent back to me. [cite: 749]
            else:
                down_sizes.append(pkt_size)
                if last_down_time is not None:
                    down_times.append(arrival_time - last_down_time)
                last_down_time = arrival_time

    # I created this helper to calculate the specific statistical features requested in the assignment. [cite: 752, 753]
    # It handles cases where a direction might have no packets to avoid math errors.
    def get_stats(data_list):
        if not data_list:
            return [0, 0, 0, 0] # min, max, mean, std
        return [np.min(data_list), np.max(data_list), np.mean(data_list), np.std(data_list)]

    size_stats_up = get_stats(up_sizes)
    size_stats_down = get_stats(down_sizes)
    iat_stats_up = get_stats(up_times)
    iat_stats_down = get_stats(down_times)

    # I am organizing all the extracted features into a dictionary format. [cite: 750, 751, 752, 753]
    return {
        "label": label,
        "pkts_up": len(up_sizes),
        "pkts_down": len(down_sizes),
        "bytes_up": sum(up_sizes),
        "bytes_down": sum(down_sizes),
        "min_size_up": size_stats_up[0], "max_size_up": size_stats_up[1], 
        "mean_size_up": size_stats_up[2], "std_size_up": size_stats_up[3],
        "min_size_down": size_stats_down[0], "max_size_down": size_stats_down[1], 
        "mean_size_down": size_stats_down[2], "std_size_down": size_stats_down[3],
        "min_iat_up": iat_stats_up[0], "max_iat_up": iat_stats_up[1], 
        "mean_iat_up": iat_stats_up[2], "std_iat_up": iat_stats_up[3],
        "min_iat_down": iat_stats_down[0], "max_iat_down": iat_stats_down[1], 
        "mean_iat_down": iat_stats_down[2], "std_iat_down": iat_stats_down[3]
    }

if __name__ == "__main__":
    dataset = []
    print("--- Starting the Feature Extraction Process for My Dataset ---")
    
    # I am iterating through each website folder I created during the data collection phase.
    for site_name in os.listdir(RAW_DATA_DIR):
        site_path = os.path.join(RAW_DATA_DIR, site_name)
        
        if os.path.isdir(site_path):
            print(f"Processing packets for website: {site_name}")
            # I process every individual .pcap file within the site folder.
            for file_name in os.listdir(site_path):
                if file_name.endswith(".pcap"):
                    file_path = os.path.join(site_path, file_name)
                    features = extract_features_from_pcap(file_path, site_name)
                    
                    if features:
                        dataset.append(features)

    # Finally, I save all the extracted Biflow features into a single CSV file. [cite: 754]
    # This file will be the input for my k-NN classifier in the next step.
    df = pd.DataFrame(dataset)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"--- Success! My final dataset is saved as {OUTPUT_FILE} ---")