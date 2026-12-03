import os

LINE = "I know your pizza's cold, but I keep turning the plate so nobody gets stuck with a warm slice."

text = LINE + "\n"
if not LINE.strip() or len(text) > 280:
    raise ValueError("Entry must be nonblank and at most 280 characters including the newline.")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as entry:
    entry.write(text)
print("Wrote entry.txt")
