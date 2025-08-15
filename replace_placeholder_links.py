#!/usr/bin/env python3
"""
Replace dead via.placeholder.com links in HTML files with working placehold.co versions.
"""

import pandas as pd
from pathlib import Path

# SETTINGS
PICKLE_FILE = Path("courseware_links_status_placeholder_fixed.pkl")
HTML_ROOT = Path("pages")  # root folder containing your HTML content

def main():
    if not PICKLE_FILE.exists():
        raise FileNotFoundError(f"Pickle file not found: {PICKLE_FILE}")

    df = pd.read_pickle(PICKLE_FILE)

    # Only rows where a migration occurred
    migrated_rows = df[df['url'] != df['url_migrated']]

    print(f"Found {len(migrated_rows)} placeholder links to update.")

    for _, row in migrated_rows.iterrows():
        old_url = row['url']
        new_url = row['url_migrated']
        source_files = row['source_files'].split("; ")

        for src_file in source_files:
            file_path = Path(src_file)
            if not file_path.exists():
                print(f"⚠️ Skipping missing file: {file_path}")
                continue
            if not file_path.is_file():
                continue
            if not str(file_path).startswith(str(HTML_ROOT)):
                # Skip files outside the HTML root
                continue

            # Read and replace
            text = file_path.read_text(encoding="utf-8")
            if old_url in text:
                text = text.replace(old_url, new_url)
                file_path.write_text(text, encoding="utf-8")
                print(f"✅ Updated: {file_path}")
            else:
                print(f"ℹ️ No match found in: {file_path}")

    print("\nDone. Review changes with `git diff` before committing.")

if __name__ == "__main__":
    main()
