from pathlib import Path
def count_files_by_extension(folder:Path) -> dict[str,int]:
    counts={}
    for item in folder.iterdir():
        ext=item.suffix.lower() or "(none)"
        if not item.is_file():
            continue
        counts[ext]=counts.get(ext,0)+1 
    return counts
          

if __name__ == "__main__":
    final_counts={}
    folder = Path.home() / "Documents"
    if folder.exists():
        final_counts=count_files_by_extension(folder=folder)
        # print(final_counts)
        result=sorted(final_counts.items(),key=lambda pair:pair[1],reverse=True)
        for ext, n in result:
         print(f"{ext}: {n}")
    else:
        print("Folder doesn't exists")