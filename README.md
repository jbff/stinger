# Spelling Bee Solver

A Python tool for solving New York Times Spelling Bee puzzles by finding all valid words that can be formed using the given letters.

## Overview

The Spelling Bee Solver automatically finds all valid words for a given Spelling Bee puzzle by:
- Loading a filtered dictionary of English words
- Applying Spelling Bee rules (minimum 4 letters, central letter required, only allowed letters)
- Excluding previously identified invalid words
- Presenting results in paginated format for easy review
- Learning from user feedback to improve future results

## Features

- **Automatic Word Discovery**: Finds all valid words for any 7-letter Spelling Bee puzzle
- **Pangram Detection**: Identifies words that use all 7 letters
- **Interactive Review**: Paginated display with user feedback collection
- **Learning System**: Remembers good/bad words to improve future results
- **Statistics Tracking**: Shows success rates and review progress
- **Flexible Input**: Accepts letters in any order, automatically identifies central letter

## Installation

1. **Clone or download** the repository
2. **Ensure Python 3.6+** is installed
3. **No additional dependencies** required - uses only Python standard library

## Usage

### Basic Command

```bash
python spelling_bee_solver.py <central_letter> <surrounding_letters>
```

### Examples

```bash
# Solve puzzle with central letter 'T' and surrounding letters 'AMNBEJ'
python spelling_bee_solver.py T AMNBEJ

# Solve puzzle with central letter 'E' and surrounding letters 'XPLANT'
python spelling_bee_solver.py E XPLANT
```

### Input Format

- **Central letter**: Single character (will be required in every word)
- **Surrounding letters**: Exactly 6 characters (can be used optionally)
- **All 7 letters must be unique**
- **Case insensitive** (automatically converted to lowercase)

## How It Works

### 1. **Word Loading**
- Loads words from the configured dictionary file
- Excludes words from `words_bad.txt` (previously identified as invalid)
- Filters to only consider relevant words

### 2. **Word Validation**
Applies Spelling Bee rules:
- **Minimum length**: 4 letters
- **Central letter**: Must be present in every word
- **Allowed letters**: Only the 7 given letters can be used
- **Letter reuse**: Letters can be used multiple times

### 3. **Result Presentation**
- **Pangrams first**: Words using all 7 letters
- **Paginated display**: 20 words per page for easy review
- **Sorted by length**: Longer words appear first, then alphabetically

### 4. **Interactive Learning**
- **Mark invalid words**: Type word numbers to add them to `words_bad.txt`
- **Auto-save good words**: Words not marked as bad are automatically saved as good
- **Statistics tracking**: Shows review progress and success rates

## Output Files

### **words_good.txt**
- Automatically populated with words you don't mark as bad
- Used to improve future word lists
- One word per line

### **words_bad.txt**
- Contains words you explicitly mark as invalid
- These words are excluded from future searches
- One word per line

## Configuration

### **Dictionary Selection**
The solver uses different word lists based on your needs:

```python
# In spelling_bee_solver.py, change this line:
MASTER_WORD_LIST = "word_lists/web2_filtered.txt"      # ~99K words, balanced
# or
MASTER_WORD_LIST = "word_lists/words_filtered.txt"     # ~191K words, comprehensive
```

### **Page Size**
Adjust the number of words displayed per page:

```python
# In display_words_paginated function:
words_per_page = 20  # Change to your preferred number
```

## Word List Information

I have not yet found a great word list to use with Spelling Bee. I thought web2_filtered.txt would be good, but recently it did not have enough words to even complete the puzzle at a Genius level. So I have reverted the default back to words_filtered.txt. See below for the original source of these lists and how they have been filtered as of this writing. They both contain many, many words that are NOT valid, thus the mechanism to allow feedback of bad words so they are not suggested in the future. I have attempted several ML and deep learning techniques to filter the large word lists based on known good/bad word lists but nothing has provided useful results yet (perhaps due to not enough input data, perhaps because my approaches have sucked!)

### **Source Lists**
- **Original**: `https://github.com/dwyl/english-words/raw/refs/heads/master/words_alpha.txt`
- **Web2**: `/usr/share/dict/web2` from macOS (filtered and cleaned)

### **Filtering Process**
1. **Length filter**: Only words with 7 or fewer unique letters (8+ never valid in Spelling Bee)
2. **Capitalization**: Removed all capitalized terms
3. **Bad word exclusion**: Removed words from `words_bad.txt`
4. **Good word inclusion**: Added words from `words_good.txt`
5. **Sorting**: Alphabetically sorted and deduplicated

The solver automatically excludes previously identified invalid words.
