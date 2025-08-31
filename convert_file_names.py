import os
import re

def rename_srt_files(folder_path):
    # Get all srt files in the directory
    srt_files = [f for f in os.listdir(folder_path) if f.endswith('.srt')]
    
    # Pattern to match season and episode numbers
    # This pattern looks for S01E02 or 1x02 or similar formats
    pattern = re.compile(r'[Ss]?(\d{1,2})[EeXx](\d{1,2})', re.IGNORECASE)
    
    for filename in srt_files:
        file_path = os.path.join(folder_path, filename)
        
        # Find season and episode numbers in the filename
        match = pattern.search(filename)
        
        if match:
            season_num = match.group(1)
            episode_num = match.group(2)
            
            # Format the new filename: SddEdd.srt
            new_filename = f"silo.S{int(season_num):02d}E{int(episode_num):02d}.en.srt"
            new_file_path = os.path.join(folder_path, new_filename)
            
            try:
                # Rename the file
                os.rename(file_path, new_file_path)
                print(f"Renamed: {filename} -> {new_filename}")
            except OSError as e:
                print(f"Error renaming {filename}: {e}")
        else:
            print(f"Could not find season and episode numbers in: {filename}")

# Usage example
folder_path = "subs/silo-s2/en"  # Replace with your folder path
rename_srt_files(folder_path)