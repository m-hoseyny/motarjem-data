import re
import csv
import glob
import os


def parse_time(time_str):
    # Extract hours, minutes, seconds, and milliseconds from the time string
    pattern = r'(\d{2}):(\d{2}):(\d{2}),(\d{3})'
    match = re.match(pattern, time_str)
    if match:
        hours, minutes, seconds, milliseconds = map(int, match.groups())
        return hours * 3600 + minutes * 60 + seconds + milliseconds / 1000
    return None

def clean_html(raw_html):
    CLEANER = re.compile('<.*?>') 
    clean_text = re.sub(CLEANER, '', raw_html)
    return clean_text

def read_srt_file(file_path):
    subtitles = {}
    current_time = None
    current_text = []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        lines = file.readlines()
        
    for line in lines:
        line = line.strip()
        
        # Skip empty lines and subtitle numbers
        if not line or line.isdigit():
            if current_time and current_text:
                subtitles[current_time] = ' '.join(current_text)
                current_text = []
            continue
        
        # Check if line contains timestamp
        if '-->' in line:
            start_time = line.split('-->')[0].strip()
            current_time = parse_time(start_time)
        else:
            current_text.append(line)
    
    # Add the last subtitle
    if current_time and current_text:
        subtitles[current_time] = ' '.join(current_text)
    
    return subtitles

def match_subtitles(eng_subs, per_subs, time_threshold=1.0):
    matched_pairs = []
    unmatched_entries = []
    
    # Find matches
    for eng_time, eng_text in eng_subs.items():
        match_found = False
        
        for per_time, per_text in per_subs.items():
            if abs(eng_time - per_time) <= time_threshold:
                matched_pairs.append((eng_time, 
                                      clean_html(eng_text), 
                                      clean_html(per_text)))
                match_found = True
                break
        
        if not match_found:
            unmatched_entries.append((eng_time, eng_text, "NO_PERSIAN_MATCH"))
    
    # Find Persian subtitles without English matches
    for per_time, per_text in per_subs.items():
        match_found = False
        
        for eng_time, eng_text in eng_subs.items():
            if abs(eng_time - per_time) <= time_threshold:
                match_found = True
                break
        
        if not match_found:
            unmatched_entries.append((per_time, "NO_ENGLISH_MATCH", per_text))
    
    return matched_pairs, unmatched_entries

def format_time(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    seconds = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:06.3f}"

def export_to_csv(matched_pairs, unmatched_entries, output_matched, output_unmatched):
    # Export matched pairs
    with open(output_matched, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Time', 'English Subtitle', 'Persian Subtitle'])
        for time, eng, per in matched_pairs:
            writer.writerow([format_time(time), eng, per])
    
    # Export unmatched entries
    # with open(output_unmatched, 'w', encoding='utf-8', newline='') as file:
    #     writer = csv.writer(file)
    #     writer.writerow(['Time', 'English Subtitle', 'Persian Subtitle'])
    #     for time, eng, per in unmatched_entries:
    #         writer.writerow([format_time(time), eng, per])
    
def export_to_csv(matched_pairs, unmatched_entries, output_matched, output_unmatched):
    # Export matched pairs
    delimiter_id = 1
    with open(output_matched, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['time', 'English Sentence', 'Persian Sentence'])
        for time, eng, per in matched_pairs:
            # if delimiter_id % 10 == 0:
            #     writer.writerow(['--', '--'])
            writer.writerow([time, eng, per])
            delimiter_id += 1
    

def main():
    RESULTS_DIR = 'results'
    os.makedirs(RESULTS_DIR, exist_ok=True)
    files_path = input("Enter the path to the files: ")
    files = glob.glob(f'{files_path}/**/*.srt',recursive=True)
    files.sort()
    print(files)
    RESULTS_SUBDIR = files_path.split('/')[-1]
    os.makedirs(f'{RESULTS_DIR}/{RESULTS_SUBDIR}', exist_ok=True)
    if not files:
        print("No files found")
        return
    files_en = [x for x in files if '.en.' in x]
    files_fa = [x for x in files if '.fa.' in x]
    for english_srt, persian_srt in zip(files_en, files_fa):
        try:
            # Read subtitle files
            name = english_srt.split('/')[-1].replace('.srt', '').replace('fa', '').replace('en', '')
            print(english_srt, persian_srt)
            eng_subs = read_srt_file(english_srt)
            per_subs = read_srt_file(persian_srt)
            
            # Match subtitles
            matched_pairs, unmatched_entries = match_subtitles(eng_subs, per_subs)
            
            # Export results
            output_matched = f'{RESULTS_DIR}/{RESULTS_SUBDIR}/{name}.matched.csv'
            output_unmatched = f'{RESULTS_DIR}/{RESULTS_SUBDIR}/{name}.output.csv'
            export_to_csv(matched_pairs, unmatched_entries, output_matched, output_unmatched)
        except Exception as e:
            print(english_srt, persian_srt, e)
        
    print(f"Processing complete. Results saved to '{output_matched}' and '{output_unmatched}'")

if __name__ == "__main__":
    main()