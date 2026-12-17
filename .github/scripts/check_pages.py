#!/usr/bin/env python3
"""Fail if the blog page, feed or sitemap link to a blog post that doesn't exist.

Checks the live site, and each queued day's blog.html / feed.xml / sitemap.xml
against the posts that will exist by that day. A failed run makes GitHub email
you, so a missing post is caught the day it happens.
"""
import re
import sys
from pathlib import Path

ROOT = Path.cwd()
QUEUE = ROOT / "_queue"
LINK = re.compile(r'(?:href="|<loc>https://faybrink\.github\.io/|<link>https://faybrink\.github\.io/)(blog-[a-z0-9-]+\.html)')
INDEX = ("blog.html", "feed.xml", "sitemap.xml")

days = sorted(p.name for p in QUEUE.iterdir() if p.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.name)) if QUEUE.exists() else []
published = set((QUEUE / "published.txt").read_text().split()) if (QUEUE / "published.txt").exists() else set()

def exists_by(page, day=None):
    if (ROOT / page).exists():
        return True
    return any((QUEUE / d / page).exists() for d in days if day is None or d <= day)

problems = []
for name in INDEX:
    f = ROOT / name
    if f.exists():
        for page in sorted(set(LINK.findall(f.read_text(encoding="utf-8", errors="ignore")))):
            if not (ROOT / page).exists():
                problems.append(f"live {name} links to {page}, which isn't on the site")
for d in days:
    if d in published:
        continue
    for name in INDEX:
        f = QUEUE / d / name
        if f.exists():
            for page in sorted(set(LINK.findall(f.read_text(encoding="utf-8", errors="ignore")))):
                if not exists_by(page, d):
                    problems.append(f"queued {d}/{name} links to {page}, which isn't on the site or queued by {d}")

if problems:
    print(f"::error::{len(problems)} link(s) point to blog posts that don't exist:")
    for p in problems:
        print(f"::error::{p}")
    sys.exit(1)
print("Every blog card, feed item and sitemap entry has a page behind it.")
