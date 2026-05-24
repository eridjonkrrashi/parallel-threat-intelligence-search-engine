import time
import matplotlib.pyplot as plt
import pandas as pd

from src.sequential_engine import run_sequential
from src.parallel_engine import run_parallel


def benchmark(urls: list[str]) -> dict:
    """
    Runs sequential, parallel, and scalability benchmarks.
    """
    print("\nRunning sequential engine...")
    sequential_start = time.perf_counter()
    sequential_index = run_sequential(urls)
    sequential_time = time.perf_counter() - sequential_start

    print("Running parallel engine...")
    parallel_start = time.perf_counter()
    parallel_index = run_parallel(urls, fetch_workers=8, process_workers=4)
    parallel_time = time.perf_counter() - parallel_start

    speedup = sequential_time / parallel_time if parallel_time > 0 else 0
    efficiency = speedup / 4

    scalability_results = run_scalability_benchmark(urls, sequential_time)

    results = {
        "sequential_time": sequential_time,
        "parallel_time": parallel_time,
        "speedup": speedup,
        "efficiency": efficiency,
        "sequential_words": len(sequential_index),
        "parallel_words": len(parallel_index),
        "pages_processed": len(urls),
        "index": parallel_index,
        "scalability_results": scalability_results
    }

    save_runtime_chart(results)
    save_scalability_chart(scalability_results)
    save_results_csv(results)
    save_scalability_csv(scalability_results)

    return results


def run_scalability_benchmark(urls: list[str], sequential_time: float) -> list[dict]:
    """
    Tests how performance changes as worker count increases.
    """
    worker_counts = [1, 2, 4, 8]
    scalability_results = []

    print("\nRunning scalability benchmark...")

    for workers in worker_counts:
        start = time.perf_counter()

        run_parallel(
            urls,
            fetch_workers=workers,
            process_workers=min(workers, 4)
        )

        runtime = time.perf_counter() - start
        speedup = sequential_time / runtime if runtime > 0 else 0
        efficiency = speedup / workers if workers > 0 else 0

        scalability_results.append({
            "workers": workers,
            "runtime": runtime,
            "speedup": speedup,
            "efficiency": efficiency
        })

        print(
            f"Workers: {workers} | "
            f"Runtime: {runtime:.4f}s | "
            f"Speedup: {speedup:.2f}x | "
            f"Efficiency: {efficiency:.2f}"
        )

    return scalability_results


def save_runtime_chart(results: dict) -> None:
    """
    Saves a runtime comparison chart.
    """
    labels = ["Sequential", "Parallel"]
    times = [results["sequential_time"], results["parallel_time"]]

    plt.figure()
    plt.bar(labels, times)
    plt.title("Sequential vs Parallel Runtime")
    plt.ylabel("Time in seconds")
    plt.savefig("results/charts/runtime_comparison.png")
    plt.close()


def save_scalability_chart(scalability_results: list[dict]) -> None:
    """
    Saves a scalability chart showing workers vs runtime.
    """
    workers = [item["workers"] for item in scalability_results]
    runtimes = [item["runtime"] for item in scalability_results]
    speedups = [item["speedup"] for item in scalability_results]

    plt.figure()
    plt.plot(workers, runtimes, marker="o")
    plt.title("Scalability Benchmark: Workers vs Runtime")
    plt.xlabel("Number of Workers")
    plt.ylabel("Runtime in seconds")
    plt.savefig("results/charts/scalability_runtime.png")
    plt.close()

    plt.figure()
    plt.plot(workers, speedups, marker="o")
    plt.title("Scalability Benchmark: Workers vs Speedup")
    plt.xlabel("Number of Workers")
    plt.ylabel("Speedup")
    plt.savefig("results/charts/scalability_speedup.png")
    plt.close()


def save_results_csv(results: dict) -> None:
    """
    Saves benchmark metrics as CSV.
    """
    data = {
        "Metric": [
            "Sequential Time",
            "Parallel Time",
            "Speedup",
            "Efficiency",
            "Pages Processed",
            "Unique Words Indexed"
        ],
        "Value": [
            results["sequential_time"],
            results["parallel_time"],
            results["speedup"],
            results["efficiency"],
            results["pages_processed"],
            results["parallel_words"]
        ]
    }

    df = pd.DataFrame(data)
    df.to_csv("results/benchmark_results.csv", index=False)


def save_scalability_csv(scalability_results: list[dict]) -> None:
    """
    Saves scalability benchmark results as CSV.
    """
    df = pd.DataFrame(scalability_results)
    df.to_csv("results/scalability_results.csv", index=False)