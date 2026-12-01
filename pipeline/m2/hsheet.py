import sys, json, subprocess
from PIL import Image
ep = sys.argv[1]; tl = json.load(open(f'tl{ep}.json')); SC = tl['SC']
ts = [round(min(SC[i + 1] - 0.3, SC[i] + 0.75 * (SC[i + 1] - SC[i])), 2) for i in range(len(SC) - 1)]
subprocess.run(['python3', f'ep{ep}.py', 'still'] + [str(t) for t in ts], check=True)
cols = 4; rows = (len(ts) + cols - 1) // cols
s = Image.new('RGB', (480 * cols, 270 * rows))
for i, t in enumerate(ts): s.paste(Image.open(f'st{ep}_{float(t)}.png').resize((480, 270)), ((i % cols) * 480, (i // cols) * 270))
s.save(f'sheet{ep}.png'); print(ts)
