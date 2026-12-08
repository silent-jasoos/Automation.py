# File Analyzer

Counts lines, words and characters, and finds the most repeated word, in files in the current folder. Results are appended to `result.txt`.

## How to run

Requires Python 3.

```bash
python file_analyzer.py
```

## Limitations

It reads files as plain text, so results are reliable for `.txt` files only. `.pdf`, `.docx` and `.pptx` are opened but their counts will not be meaningful.
