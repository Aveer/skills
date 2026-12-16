"""Read-only local inventory. Python 3.10+. No network, deletion or traversal of links."""
import argparse
import collections
import hashlib
import json
import os
from pathlib import Path
import stat
import sys


def unavailable(s):
    # Reparse point, offline, recall on open or recall on data access.
    return stat.S_ISLNK(s.st_mode) or bool(getattr(s, "st_file_attributes", 0) & 0x441400)


def signature(s):
    return s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_nlink


def check_path(p):
    for part in (*reversed(p.parents), p):
        if unavailable(part.lstat()):
            raise OSError("link or offline component")


def digest(p, expected):
    check_path(p)
    before = p.lstat()
    if signature(before) != expected or not stat.S_ISREG(before.st_mode):
        raise OSError("file changed before hashing")
    sha = hashlib.sha256()
    with p.open("rb") as stream:
        if signature(os.fstat(stream.fileno())) != expected:
            raise OSError("identity changed")
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(block)
        if signature(os.fstat(stream.fileno())) != expected:
            raise OSError("file changed during hashing")
    return sha.hexdigest()


def inventory(roots, exclusions, minimum, duplicates):
    ignored = [Path(os.path.abspath(x)) for x in exclusions]
    seen_dirs, seen_files = set(), {}
    sizes = collections.defaultdict(list)
    issues, skipped, totals = [], collections.Counter(), []
    for arg in roots:
        root = Path(os.path.abspath(arg))
        row = dict(root=str(root), files=0, logical_bytes=0, latest_mtime_ns=0)
        totals.append(row)
        try:
            if any(root.is_relative_to(x) for x in ignored):
                raise OSError("excluded root")
            check_path(root)
            if not root.is_dir():
                raise OSError("directory required")
            dev = root.stat().st_dev
        except OSError as err:
            issues.append([str(root), str(err)])
            continue
        stack = [root]
        while stack:
            folder = stack.pop()
            try:
                ds = folder.lstat()
                if unavailable(ds) or ds.st_dev != dev or not stat.S_ISDIR(ds.st_mode):
                    skipped["boundary"] += 1
                    continue
                key = (ds.st_dev, ds.st_ino) if ds.st_ino else folder
                if key in seen_dirs:
                    skipped["overlap"] += 1
                    continue
                seen_dirs.add(key)
                with os.scandir(folder) as entries:
                    for ent in entries:
                        p = Path(ent.path)
                        try:
                            if p in ignored:
                                skipped["excluded"] += 1
                                continue
                            s = p.lstat()
                            if unavailable(s) or s.st_dev != dev:
                                skipped["boundary"] += 1
                            elif stat.S_ISDIR(s.st_mode):
                                stack.append(p)
                            elif stat.S_ISREG(s.st_mode):
                                row["latest_mtime_ns"] = max(row["latest_mtime_ns"], s.st_mtime_ns)
                                row["files"] += 1
                                row["logical_bytes"] += s.st_size
                                if duplicates and s.st_size >= minimum:
                                    if not s.st_ino or s.st_nlink > 1:
                                        skipped["hardlink_or_unknown_id"] += 1
                                        continue
                                    identity = (s.st_dev, s.st_ino)
                                    if identity in seen_files:
                                        skipped["alias"] += 1
                                        continue
                                    seen_files[identity] = p
                                    sizes[s.st_size].append((p, signature(s)))
                            else:
                                skipped["special"] += 1
                        except OSError as err:
                            issues.append([str(p), str(err)])
            except OSError as err:
                issues.append([str(folder), str(err)])
    groups = []
    for size, candidates in sizes.items():
        if len(candidates) < 2:
            continue
        by_hash = collections.defaultdict(list)
        for p, expected in candidates:
            try:
                by_hash[digest(p, expected)].append(str(p))
            except OSError as err:
                issues.append([str(p), str(err)])
        for hash_value, paths in by_hash.items():
            if len(paths) > 1:
                groups.append(dict(bytes_each=size, sha256=hash_value, paths=sorted(paths)))
    groups.sort(key=lambda g: g["bytes_each"] * (len(g["paths"]) - 1), reverse=True)
    return dict(roots=totals, duplicates=groups, skipped=dict(skipped), errors=issues)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roots", nargs="+")
    parser.add_argument("--exclude", action="append", default=[])
    parser.add_argument("--duplicates", action="store_true")
    parser.add_argument("--min-bytes", type=int, default=1)
    args = parser.parse_args()
    if args.min_bytes < 1:
        parser.error("--min-bytes must be positive")
    for p in args.roots + args.exclude:
        if p.startswith(("\\\\", "//")) or ".." in Path(p).parts:
            parser.error("Use a local path without parent traversal")
    result = inventory(args.roots, args.exclude, args.min_bytes, args.duplicates)
    print(json.dumps(result, indent=2))
    return 2 if result["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
