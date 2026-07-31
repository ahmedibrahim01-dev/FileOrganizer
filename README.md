# File Organizer

A Python automation tool that organizes files by their extensions.

## Features

- Move files
- Copy files
- Custom folders using config.json
- Logging
- Error handling
- Summary after execution

## Requirements

- Python 3.x

## How to Run

```bash
python main.py
```

## Example

Input:

TestInput/

├── photo.jpg

├── book.pdf

└── file.zip

Output:

TestOutput/

├── Images

│   └── photo.jpg

├── Pdfs

│   └── book.pdf

└── Others

    └── file.zip

## Configuration

File types are controlled through config.json:

{
    ".jpg": "Images",
    ".pdf": "Pdfs",
    ".docx": "Documents"
}    