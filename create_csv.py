import os
import csv
import re

def create_labels_csv():
    # 1. Setup paths
    image_folder = 'data'
    output_csv = 'data/labels.csv'
    
    # 2. Prepare the list
    data_list = []
    
    # Valid image extensions
    valid_extensions = ('.jpg', '.jpeg', '.png')
    
    # 3. Scan the folder
    print(f"Scanning '{image_folder}' for images...")
    try:
        files = os.listdir(image_folder)
    except FileNotFoundError:
        print(f"Error: Folder '{image_folder}' not found. Please create it and put images inside.")
        return

    for filename in files:
        if filename.lower().endswith(valid_extensions):
            # 4. Extract the day number using Regex (Magic)
            # Looks for "day" followed by a number (e.g., "banana_day5.jpg" -> 5)
            match = re.search(r'day(\d+)', filename)
            
            if match:
                days_left = match.group(1) # Get the number
                data_list.append([filename, days_left])
                print(f"Found: {filename} -> {days_left} days left")
            else:
                print(f"Skipping {filename}: Could not find 'dayX' in filename.")

    # 5. Write to CSV
    if data_list:
        with open(output_csv, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['filename', 'days_remaining']) # Header
            writer.writerows(data_list) # Data
        print(f"\nSuccess! '{output_csv}' created with {len(data_list)} labels.")
    else:
        print("\nNo valid images found. Make sure files are named like 'banana_day5.jpg'.")

if __name__ == "__main__":
    create_labels_csv()