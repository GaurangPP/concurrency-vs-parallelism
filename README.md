# Concurrency vs Parallelism in Python

Hands-on demo showing when concurrency helps and why true parallelism matters.

## Requirements

- Python 3.6+ (both demos work on any modern Python version)

Verify with:
```bash
python3 --version
```

No pip install needed — everything uses the standard library.

## Files

| File | Description |
|------|-------------|
| `concurrency_starter.py` | **Start here** — incomplete threading demo (I/O-bound). Fill in the TODOs. |
| `concurrency_complete.py` | Complete reference for the concurrency demo. |
| `parallelism_starter.py` | **Start here** — incomplete multiprocessing demo (CPU-bound). Fill in the TODOs. |
| `parallelism_complete.py` | Complete reference for the parallelism demo. |

## Running

```bash
python3 concurrency_starter.py     # your work-in-progress
python3 concurrency_complete.py    # reference answer

python3 parallelism_starter.py     # your work-in-progress
python3 parallelism_complete.py    # reference answer
```

## What You'll See

1. **Concurrency (threading, I/O-bound)** — fetches multiple URLs at the same time. Threads release the GIL during I/O wait, so threaded is *much faster* than sequential. This works on **any** Python version.

2. **Parallelism (multiprocessing, CPU-bound)** — crunches numbers across multiple CPU cores. Each process has its own Python interpreter (and its own GIL), so heavy computation runs truly in parallel. This also works on **any** Python version.

## So What About the GIL?

The GIL (Global Interpreter Lock) only affects **threads within a single process**. Here's what that means:

| Approach | Task Type | Speedup? | Why |
|----------|-----------|----------|-----|
| `threading` | I/O-bound | Yes | GIL is released during I/O waits (network, disk) |
| `threading` | CPU-bound | **No** | GIL prevents threads from running Python code simultaneously |
| `multiprocessing` | CPU-bound | Yes | Separate processes, each with its own GIL |

**Python 3.13+** introduced an experimental free-threaded build (`python3.13t`) that removes the GIL entirely. With it, `threading` can also speed up CPU-bound work — something that was previously impossible. That's the big deal.
