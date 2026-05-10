def compare_results(seq_result, par_result):
    print("\n[Verification Step]")

    if len(seq_result) == len(par_result):
        print("Results match (Row count same)")
    else:
        print("Results do not match")

def show_summary(seq_time, par_time):
    print("\n[Performance Summary]")

    print("Sequential Time :", round(seq_time, 4), "seconds")
    print("Parallel Time   :", round(par_time, 4), "seconds")

    if par_time < seq_time:
        improvement = ((seq_time - par_time) / seq_time) * 100
        print(f"Performance Improved by {improvement:.2f}%")
    else:
        print("Parallel execution did not improve performance")