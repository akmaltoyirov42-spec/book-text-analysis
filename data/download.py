"""
grabs the plain-text of Alice's Adventures in Wonderland from Project Gutenberg.
public domain, no api key needed. swap the URL for any other Gutenberg book.
"""
import urllib.request
from pathlib import Path

OUT = Path(__file__).parent / "alice.txt"
URL = "https://www.gutenberg.org/files/11/11-0.txt"

if OUT.exists():
    print(f"already have it: {OUT}")
else:
    print("downloading Alice in Wonderland...")
    urllib.request.urlretrieve(URL, OUT)
    print(f"saved -> {OUT}  ({OUT.stat().st_size // 1024} KB)")
