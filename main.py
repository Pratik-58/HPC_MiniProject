from data_loader import load_data
from sequential_executor import run_sequential_query
from parallel_executor import run_parallel_query
from utils import compare_results, show_summary

def main():
    file_path = "orders.csv"

    df = load_data(file_path)

    if df is None:
        return

    # Sequential Execution
    seq_result, seq_time = run_sequential_query(df)

    # Parallel Execution
    par_result, par_time = run_parallel_query(df)

    # Compare Results
    compare_results(seq_result, par_result)

    # Show Summary
    show_summary(seq_time, par_time)

    # Display Results
    display_results(seq_result, "Sequential Result (Top 10 Rows)")
    display_results(par_result, "Parallel Result (Top 10 Rows)")

def display_results(df, title):
    print(f"\n{title}")
    print("-" * 50)
    print(df.head(10).to_string(index=False))  # show top 10 rows

if __name__ == "__main__":
    main()