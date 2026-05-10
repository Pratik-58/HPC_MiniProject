import pandas as pd
import time
from multiprocessing import Pool

def heavy_computation(x):
    total = 0
    for i in range(20000):   # SAME load
        total += (x * i) % 13
    return total

def process_chunk(chunk):
    chunk = chunk[(chunk["amount"] > 500) & (chunk["city"] == "Mumbai")]
    chunk["computed"] = chunk["amount"].apply(heavy_computation)
    return chunk

def split_dataframe(df, num_chunks):
    chunk_size = len(df) // num_chunks
    return [df[i:i + chunk_size] for i in range(0, len(df), chunk_size)]

def run_parallel_query(df):
    print("\n[Parallel Execution Started]")

    start_time = time.time()

    num_cores = 4   # IMPORTANT: don't use 12
    print(f"Using {num_cores} CPU cores")

    chunks = split_dataframe(df, num_cores)

    with Pool(num_cores) as pool:
        results = pool.map(process_chunk, chunks)

    final_result = pd.concat(results)

    end_time = time.time()

    print("[Parallel Execution Completed]")
    print("Time Taken: {:.4f} seconds".format(end_time - start_time))

    return final_result, (end_time - start_time)