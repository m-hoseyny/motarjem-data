# Subtitle Processing Toolkit

A collection of Python scripts for processing bilingual subtitle files (English and Persian SRT files). This toolkit helps synchronize, convert, and validate subtitle translations.

## Features

- **Subtitle Synchronization**: Match English and Persian subtitles based on timestamps
- **Text Conversion**: Convert matched subtitle pairs to plain text format for training data
- **Quality Check**: Identify and fix missing subtitles in translated versions

## Scripts

### 1. `sync_subtitle.py`
Synchronizes English and Persian SRT subtitle files by matching timestamps within a configurable threshold.

**Features:**
- Parses SRT files and extracts subtitle text with timestamps
- Matches subtitles between English and Persian versions
- Cleans HTML tags from subtitle content
- Exports matched pairs to CSV format
- Processes all SRT file pairs in a directory recursively

**Usage:**
```bash
python sync_subtitle.py
```

**Directory Structure:**
- Place English SRT files in `subs/` with `.en.srt` extension
- Place Persian SRT files in `subs/` with `.fa.srt` extension
- Results will be saved in `results/` directory as `.matched.csv` files

### 2. `convert_to_text.py`
Converts CSV files containing matched subtitle pairs to plain text format.

**Features:**
- Processes all matched CSV files in `results/` directory
- Batches subtitle pairs (4 pairs per batch by default)
- Removes duplicate entries
- Splits output into files not exceeding 1MB each
- Adds delimiters between batches for easy parsing

**Usage:**
```bash
python convert_to_text.py
```

**Output:**
- Text files saved in `text_outputs/` directory
- Format: `English -> Persian` pairs separated by `[DELIMITER]`

### 3. `srt_checker.py`
Compares original and translated SRT files to identify missing subtitles and can fix translated files.

**Features:**
- Compares subtitle files based on start timestamps
- Identifies missing subtitles in both directions
- Generates detailed reports of missing subtitles
- Can automatically fix translated files by adding missing subtitles from original

**Usage:**
```bash
python srt_checker.py
```

**Directory Structure:**
- Original SRT files in `org/` directory
- Translated SRT files in `translated/` directory (with `translated_` prefix)
- Fixed files saved in `fixed_subtitles/` directory

## Dependencies

- Python 3.6+
- `beautifulsoup4` (for HTML cleaning in sync_subtitle.py)
- `srt` (for SRT file parsing in srt_checker.py)

Install dependencies:
```bash
pip install beautifulsoup4 srt
```

## Installation

1. Clone or download the scripts
2. Install required dependencies
3. Organize your SRT files as described in each script's section

## Workflow

1. **Prepare SRT Files**: Place English and Persian SRT files in appropriate directories
2. **Synchronize**: Run `sync_subtitle.py` to match subtitles and generate CSV files
3. **Convert to Text**: Run `convert_to_text.py` to convert CSV to text format
4. **Quality Check**: Use `srt_checker.py` to validate and fix subtitle files

## Notes

- All scripts use UTF-8 encoding for proper handling of Persian text
- Timestamps are matched with a 1-second threshold by default (configurable in sync_subtitle.py)
- The toolkit is designed for English-Persian subtitle processing but can be adapted for other languages
