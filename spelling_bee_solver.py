#!/usr/bin/env python3
"""
Spelling Bee Solver

This script solves New York Times Spelling Bee puzzles by finding all valid words
that can be formed using the given letters, with the central letter required in every word.

Usage: python spelling_bee_solver.py "T AMNBEJ"
where T is the central letter and AMNBEJ are the surrounding letters.
"""

import sys
import os
from typing import Set, List, Tuple

#MASTER_WORD_LIST = "word_lists/web2_filtered.txt"
MASTER_WORD_LIST = "word_lists/words_filtered.txt"

def load_words(filename: str) -> Set[str]:
    """Load words from the specified file."""
    words = set()
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                word = line.strip().lower()
                if word:  # Skip empty lines
                    words.add(word)
    except FileNotFoundError:
        print(f"Error: {filename} not found!")
        sys.exit(1)
    return words

def load_bad_words(filename: str) -> Set[str]:
    """Load words that should be excluded from the dictionary."""
    bad_words = set()
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                word = line.strip().lower()
                if word:
                    bad_words.add(word)
    return bad_words

def save_bad_word(word: str, filename: str = "words_bad.txt"):
    """Save a word to the bad words file."""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(word.lower() + '\n')

def save_good_word(word: str, filename: str = "words_good.txt"):
    """Save a word to the good words file."""
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(word.lower() + '\n')

def is_valid_spelling_bee_word(word: str, central_letter: str, all_letters: Set[str]) -> bool:
    """
    Check if a word is valid for Spelling Bee.
    
    Rules:
    - Must be at least 4 letters long
    - Must contain the central letter
    - Can only use letters from the given set
    - Letters can be used multiple times
    """
    if len(word) < 4:
        return False
    
    if central_letter not in word:
        return False
    
    # Check if all letters in the word are from the allowed set
    for letter in word:
        if letter not in all_letters:
            return False
    
    return True

def find_pangrams(valid_words: List[str], all_letters: Set[str]) -> List[str]:
    """Find pangrams (words that use all 7 letters)."""
    pangrams = []
    for word in valid_words:
        if set(word) == all_letters:
            pangrams.append(word)
    return pangrams

def display_words_paginated(words: List[str], words_per_page: int = 20):
    """Display words in pages of specified size."""
    total_words = len(words)
    
    if total_words == 0:
        print("No valid words found!")
        return
    
    print(f"\nFound {total_words} valid words:")
    print("=" * 50)
    
    # Track statistics across all pages
    total_good_words = 0
    total_bad_words = 0
    
    for i in range(0, total_words, words_per_page):
        page_words = words[i:i + words_per_page]
        page_num = (i // words_per_page) + 1
        total_pages = (total_words + words_per_page - 1) // words_per_page
        
        # Display statistics from previous pages
        if i > 0:
            total_reviewed = total_good_words + total_bad_words
            if total_reviewed > 0:
                good_percent = (total_good_words / total_reviewed) * 100
                bad_percent = (total_bad_words / total_reviewed) * 100
                print(f"\nPrevious pages stats (words 1-{i}):")
                print(f"  Good: {total_good_words} ({good_percent:.1f}%)")
                print(f"  Bad:  {total_bad_words} ({bad_percent:.1f}%)")
                print(f"  Total reviewed: {total_reviewed}")
        
        print(f"\nPage {page_num}/{total_pages}:")
        print("-" * 30)
        
        for j, word in enumerate(page_words, 1):
            print(f"{i + j:2d}. {word}")
        
        # Ask for invalid words if there are more pages or if this is the last page
        if i + words_per_page < total_words:
            print(f"\nPress Enter to continue to next page, or type word numbers separated by spaces or commas:")
            user_input = input().strip()
            if user_input:
                # Parse numbers from input (handle spaces and commas)
                import re
                numbers = re.findall(r'\d+', user_input)
                bad_indices = set()
                for num_str in numbers:
                    try:
                        word_index = int(num_str) - 1  # Convert to 0-based index
                        if 0 <= word_index < total_words:
                            word_to_add = words[word_index]
                            save_bad_word(word_to_add)
                            bad_indices.add(word_index)
                            print(f"Added '{word_to_add}' (word #{num_str}) to words_bad.txt")
                        else:
                            print(f"Invalid word number: {num_str}")
                    except ValueError:
                        print(f"Invalid number: {num_str}")
                
                # Save good words (words before bad words that weren't marked as bad)
                good_words_this_page = 0
                if bad_indices:
                    for j in range(i, min(i + words_per_page, total_words)):
                        if j not in bad_indices and j < max(bad_indices):
                            good_word = words[j]
                            save_good_word(good_word)
                            good_words_this_page += 1
                            print(f"Added '{good_word}' (word #{j+1}) to words_good.txt")
                
                # Update statistics
                total_bad_words += len(bad_indices)
                total_good_words += good_words_this_page
        else:
            # Last page
            print(f"\nType word numbers separated by spaces or commas (or press Enter to finish):")
            user_input = input().strip()
            if user_input:
                # Parse numbers from input (handle spaces and commas)
                import re
                numbers = re.findall(r'\d+', user_input)
                bad_indices = set()
                for num_str in numbers:
                    try:
                        word_index = int(num_str) - 1  # Convert to 0-based index
                        if 0 <= word_index < total_words:
                            word_to_add = words[word_index]
                            save_bad_word(word_to_add)
                            bad_indices.add(word_index)
                            print(f"Added '{word_to_add}' (word #{num_str}) to words_bad.txt")
                        else:
                            print(f"Invalid word number: {num_str}")
                    except ValueError:
                        print(f"Invalid number: {num_str}")
                
                # Save good words (words before bad words that weren't marked as bad)
                good_words_this_page = 0
                if bad_indices:
                    for j in range(i, min(i + words_per_page, total_words)):
                        if j not in bad_indices and j < max(bad_indices):
                            good_word = words[j]
                            save_good_word(good_word)
                            good_words_this_page += 1
                            print(f"Added '{good_word}' (word #{j+1}) to words_good.txt")
                
                # Update statistics
                total_bad_words += len(bad_indices)
                total_good_words += good_words_this_page
    
    # Display final statistics
    total_reviewed = total_good_words + total_bad_words
    if total_reviewed > 0:
        good_percent = (total_good_words / total_reviewed) * 100
        bad_percent = (total_bad_words / total_reviewed) * 100
        print(f"\nFinal statistics:")
        print(f"  Good: {total_good_words} ({good_percent:.1f}%)")
        print(f"  Bad:  {total_bad_words} ({bad_percent:.1f}%)")
        print(f"  Total reviewed: {total_reviewed}")
        print(f"  Words not reviewed: {total_words - total_reviewed}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python spelling_bee_solver.py T AMNBEJ")
        print("where T is the central letter and AMNBEJ are the surrounding letters")
        sys.exit(1)
    
    # Parse command line arguments
    central_letter = sys.argv[1].strip().lower()
    surrounding_letters = sys.argv[2].strip().lower()
    
    # Validate input
    if len(central_letter) != 1:
        print("Error: Central letter must be a single character")
        sys.exit(1)
    
    if len(surrounding_letters) != 6:
        print("Error: Surrounding letters must be exactly 6 characters")
        sys.exit(1)
    
    # Check for duplicate letters
    all_letters = {central_letter} | set(surrounding_letters)
    if len(all_letters) != 7:
        print("Error: All 7 letters must be unique")
        sys.exit(1)
    
    print(f"Spelling Bee Puzzle:")
    print(f"Central letter: {central_letter.upper()}")
    print(f"All letters: {', '.join(sorted(all_letters)).upper()}")
    print(f"Surrounding letters: {', '.join(sorted(surrounding_letters)).upper()}")
    
    # Load words and filter out bad words
    print("\nLoading dictionary...")
    all_words = load_words(MASTER_WORD_LIST)
    bad_words = load_bad_words("words_bad.txt")
    
    # Remove bad words from consideration
    available_words = all_words - bad_words
    print(f"Loaded {len(all_words)} words from dictionary")
    print(f"Excluded {len(bad_words)} bad words")
    print(f"Considering {len(available_words)} words")
    
    # Find valid Spelling Bee words
    print("\nFinding valid words...")
    valid_words = []
    for word in available_words:
        if is_valid_spelling_bee_word(word, central_letter, all_letters):
            valid_words.append(word)
    
    # Sort words by length (longer words first) and then alphabetically
    valid_words.sort(key=lambda x: (-len(x), x))
    
    # Find pangrams
    pangrams = find_pangrams(valid_words, all_letters)
    
    # Display results
    print(f"\nResults:")
    print(f"Total valid words: {len(valid_words)}")
    print(f"Pangrams found: {len(pangrams)}")
    
    if pangrams:
        print("\nPangrams (words using all 7 letters):")
        for pangram in sorted(pangrams):
            print(f"  {pangram}")
    
    # Display all words paginated
    display_words_paginated(valid_words)

if __name__ == "__main__":
    main() 
