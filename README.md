# 🗂️ Downloads Organizer

A lightweight Python script that auto-sorts your Downloads folder (or any folder) into categorized subfolders.

## Categories

| Folder        | Extensions                                                        |
|---------------|-------------------------------------------------------------------|
| Images        | jpg, jpeg, png, gif, bmp, tiff, svg, webp                        |
| Documents     | pdf, doc, docx, txt, rtf, pages, odt, ppt, pptx, xls, xlsx, csv |
| Archives      | zip, rar, 7z, tar, gz                                            |
| Audio         | mp3, wav, aac, flac, m4a                                         |
| Video         | mp4, mov, avi, mkv, wmv                                          |
| Applications  | dmg, pkg, app                                                    |
| Code          | py, js, html, css, json, md, ts, sh                              |
| Others        | everything else                                                  |

## Usage

```bash
# Organize ~/Downloads (default)
python3 organizer.py

# Organize a specific folder
python3 organizer.py ~/Desktop

# Dry run — preview what would happen without moving anything
python3 organizer.py --dry-run
```

### macOS Quick Launch

Double-click **`Organize Downloads.command`** to run the organizer on your Downloads folder instantly. No terminal required.

## Features

- **Dry-run mode** — see what would happen before committing
- **Duplicate handling** — appends `_1`, `_2`, etc. instead of overwriting
- **Hidden file safe** — ignores dotfiles
- **Zero dependencies** — stdlib only (Python 3)

## License

MIT
