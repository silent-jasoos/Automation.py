# Python Automation Toolkit

Small projects written while learning automation.

| Project | What it does |
|---|---|
| `file-analyzer` | Counts lines, words and characters (reliable for `.txt` files only) and appends results to `result.txt` |
| `file-organizer` | Sorts files into folders by type (Windows) |
| `music-sorter` | Moves `.mp3` files into a `Music` folder |
| `project-folder-setup` | Creates `logs`, `src` and `assets` under `C:\Desktop\Project` |
| `school-folder-setup` | Creates subject folders under `C:\Desktop\School` |
| `bulk-email-sender-web` | Experimental, untested web page for sending email to a list |

## How to run

The Python scripts need Python 3. Run one from the folder you want it to work on:

```bash
python path/to/script.py
```

For the web prototype, open `html_based_email_automation.html` in a browser.

## Warnings

- The organizer and music sorter move real files. Try them on a test folder first.
- The setup scripts overwrite existing `README.txt` or `notes.txt` files at their target paths.
- The web email sender passes your Gmail address and app password to a third-party script (smtpjs.com). **Do not enter real credentials.**
- Only email people who have a reason to hear from you.
