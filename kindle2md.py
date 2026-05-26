#!/usr/bin/env python3
"""
kindle2md: Convert Kindle 'My Clippings.txt' to structured Markdown.
"""
import argparse
import re
from pathlib import Path
from typing import List, Dict


def parse_clippings(file_path: str) -> Dict[str, List[str]]:
    """Parse Kindle clippings file into a dictionary of {book_title: [highlights]}."""
    with open(file_path, 'r', encoding='utf-8-sig') as file:
        content = file.read()
    
    # Split clippings by the separator
    clippings = re.split(r'==========\n', content)
    clippings = [c.strip() for c in clippings if c.strip()]
    
    books = {}
    
    for clipping in clippings:
        lines = clipping.split('\n')
        if len(lines) < 3:
            continue
        
        # Extract book title (first line)
        book_title = lines[0].strip()
        
        # Extract highlight (last line)
        highlight = lines[-1].strip()
        
        if book_title not in books:
            books[book_title] = []
        books[book_title].append(highlight)
    
    return books


def generate_markdown(books: Dict[str, List[str]], output_path: str) -> None:
    """Generate Markdown file from parsed clippings."""
    with open(output_path, 'w', encoding='utf-8') as file:
        for book_title, highlights in books.items():
            file.write(f"# {book_title}\n\n")
            for highlight in highlights:
                file.write(f"- {highlight}\n")
            file.write("\n")


def main():
    parser = argparse.ArgumentParser(description='Convert Kindle clippings to Markdown.')
    parser.add_argument('input', help='Path to My Clippings.txt')
    parser.add_argument('-o', '--output', help='Output Markdown file path', default='output.md')
    args = parser.parse_args()
    
    if not Path(args.input).exists():
        print(f"Error: Input file '{args.input}' not found.")
        return
    
    books = parse_clippings(args.input)
    generate_markdown(books, args.output)
    print(f"Successfully converted clippings to '{args.output}'.")


if __name__ == "__main__":
    main()