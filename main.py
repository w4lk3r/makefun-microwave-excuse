import os

LINE = "I'm turning your burrito under my backup heater, formerly known as the light bulb."

text = LINE + "\n"
if not LINE.strip() or len(text) > 280:
    raise ValueError("Entry must be nonblank and at most 280 characters including the newline.")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as entry:
    entry.write(text)
print("Wrote entry.txt")
