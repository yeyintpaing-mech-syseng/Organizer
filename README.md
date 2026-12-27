# File Organizer

A simple Python command-line tool that sorts the files in a folder into subfolders by type, such as Images, Documents and Code. It shows a preview first, so nothing moves until you say so.

## Example

```
$ python Organizer.py test_folder
holiday.jpg  ->  Images/holiday.jpg
notes.txt    ->  Documents/notes.txt
script.py    ->  Code/script.py
song.mp3     ->  Audio/song.mp3

Preview only: 4 file(s) would be moved. Add --apply to do it.
```

## Categories

| Folder | Examples |
|---|---|
| Images | .jpg, .png, .gif |
| Documents | .pdf, .docx, .txt |
| Spreadsheets | .xlsx, .csv |
| Presentations | .pptx |
| Audio | .mp3, .wav |
| Video | .mp4, .mkv |
| Archives | .zip, .rar, .7z |
| Code | .py, .js, .html |
| Other | everything else |

To add a type, edit the `CATEGORIES` dictionary in `Organizer.py`.
