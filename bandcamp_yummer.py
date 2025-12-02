import os
import sys
import subprocess
from pathlib import Path
import bandcamp_dl

def setup_data(playlist, direction):
    print("----------")
    print(f"Playlist: {playlist}")
    print(f"Directory: {direction}")
    print("----------\n")

    try:
        Path(direction).mkdir(parents=True, exist_ok=True)

        config_dir = Path.home() / '.bandcamp-dl'
        config_dir.mkdir(parents=True, exist_ok=True)

        command = [
            sys.executable, "-m", "bandcamp_dl",
            "--base-dir", direction,
            "--template", "%{artist}/%{album}/%{track} - %{title}",
            playlist
        ]

        print(f"Executing command: {' '.join(command)}")
        print("-" * 50)

        result = subprocess.run(command, capture_output=True, text=True)

        if result.returncode == 0:
            print("Successfully downloaded!")
            if result.stdout:
                print("Output:", result.stdout)
        else:
            print("Error occurred!")
            if result.stderr:
                print("Error details:", result.stderr)
            if result.stdout:
                print("Output:", result.stdout)

    except Exception as e:
        print(f"ERROR: {str(e)}")

def main():
    print("Bandcamp Downloader")
    print("-" * 20)

    playlist = input("Enter playlist/album link\n>> ").strip()
    default_dir = os.path.join(os.getcwd(), "downloads")
    direction = input(f"Enter directory to save (default: {default_dir})\n>> ").strip()
    if not direction:
        direction = default_dir

    setup_data(playlist, direction)

if __name__ == '__main__':
    main()