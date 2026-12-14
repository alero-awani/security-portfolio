"""Decode the C2 beacon that budget-report.exe sends to mbaquyahcn.biz.

The POST body has three fields:
  a = the cipher key: two 26-letter alphabets "plain:cipher", URL-encoded twice
  b = the victim info, encrypted with that key, URL-encoded once
  c = a second encrypted field (same key)

Usage:  python3 -I decode_beacon.py <file with the POST body, e.g. http_20261105_073533.txt>
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

body = Path(sys.argv[1]).read_text(encoding="latin-1")
fields = dict(re.findall(r"(?:^|&|\s)([abc])=([^&\s]*)", body))

key = unquote(unquote(fields["a"]))
plain, cipher = key.split(":")
print("a (key):", plain, ":", cipher)

# Each letter of b/c is found in the cipher alphabet and replaced with the
# letter at the same position in the plain alphabet; other characters stay.
table = str.maketrans(cipher, plain)
for name in ("b", "c"):
    if name in fields:
        print(f"{name} (decoded):", unquote(fields[name]).translate(table))
