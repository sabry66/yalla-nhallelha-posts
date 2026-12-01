import sys, json, subprocess
from PIL import Image
ep = sys.argv[1]; tl = json.load(open(f'tl{ep}.json')); SC = tl['SC']
ts = [round(min(SC[i + 1] - 0.3, (SC[i] + SC[i + 1]) / 2 + 1.5), 2) for i in range(len(SC) - 1)]
subprocess.run(['python3', f'ep{ep}.py', 'still'] + [str(t) for t in ts], check=True)
n = len(ts); cols = 6; rows = (n + cols - 1) // cols
s = Image.new('RGB', (270 * cols, 480 * rows))
for i, t in enumerate(ts): s.paste(Image.open(f'st{ep}_{float(t)}.png').resize((270, 480)), ((i % cols) * 270, (i // cols) * 480))
s.save(f'sheet{ep}.png'); print(ts)
