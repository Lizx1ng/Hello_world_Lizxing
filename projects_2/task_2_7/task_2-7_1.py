files = ["seq1", "seq2", "seq3", "seq4"]
sample_date = "2026-12-22"

for name in files:
    new_name = f"{name}_{sample_date}.fasta"
    print(new_name)