#!/usr/bin/env python3
"""
Simple repository indexer.

Usage:
  python index_repo.py                # prints file list and count
  python index_repo.py --path subdir  # index a subdir
  python index_repo.py --json out.json  # write JSON index to out.json
"""
import os
import json
import argparse

def index(path='.'):
    files = []
    for root, dirs, filenames in os.walk(path):
        # skip .git if present
        if '.git' in dirs:
            dirs.remove('.git')
        for fn in filenames:
            rel = os.path.relpath(os.path.join(root, fn), path)
            files.append(rel)
    files.sort()
    return files

def main():
    p = argparse.ArgumentParser(description="Index files in a repository.")
    p.add_argument('--path', '-p', default='.', help='Path to index (default: current directory)')
    p.add_argument('--json', '-j', default=None, help='Write JSON index to file')
    args = p.parse_args()

    files = index(args.path)
    data = {
        'root': os.path.abspath(args.path),
        'count': len(files),
        'files': files
    }

    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        print(f"Wrote index to {args.json} ({len(files)} files)")
    else:
        for f in files:
            print(f)
        print(f"\nTotal files: {len(files)}")

if __name__ == '__main__':
    main()
