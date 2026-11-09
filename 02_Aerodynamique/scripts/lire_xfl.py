import re

path = "02_Aerodynamique/xflr5/ORION120_aero.xfl"
with open(path, "rb") as f:
    text = f.read().decode("latin1", errors="ignore")

print("File size:", len(text))
polars = re.findall(r"(<Polar[\s\S]*?</Polar>)", text)
print(f"Found {len(polars)} polar XML blocks.")

if not polars:
    for m in re.finditer(r"([^\n\r]*VLM2[^\n\r]*)", text):
        print("Found line:", m.group(1))
