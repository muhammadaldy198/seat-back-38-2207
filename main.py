import os
# One small betrayal, priced exactly.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("The airline app moved me to a middle seat, then sold my original seat back to me for $38.\n")
