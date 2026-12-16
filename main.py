import os

TEXT = (
    "Customers, sleep; engineers, coffee: production is down at 3 a.m., "
    "your data is safe, we're investigating—update in 15 minutes."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(TEXT)
