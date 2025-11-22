import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../code/results_sparse.csv")
df = df.sort_values(["density", "n"])

plt.figure()
for density in sorted(df["density"].unique()):
    data = df[df["density"] == density].sort_values("n")
    plt.plot(
        data["n"],
        data["time_per_run_sec"],
        marker="o",
        label=f"density = {density:g}",
    )

plt.title("Sparse Matrix Multiplication – Time per Run")
plt.xlabel("Matrix Size n (n × n)")
plt.ylabel("Time per Run (s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("sparse_time_vs_n.png", dpi=300)
plt.close()

plt.figure()
for density in sorted(df["density"].unique()):
    data = df[df["density"] == density].sort_values("n")
    plt.plot(
        data["n"],
        data["memory_mb"],
        marker="s",
        label=f"density = {density:g}",
    )

plt.title("Sparse Matrix Multiplication – Memory Usage")
plt.xlabel("Matrix Size n (n × n)")
plt.ylabel("Memory Used (MB)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("sparse_memory_vs_n.png", dpi=300)
plt.close()

plt.figure()
for n in sorted(df["n"].unique()):
    data = df[df["n"] == n].sort_values("density")
    plt.plot(
        data["density"],
        data["time_per_run_sec"],
        marker="o",
        label=f"n = {n}",
    )

plt.xscale("log")
plt.title("Sparse Matrix Multiplication – Time per Run vs Density")
plt.xlabel("Density (fraction of non-zero entries)")
plt.ylabel("Time per Run (s)")
plt.legend()
plt.grid(True, which="both", ls="--", alpha=0.5)
plt.tight_layout()
plt.savefig("sparse_time_vs_density", dpi=300)
plt.close()
