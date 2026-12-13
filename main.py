import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w").write(
    "Per my last email, which I wrote at 2 a.m. and deleted at 2:01: the deadline was never the problem."
)
