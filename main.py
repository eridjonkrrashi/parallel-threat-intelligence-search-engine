from src.benchmark import benchmark
from src.search import search_index


URLS_FILE = "data/urls.txt"


def load_urls(file_path: str) -> list[str]:
    """
    Loads target URLs from a text file.
    Empty lines are ignored.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            urls = [
                line.strip()
                for line in file
                if line.strip()
            ]

        if not urls:
            raise ValueError("No URLs found in the input file.")

        return urls

    except FileNotFoundError:
        print(f"[ERROR] URL file not found: {file_path}")
        return []

    except ValueError as error:
        print(f"[ERROR] {error}")
        return []


def print_header() -> None:
    print("\n" + "=" * 72)
    print(" Parallel Threat Intelligence Search Engine")
    print("=" * 72)
    print(" Real-world parallel programming project for cybersecurity indexing")
    print("=" * 72)


def print_menu() -> None:
    print("\nMain Menu")
    print("1. Run benchmark and build search index")
    print("2. Search keyword")
    print("3. Show benchmark summary")
    print("4. Show project details")
    print("5. Exit")


def print_benchmark_summary(results: dict | None) -> None:
    if not results:
        print("\n[INFO] No benchmark has been run yet.")
        print("Run option 1 first.")
        return

    print("\nBenchmark Summary")
    print("-" * 72)
    print(f"Sequential time:      {results['sequential_time']:.4f} seconds")
    print(f"Parallel time:        {results['parallel_time']:.4f} seconds")
    print(f"Speedup:              {results['speedup']:.2f}x")
    print(f"Efficiency:           {results['efficiency']:.2f}")
    print(f"Pages processed:      {results['pages_processed']}")
    print(f"Unique words indexed: {results['parallel_words']}")
    print("-" * 72)
    print("Generated files:")
    print("- results/benchmark_results.csv")
    print("- results/charts/runtime_comparison.png")


def run_search(index: dict[str, set[str]] | None) -> None:
    if not index:
        print("\n[INFO] Search index is not ready.")
        print("Run option 1 first to build the index.")
        return

    while True:
        query = input("\nSearch keyword or type 'back': ").strip()

        if query.lower() == "back":
            break

        if not query:
            print("[WARNING] Please enter a valid keyword.")
            continue

        matches = search_index(index, query)

        if not matches:
            print(f"No results found for '{query}'.")
            continue

        print(f"\nFound {len(matches)} result(s) for '{query}':")
        for number, url in enumerate(matches, start=1):
            print(f"{number}. {url}")


def print_project_details() -> None:
    print("\nProject Details")
    print("-" * 72)
    print("Application domain: Cybersecurity threat intelligence")
    print("Goal: Compare sequential and parallel processing for web indexing")
    print("\nParallelism used:")
    print("- ThreadPoolExecutor for concurrent web fetching")
    print("- ProcessPoolExecutor for parallel parsing and indexing")
    print("\nCore pipeline:")
    print("URLs -> Fetch HTML -> Extract Text -> Tokenize -> Build Index -> Search")
    print("\nReal-world relevance:")
    print("- Similar to simplified threat-intelligence platforms")
    print("- Similar to search/indexing systems")
    print("- Useful for processing large volumes of security information")
    print("-" * 72)


def main() -> None:
    print_header()

    urls = load_urls(URLS_FILE)

    if not urls:
        print("[ERROR] Program stopped because no URLs could be loaded.")
        return

    print(f"\nLoaded {len(urls)} URLs from {URLS_FILE}")

    results = None
    index = None

    while True:
        print_menu()
        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            print("\nStarting benchmark...")
            results = benchmark(urls)
            index = results["index"]
            print("\n[SUCCESS] Benchmark completed and search index built.")
            print_benchmark_summary(results)

        elif choice == "2":
            run_search(index)

        elif choice == "3":
            print_benchmark_summary(results)

        elif choice == "4":
            print_project_details()

        elif choice == "5":
            print("\nExiting Parallel Threat Intelligence Search Engine.")
            break

        else:
            print("\n[WARNING] Invalid option. Choose a number from 1 to 5.")


if __name__ == "__main__":
    main()