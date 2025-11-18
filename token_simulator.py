#!/usr/bin/env python3
"""
Script to simulate tokenization speed by printing text at a specified tokens-per-second rate.
Usage: python token.py <tokens_per_second>
Example: python token.py 10  (for 10 tokens per second)
"""

import sys
import time
import argparse

# Famous speech: Martin Luther King Jr.'s "I Have a Dream" (excerpt)
TEXT_BLOB = """
I have a dream that one day this nation will rise up and live out the true meaning of its creed: 
We hold these truths to be self-evident, that all men are created equal. I have a dream that one 
day on the red hills of Georgia, the sons of former slaves and the sons of former slave owners 
will be able to sit down together at the table of brotherhood. I have a dream that one day even 
the state of Mississippi, a state sweltering with the heat of injustice, sweltering with the heat 
of oppression, will be transformed into an oasis of freedom and justice. I have a dream that my 
four little children will one day live in a nation where they will not be judged by the color of 
their skin but by the content of their character. I have a dream today. I have a dream that one 
day, down in Alabama, with its vicious racists, with its governor having his lips dripping with 
the words of interposition and nullification, one day right there in Alabama little black boys 
and black girls will be able to join hands with little white boys and white girls as sisters and 
brothers. I have a dream today.
"""

# Heuristic: 1 word ≈ 1.3 tokens (common approximation for English text)
TOKENS_PER_WORD = 1.3

def print_at_token_rate(text, tokens_per_second):
    """
    Print text at a specified tokens-per-second rate.
    
    Args:
        text: The text to print
        tokens_per_second: Target tokens per second
    """
    words = text.split()
    
    # Calculate delay between words based on tokens per second
    # If 1 word = 1.3 tokens, then words_per_second = tokens_per_second / 1.3
    words_per_second = tokens_per_second / TOKENS_PER_WORD
    delay_per_word = 1.0 / words_per_second if words_per_second > 0 else 0
    
    print(f"Simulating {tokens_per_second} tokens/second (~{words_per_second:.2f} words/second)")
    print(f"Delay per word: {delay_per_word:.4f} seconds")
    print(f"Total words: {len(words)}, Estimated tokens: {int(len(words) * TOKENS_PER_WORD)}")
    print("\n" + "="*80)
    print("Starting text output...")
    print("="*80 + "\n")
    
    start_time = time.time()
    
    for i, word in enumerate(words):
        print(word, end=' ', flush=True)
        
        if i < len(words) - 1:  # Don't sleep after the last word
            time.sleep(delay_per_word)
    
    elapsed_time = time.time() - start_time
    actual_tokens = len(words) * TOKENS_PER_WORD
    actual_rate = actual_tokens / elapsed_time if elapsed_time > 0 else 0
    
    print(f"\n\n{'='*80}")
    print(f"Completed in {elapsed_time:.2f} seconds")
    print(f"Actual rate: {actual_rate:.2f} tokens/second")
    print(f"Target rate: {tokens_per_second} tokens/second")
    print("="*80)

def main():
    parser = argparse.ArgumentParser(
        description='Print text at a specified tokenization rate (tokens per second)',
        epilog='Example: python token.py 10  # for 10 tokens per second'
    )
    parser.add_argument(
        'tokens_per_second',
        type=float,
        help='Target tokens per second (e.g., 10, 25, 50)'
    )
    
    args = parser.parse_args()
    
    if args.tokens_per_second <= 0:
        print("Error: tokens_per_second must be positive", file=sys.stderr)
        sys.exit(1)
    
    print_at_token_rate(TEXT_BLOB.strip(), args.tokens_per_second)

if __name__ == "__main__":
    main()

