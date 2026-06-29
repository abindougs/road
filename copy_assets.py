import os
import shutil

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "images")
DST_DIR = os.path.join(BASE_DIR, "images")

def main():
    print(f"Creating destination directory: {DST_DIR}")
    os.makedirs(DST_DIR, exist_ok=True)
    
    if not os.path.exists(SRC_DIR):
        print(f"Error: Source directory {SRC_DIR} does not exist.")
        return
        
    copied_count = 0
    for filename in os.listdir(SRC_DIR):
        if filename.endswith(".png"):
            src_path = os.path.join(SRC_DIR, filename)
            dst_path = os.path.join(DST_DIR, filename)
            print(f"Copying {filename}...")
            shutil.copy2(src_path, dst_path)
            copied_count += 1
            
    print(f"Success: Copied {copied_count} images from source to destination.")

if __name__ == '__main__':
    main()
