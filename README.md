# Python Package Downloader

This Python script automates the downloading of Python packages listed in a requirements file using `pip`. It supports resuming from the last progress, uses multithreading for faster downloads, and displays a progress bar for user feedback.

## Features

- Reads packages from a requirements file (`req.txt`)
- Downloads packages using `pip download`
- Saves downloaded packages to a specified directory
- Skips already downloaded packages
- Tracks progress and resumes from the last downloaded package
- Uses multithreading for concurrent downloads
- Displays a progress bar using `tqdm`

## Requirements

- Python 3.x
- `tqdm` module (install via `pip install tqdm`)

## Usage

1. Create a requirements file at `C:\\Temp\\req.txt` with package names (one per line).
2. Run the script. It will:
   - Create the download directory `C:\\Temp\\python_packages` if it doesn't exist.
   - Download packages listed in the requirements file.
   - Save progress to `C:\\Temp\\download_progress.txt` to allow resuming.

## Notes

- The script skips lines starting with `#` in the requirements file.
- It checks for `.whl` and `.tar.gz` files to determine if a package is already downloaded.
- Errors during download are handled gracefully, and progress is saved regardless.

## License

This script is provided as-is for educational and automation purposes.


print("README.md file has been created successfully.")

