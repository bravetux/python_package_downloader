# Import necessary modules
import subprocess  # For running pip commands to download packages
import concurrent.futures  # For parallel execution using threads
import os  # For file and directory operations
import glob  # For pattern matching in file names
from tqdm import tqdm  # For displaying progress bars

# Define paths for requirements file, download directory, and progress tracking file
requirements_path = "C:\\Temp\\req.txt"
download_dir = "C:\\Temp\\python_packages"
progress_file = "C:\\Temp\\download_progress.txt"

# Create the download directory if it doesn't already exist
os.makedirs(download_dir, exist_ok=True)

# Function to load the last saved progress (line number from which to resume)
def load_progress():
    if os.path.exists(progress_file):
        with open(progress_file, "r") as f:
            try:
                return int(f.read().strip())  # Read and convert line number to integer
            except ValueError:
                return 1  # If file is corrupted or empty, start from line 1
    return 1  # If progress file doesn't exist, start from line 1

# Function to save the current progress (line number)
def save_progress(line_number):
    with open(progress_file, "w") as f:
        f.write(str(line_number))  # Write the line number to the file

# Read the package list from the requirements file, skipping comments and empty lines
start_line = load_progress()
with open(requirements_path, "r") as f:
    all_lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    packages = all_lines[start_line - 1:]  # Slice the list to resume from saved progress

# Function to check if a package is already downloaded (either .whl or .tar.gz format)
def is_package_downloaded(package):
    pattern_whl = os.path.join(download_dir, f"{package.replace('==', '-')}*.whl")
    pattern_tar = os.path.join(download_dir, f"{package.replace('==', '-')}*.tar.gz")
    return bool(glob.glob(pattern_whl) or glob.glob(pattern_tar))  # Return True if any match

# Function to download a single package
def download_package(index_package):
    index, package = index_package
    if is_package_downloaded(package):
        print(f"Skipping {package} (already downloaded).")
        save_progress(index + 1)  # Save progress even if skipped
        return

    try:
        # Run pip download command silently
        subprocess.run(
            ["pip", "download", package, "-d", download_dir],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
        save_progress(index + 1)  # Save progress after successful download
    except subprocess.CalledProcessError:
        print(f"Skipping {package} due to error.")  # Handle download errors gracefully
        save_progress(index + 1)  # Save progress even if failed

# Use ThreadPoolExecutor to download packages in parallel with a progress bar
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
    indexed_packages = list(enumerate(packages, start=start_line))  # Pair index with package
    list(tqdm(executor.map(download_package, indexed_packages), total=len(indexed_packages), desc="Downloading packages"))
