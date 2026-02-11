from pathlib import Path 
import shutil
import logging

logging.basicConfig(
    filename="file_automation.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def create_new_dir():
    desktop = Path.home() / 'Desktop'
    folders = [
        desktop / 'input_messy',
        desktop / 'organized_output',
        desktop / 'backup_files'
    ]
    
    for folder in folders:
        folder.mkdir(exist_ok=True)
 
def organise_files():
    desktop = Path.home() / 'Desktop'
    input_dir = desktop / 'input_messy'
    output_dir = desktop / 'organized_output'
    backup_dir = desktop / 'backup_files'

    file_categories = {
    "Documents": [".pdf", ".txt"],
    "Images": [".png", ".jpeg"]
    }
    for file in input_dir.iterdir():
        if file.is_file():
            moved = False

            for category, extensions in file_categories.items():
                if file.suffix.lower() in extensions:
                    destination = output_dir / category
                    destination.mkdir(exist_ok=True)
                    shutil.move(str(file), destination / file.name)
                    logging.info(f'moved {file.name} to {destination}')
                    
                    moved = True
                    break
                
            if not moved:
                shutil.move(str(file),  backup_dir / file.name)
                logging.warning(f'moved {file.name} to backup folder')
                

def main():
    create_new_dir()
    organise_files()


if __name__ == "__main__":
    main()
