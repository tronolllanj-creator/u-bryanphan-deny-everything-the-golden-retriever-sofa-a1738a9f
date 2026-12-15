"""Copy entry.png to MAKEFUN_OUTPUT_DIR, validate size, print path and bytes."""
import os
import shutil
import sys


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    src_path = os.path.join(script_dir, "entry.png")
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    dst_path = os.path.join(output_dir, "entry.png")
    
    if not os.path.exists(src_path):
        raise ValueError(f"Source file not found: {src_path}")
    
    shutil.copy2(src_path, dst_path)
    
    if not os.path.exists(dst_path):
        raise ValueError(f"Copy failed: {dst_path}")
    
    file_size = os.path.getsize(dst_path)
    if file_size > 1048576:
        raise ValueError(f"File too large: {file_size} bytes (max 1048576)")
    
    print("denial shipped: entry.png", os.path.getsize(dst_path), "bytes")


if __name__ == "__main__":
    main()
