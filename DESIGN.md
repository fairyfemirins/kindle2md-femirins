# Kindle Highlights to Markdown: Design Document

## Problem Statement
Kindle users accumulate highlights in `My Clippings.txt`, but this file is unstructured and difficult to use for note-taking or knowledge management. A tool to convert these highlights into structured Markdown enables better integration with tools like Obsidian, Notion, or Logseq.

## Solution Overview
`kindle2md` parses `My Clippings.txt` and generates a Markdown file with:
- Book titles as headings.
- Highlights as bullet points.

## Implementation Details
### Parser Logic
1. **Separator Handling**: Split the file by `==========` to isolate individual clippings.
2. **Line Extraction**: The first line is the book title; the last line is the highlight.
3. **Grouping**: Highlights are grouped by book title in a dictionary.

### Edge Cases
- **Empty Clippings**: Skipped if fewer than 3 lines.
- **Encoding**: Uses `utf-8-sig` to handle BOM characters.
- **Duplicate Highlights**: Preserved as-is (Kindle may duplicate highlights).

### Output Format
- **Markdown**: Book titles as `# Heading`, highlights as `- Bullet`.
- **Metadata**: Optional future extension (location, date).

## Future Work
- **Obsidian/Notion Sync**: Direct integration with note-taking apps.
- **Metadata Support**: Include location and date in output.
- **GUI**: Tkinter or web interface for non-technical users.

## License
MIT