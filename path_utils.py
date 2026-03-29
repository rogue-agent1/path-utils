#!/usr/bin/env python3
"""Path manipulation utilities. Zero dependencies."""
import os, sys

def normalize(path):
    return os.path.normpath(os.path.expanduser(os.path.expandvars(path)))

def join(*parts):
    return os.path.join(*parts)

def split_all(path):
    parts = []
    while True:
        head, tail = os.path.split(path)
        if tail: parts.append(tail)
        elif head and head != path:
            parts.append(head); break
        else:
            if head: parts.append(head)
            break
        path = head
    return list(reversed(parts))

def common_prefix(*paths):
    if not paths: return ""
    parts = [split_all(normalize(p)) for p in paths]
    common = []
    for i in range(min(len(p) for p in parts)):
        if all(p[i] == parts[0][i] for p in parts):
            common.append(parts[0][i])
        else: break
    return os.path.join(*common) if common else ""

def relative(path, base):
    return os.path.relpath(normalize(path), normalize(base))

def glob_match(pattern, path):
    import fnmatch
    return fnmatch.fnmatch(os.path.basename(path), pattern)

def find(root, pattern="*", file_type=None, max_depth=None):
    results = []
    root = normalize(root)
    root_depth = root.count(os.sep)
    for dirpath, dirs, files in os.walk(root):
        if max_depth is not None:
            depth = dirpath.count(os.sep) - root_depth
            if depth >= max_depth:
                dirs.clear(); continue
        if file_type in (None, "f"):
            for f in files:
                if glob_match(pattern, f):
                    results.append(os.path.join(dirpath, f))
        if file_type in (None, "d"):
            for d in dirs:
                if glob_match(pattern, d):
                    results.append(os.path.join(dirpath, d))
    return results

def ensure_dir(path):
    os.makedirs(normalize(path), exist_ok=True)
    return normalize(path)

def ext(path):
    return os.path.splitext(path)[1]

def stem(path):
    return os.path.splitext(os.path.basename(path))[0]

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="Path utils")
    p.add_argument("path")
    p.add_argument("-f", "--find", metavar="PATTERN")
    args = p.parse_args()
    if args.find:
        for f in find(args.path, args.find)[:20]:
            print(f)
    else:
        path = normalize(args.path)
        print(f"Normalized: {path}")
        print(f"Stem: {stem(path)}")
        print(f"Extension: {ext(path)}")
        print(f"Parts: {split_all(path)}")
