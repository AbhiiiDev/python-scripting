from pathlib import Path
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

if __name__=="__main__":
    print(get_category(Path("a.txt")))
    print(get_category(Path("a.zip")))
    print(get_category(Path("a.py")))
    print(get_category(Path("a.JPEG")))