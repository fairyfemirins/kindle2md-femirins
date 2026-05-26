# kindle2md

Convert Kindle's `My Clippings.txt` file into structured Markdown notes.

## Features
- Parses `My Clippings.txt` into book titles and highlights.
- Groups highlights by book.
- Generates clean Markdown output.

## Installation
```bash
pip install --user .
```

## Usage
```bash
python kindle2md.py /path/to/My\ Clippings.txt -o output.md
```

## Example
### Input (`My Clippings.txt`)
```
Sample Book 1 (Author Name)
- Your Highlight on Location 123-124 | Added on Tuesday, May 26, 2026 10:00:00 AM

This is a sample highlight.
==========
```

### Output (`output.md`)
```markdown
# Sample Book 1 (Author Name)

- This is a sample highlight.
```

## Technical Architecture
1. **Parser**: Splits `My Clippings.txt` by the `==========` separator.
2. **Extractor**: Uses regex to extract book titles and highlights.
3. **Generator**: Writes structured Markdown with book titles as headings.

## License
MIT