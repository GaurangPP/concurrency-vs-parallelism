"""
Concurrency Demo — Threading with I/O-bound work

This script fetches multiple web pages and compares:
  1. Sequential (one at a time)
  2. Concurrent with threading (all at once)

Threading shines for I/O-bound tasks because threads release
the GIL while waiting for network responses.
"""

import threading
import time
import urllib.request


URLS = [
    "https://www.python.org",
    "https://docs.python.org",
    "https://peps.python.org",
    "https://pypi.org",
    "https://github.com",
]


def fetch_url(url):
    """Fetch a single URL and return its size in bytes."""
    response = urllib.request.urlopen(url, timeout=10)
    data = response.read()
    print(f"  Fetched {url} — {len(data)} bytes")
    return len(data)


# ──────────────────────────────────────────────
# Part 1: Sequential fetching
# ──────────────────────────────────────────────
print("=" * 50)
print("SEQUENTIAL")
print("=" * 50)

start = time.perf_counter()

for url in URLS:
    fetch_url(url)

sequential_time = time.perf_counter() - start
print(f"\nSequential took: {sequential_time:.2f}s\n")


# ──────────────────────────────────────────────
# Part 2: Concurrent fetching with threads
# ──────────────────────────────────────────────
print("=" * 50)
print("CONCURRENT (threading)")
print("=" * 50)

start = time.perf_counter()

# TODO 1: Create a list to hold your thread objects
# ???

# TODO 2: Loop through URLS — for each URL, create a Thread
#          that calls fetch_url with that URL, then start it.
#          Append each thread to your list.
# for url in URLS:
#     ???

# TODO 3: Wait for ALL threads to finish (join each one)
# for t in ???:
#     ???

threaded_time = time.perf_counter() - start
print(f"\nThreaded took:    {threaded_time:.2f}s")
print(f"Sequential took:  {sequential_time:.2f}s")
print(f"Speedup:          {sequential_time / threaded_time:.1f}x")
