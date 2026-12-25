from dense import run, labels
# Change these three values and rerun this cell.
message = "10"
error = "X"   # I, X, Z or XZ
rate = 0.10   # 0 to 1
row = run(message, error, rate)
for bitstring,n in zip(labels,row):
    print(bitstring, str(n).rjust(4), "#"*round(n/20))
print("Message accuracy", format(row[int(message,2)]/1024, ".2%"))
accuracy = [run("10", "X", 0.10, 1024, seed)[2]/1024 for seed in range(20)]
print(f"Mean accuracy {sum(accuracy)/len(accuracy):.2%}")
print(f"Range {min(accuracy):.2%} to {max(accuracy):.2%}")