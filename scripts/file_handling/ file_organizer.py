from pathlib import Path
import shutil
CATEGORIES={
    "Images":[".jpg", ".jpeg", ".png"],
    "Documents":[".pdf",".txt",".docx"],
    "Code":[".js",".py",".jsx"],
    "Zip":[".zip"]
}

def get_category(path:Path) -> str:
    ext=path.suffix.lower()
    for cat,extension in CATEGORIES.items():
        if ext in extension:
            return cat
    return "Other"

def organize(folder: Path, dry_run: bool = True) -> None:
    skipped=0
    moved=0
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        category=get_category(item)
        dest_folder=folder/category
        dest=dest_folder/item.name
        if dest.exists():
            skipped+=1
            print(f"Skipped {item.name}")
            continue
        else:
            if dry_run:
                moved+=1
                print(f"Moved {item.name}")
                continue
            else:
                dest_folder.mkdir(exist_ok=True)
                shutil.move(item,dest)
                moved=moved+1
    print(f"Moved: {moved} Skipped: {skipped}")
if __name__=="__main__":
    organize(Path.home()/"Dev/PythonScripting/sandbox",dry_run=False)
