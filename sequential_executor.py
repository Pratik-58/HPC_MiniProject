import time

def heavy_computation(x):
    total = 0
    for i in range(20000):   # increase load
        total += (x * i) % 13
    return total

def run_sequential_query(df):
    print("\n[Sequential Execution Started]")

    start_time = time.time()

    filtered = df[(df["amount"] > 500) & (df["city"] == "Mumbai")]

    # Heavy computation (main workload)
    filtered["computed"] = filtered["amount"].apply(heavy_computation)

    end_time = time.time()

    print("[Sequential Execution Completed]")
    print("Time Taken: {:.4f} seconds".format(end_time - start_time))

    return filtered, (end_time - start_time)