import shutil
import subprocess
from pathlib import Path

TEMP_FOLDER = Path("/tmp/roskakori.at/")
SITE_FOLDER = Path(__file__).resolve().parent.parent / "site"


def main():
    subprocess.run(["zensical", "build", "--clean"], cwd=SITE_FOLDER.parent, check=True)
    shutil.rmtree(TEMP_FOLDER, ignore_errors=True)
    shutil.copytree(SITE_FOLDER, TEMP_FOLDER)
    print(f"Built files are located in {TEMP_FOLDER}.")


if __name__ == "__main__":
    main()
