import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../code/results_dense.csv")


df = df.sort_values(["method", "n"])


plt.figure()

for method in df["method"].unique():
    data = df[df["method"] == method].sort_values("n")
    plt.plot(
        data["n"],
        data["time_per_run_sec"],
        marker="o",
        label=method,
    )

plt.title("Dense Matrix Multiplication – Time per Run")
plt.xlabel("Matrix Size n (n × n)")
plt.ylabel("Time per Run (s)")
plt.legend(title="Method")
plt.grid(True)
plt.tight_layout()
plt.savefig("dense_time_vs_n.png", dpi=300)
plt.close()


plt.figure()

for method in df["method"].unique():
    data = df[df["method"] == method].sort_values("n")
    plt.plot(
        data["n"],
        data["memory_mb"],
        marker="s",
        label=method,
    )

plt.title("Dense Matrix Multiplication – Memory Usage")
plt.xlabel("Matrix Size n (n × n)")
plt.ylabel("Memory Used (MB)")
plt.legend(title="Method")
plt.grid(True)
plt.tight_layout()
plt.savefig("dense_memory_vs_n.png", dpi=300)
plt.close()
