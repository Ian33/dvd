import os
import shutil
from pathlib import Path

def copy_dvd_files(dvd_path, output_dir):
    """Copy DVD files directly (works for unencrypted DVDs)"""
    video_ts = os.path.join(dvd_path, 'VIDEO_TS')
    
    if not os.path.exists(video_ts):
        print("VIDEO_TS folder not found")
        return
    
    os.makedirs(output_dir, exist_ok=True)
    
    # Copy all VOB files
    for file in os.listdir(video_ts):
        if file.endswith('.VOB') or file.endswith('.IFO') or file.endswith('.BUP'):
            src = os.path.join(video_ts, file)
            dst = os.path.join(output_dir, file)
            print(f"Copying {file}...")
            shutil.copy2(src, dst)
    
    print(f"DVD files copied to {output_dir}")

# Usage
#copy_dvd_files('D:', "dvd")
# Windows - replace E: with your external drive letter
copy_dvd_files('D:', 'F:\DVD')