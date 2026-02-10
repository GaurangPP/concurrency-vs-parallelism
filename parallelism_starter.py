"""
Parallelism Demo — CPU-bound work

This script does heavy number crunching and compares:
  1. Sequential (one core)
  2. Concurrent with threading (spoiler: no speedup due to GIL)
  3. Parallel with multiprocessing (real speedup)

Shows why threading can't help with CPU-bound work,
and why you need multiprocessing for true parallelism.
"""

import multiprocessing
import threading
import time


def cpu_task(start_end):
    """CPU-heavy work: compute sum of squares for a range."""
    start, end = start_end
    total = 0
    for i in range(start, end):
        total += i * i
    return total


# We need a wrapper for threading since threads can't return values.
# We store results in a shared list instead.
thread_results = []


def cpu_task_thread(start_end):
    """Same work, but appends result to shared list (for threading)."""
    result = cpu_task(start_end)
    thread_results.append(result)


WORK_SIZE = 50_000_000  # total numbers to process
NUM_WORKERS = 4         # how many workers to use


if __name__ == "__main__":
    # ──────────────────────────────────────────────
    # Part 1: Sequential — do ALL the work on one core
    # ──────────────────────────────────────────────
    print("=" * 50)
    print("SEQUENTIAL")
    print("=" * 50)

    start = time.perf_counter()

    result = cpu_task((0, WORK_SIZE))

    sequential_time = time.perf_counter() - start
    print(f"  Result: {result}")
    print(f"\nSequential took: {sequential_time:.2f}s\n")

    # ──────────────────────────────────────────────
    # Part 2: Concurrent — threading (GIL blocks speedup)
    # ──────────────────────────────────────────────
    print("=" * 50)
    print(f"CONCURRENT (threading, {NUM_WORKERS} threads)")
    print("=" * 50)

    chunk_size = WORK_SIZE // NUM_WORKERS
    chunks = [(i * chunk_size, (i + 1) * chunk_size) for i in range(NUM_WORKERS)]

    thread_results = []  # reset shared list
    start = time.perf_counter()

    # TODO 1: Create a list to hold your thread objects
    # ???

    # TODO 2: Loop through chunks — for each chunk, create a Thread
    #          that calls cpu_task_thread with that chunk, then start it.
    #          Append each thread to your list.
    # for chunk in chunks:
    #     ???

    # TODO 3: Wait for ALL threads to finish (join each one)
    # for t in ???:
    #     ???

    # TODO 4: Sum up thread_results to get the total
    # total = sum(???)

    # Uncomment these lines once you've filled in the TODOs above:
    # threaded_time = time.perf_counter() - start
    # print(f"  Result: {total}")
    # print(f"\nThreaded took:    {threaded_time:.2f}s")
    # print(f"Sequential took:  {sequential_time:.2f}s")
    # print(f"Speedup:          {sequential_time / threaded_time:.1f}x  <-- ~1x, no improvement!\n")

    print("(Fill in the threading TODOs above to see threaded results!)\n")

    # ──────────────────────────────────────────────
    # Part 3: Parallel — multiprocessing (real speedup)
    # ──────────────────────────────────────────────
    print("=" * 50)
    print(f"PARALLEL (multiprocessing, {NUM_WORKERS} processes)")
    print("=" * 50)

    start = time.perf_counter()

    # TODO 5: Create a multiprocessing.Pool with NUM_WORKERS processes
    # with multiprocessing.Pool(???) as pool:

        # TODO 6: Use pool.map() to run cpu_task on each chunk in parallel
        # results = pool.map(???, ???)

    # TODO 7: Sum up the partial results from each worker
    # total = sum(???)

    # Uncomment these lines once you've filled in the TODOs above:
    # parallel_time = time.perf_counter() - start
    # print(f"  Result: {total}")
    # print(f"\nMultiprocessing took: {parallel_time:.2f}s")
    # print(f"Sequential took:      {sequential_time:.2f}s")
    # print(f"Speedup:              {sequential_time / parallel_time:.1f}x")

    print("(Fill in the multiprocessing TODOs above to see parallel results!)")
