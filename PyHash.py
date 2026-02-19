# ==============================================================================
# PROJECT    : PyHash
# VERSION    : 1.0.0
# AUTHOR     : CamH404
# SIGNATURE  : 0xDEADBEEF
# DESCRIPTION: Forensic-grade batch hashing for digital integrity.
# ==============================================================================
import hashlib
import argparse
import os
import sys

def print_banner():
        banner = """
        ---------------------------
        [ PyHash v1.0 ]
        ---------------------------
        """
        print(banner)

def calculate_hash(filepath, algorithm):
    try:
        hash_func = hashlib.new(algorithm)
        with open(filepath, 'rb') as f:
            for chunk in iter(lambda: f.read(65536), b""):
                hash_func.update(chunk)
        return hash_func.hexdigest()
    except Exception as e:
        return f"Exception: {e}"

def main():

    print_banner()
    parser = argparse.ArgumentParser(description="CLI Batch Hashing Tool - Forensic-grade integrity checks for files and directories.", epilog="Independent thought shall prevail. At all costs. - CamH404")
    
    # Arguments
    parser.add_argument("path", help="Path to file or directory")
    parser.add_argument("-a", "--algo", choices=['md5', 'sha1', 'sha256'], 
                        default='sha256', help="Algorithm (default: sha256)")

    args = parser.parse_args()

    # Collect files
    files_to_process = []
    if os.path.isfile(args.path):
        files_to_process.append(args.path)
    elif os.path.isdir(args.path):
        for root, _, files in os.walk(args.path):
            for name in files:
                files_to_process.append(os.path.join(root, name))
    else:
        print(f"Path not found: {args.path}")
        sys.exit(1)

    print(f"{'FILENAME':<40} | {args.algo.upper()} HASH")
    print("-" * 80)

    for file_path in files_to_process:
        file_hash = calculate_hash(file_path, args.algo)
        
        short_name = (file_path[:37] + '...') if len(file_path) > 40 else file_path
        print(f"{short_name:<40} | {file_hash}")

if __name__ == "__main__":
    main()