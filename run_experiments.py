import argparse
import random
import time
import statistics
import matplotlib.pyplot as plt
import copy


# --- Part A: Sorting Algorithms ---

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


def merge(left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[-1]
    left = []
    right = []

    for x in arr[:-1]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    return quick_sort(left) + [pivot] + quick_sort(right)


# מילון שיעזור לנו לקרוא לפונקציות בהמשך לפי המספר שלהן במטלה
ALGORITHMS = {
    3: ("Insertion Sort", insertion_sort),
    4: ("Merge Sort", merge_sort),
    5: ("Quick Sort", quick_sort)
}


# --- Parts B & C: Experiment Engine ---

def generate_array(size, noise_level=None):
    """
    יוצר מערך בגודל size.
    אם noise_level הוא None: המערך יהיה אקראי לחלוטין.
    אם noise_level הוא אחוז (למשל 0.05): ניצור מערך ממוין ונבלגן אותו לפי האחוז הנתון.
    """
    if noise_level is None:
        return [random.randint(1, 1000000) for _ in range(size)]

    # יצירת מערך כמעט ממוין (חלק ג)
    arr = list(range(1, size + 1))
    num_swaps = int(size * noise_level)
    for _ in range(num_swaps):
        idx1 = random.randint(0, size - 1)
        idx2 = random.randint(0, size - 1)
        arr[idx1], arr[idx2] = arr[idx2], arr[idx1]
    return arr


def run_experiment(algorithms_to_run, sizes, noise_level=None, repetitions=5):
    """
    הפונקציה המרכזית המריצה את הניסויים.
    """
    results = {algo_id: {"means": [], "stdevs": []} for algo_id in algorithms_to_run}

    for size in sizes:
        print(f"Running experiments for array size: {size}...")
        test_arrays = [generate_array(size, noise_level) for _ in range(repetitions)]

        for algo_id in algorithms_to_run:
            algo_name, sort_func = ALGORITHMS[algo_id]
            times = []

            for i in range(repetitions):
                arr_copy = copy.deepcopy(test_arrays[i])

                start_time = time.time()
                sort_func(arr_copy)
                end_time = time.time()

                times.append(end_time - start_time)

            mean_time = statistics.mean(times)
            stdev_time = statistics.stdev(times) if repetitions > 1 else 0

            results[algo_id]["means"].append(mean_time)
            results[algo_id]["stdevs"].append(stdev_time)

    return results


# --- Plotting Results ---

def plot_results(results, sizes, title, filename):
    """
    מקבלת את תוצאות הניסוי ומייצרת גרף.
    """
    plt.figure(figsize=(10, 6))

    for algo_id, data in results.items():
        algo_name = ALGORITHMS[algo_id][0]
        means = data["means"]
        stdevs = data["stdevs"]

        plt.plot(sizes, means, marker='o', label=algo_name)

        lower_bound = [m - s for m, s in zip(means, stdevs)]
        upper_bound = [m + s for m, s in zip(means, stdevs)]
        plt.fill_between(sizes, lower_bound, upper_bound, alpha=0.2)

    plt.title(title)
    plt.xlabel("Array Size (n)")
    plt.ylabel("Runtime (seconds)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.7)

    plt.savefig(filename)
    print(f"Plot saved successfully as {filename}")
    plt.close()


# --- Part D: Command Line Interface (CLI) ---

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sorting Algorithms Benchmark")

    parser.add_argument("-a", "--algorithms", nargs="+", type=int, required=True,
                        help="List of algorithm IDs to compare (e.g., 3 4 5)")
    parser.add_argument("-s", "--sizes", nargs="+", type=int, required=True,
                        help="List of array sizes to test (e.g., 100 500 1000)")
    parser.add_argument("-e", "--experiment", type=int, choices=[0, 1, 2], default=0,
                        help="Experiment type: 0=Random, 1=5% noise, 2=20% noise")
    parser.add_argument("-r", "--repetitions", type=int, default=5,
                        help="Number of repetitions for each array size")

    args = parser.parse_args()

    noise_level = None
    title_suffix = "Random Arrays"
    filename = "result1.png"

    if args.experiment == 1:
        noise_level = 0.05
        title_suffix = "Nearly Sorted (5% noise)"
        filename = "result2_5percent.png"
    elif args.experiment == 2:
        noise_level = 0.20
        title_suffix = "Nearly Sorted (20% noise)"
        filename = "result2_20percent.png"

    print(f"Starting benchmark: {title_suffix}")
    print(f"Algorithms: {[ALGORITHMS[a][0] for a in args.algorithms]}")
    print(f"Sizes: {args.sizes}")

    results = run_experiment(args.algorithms, args.sizes, noise_level, args.repetitions)
    plot_results(results, args.sizes, f"Runtime Comparison - {title_suffix}", filename)
    print("Benchmark complete!")