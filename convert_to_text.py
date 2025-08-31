import csv
import glob
import os

def get_file_size(text_content):
    # Get approximate size in bytes
    return len(text_content.encode('utf-8'))


def csv_to_text(input_csv):
    with open(input_csv, 'r', encoding='utf-8') as csv_file:
        # Skip header row
        csv_reader = csv.reader(csv_file)
        next(csv_reader)
        batch = 4
        idx = 0
        text_list = []
        text_output = []
        repetitive = set()
        
        for row in csv_reader:
            # Skip empty rows
            if len(row) < 3:
                continue
                
            _, eng_text, per_text = row
            text_batch = f"{eng_text} -> {per_text}"
            if text_batch in repetitive:
                continue
            repetitive.add(text_batch)
            text_list.append(text_batch)
            
            if idx == batch:
                # Create text format
                text_combined = '\n'.join(text_list)
                
                # Add to text output
                text_output.append(text_combined)
                idx = 0
                text_list = []
            idx += 1

        # Handle remaining items
        if text_list:
            text_combined = '\n'.join(text_list)
            text_output.append(text_combined)
            
        return text_output

def main():
    matched_files = glob.glob('results/**/*matched.csv', recursive=True)
    text_output = []
    file_counter = 1
    current_size = 0
    max_size = 1024 * 1024  # 1 MB in bytes
    
    for input_csv in matched_files:
        new_texts = csv_to_text(input_csv)
        
        for text in new_texts:
            text_size = get_file_size(text)
            
            # Check if adding new text would exceed max size
            if current_size + text_size > max_size:
                # Save current batch to file
                output_file = f'text_outputs/output_{file_counter}.txt'
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write('\n[DELIMITER]\n'.join(text_output))
                    
                print(f"Saved {output_file}")
                
                # Reset for next file
                text_output = []
                current_size = 0
                file_counter += 1
            
            text_output.append(text)
            current_size += text_size + get_file_size('\n[DELIMITER]\n')
            
        print(f"Conversion complete. {input_csv}")
    
    # Save any remaining text
    if text_output:
        output_file = f'text_outputs/output_{file_counter}.txt'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n[DELIMITER]\n'.join(text_output))
        print(f"Saved {output_file}")

if __name__ == "__main__":
    main()