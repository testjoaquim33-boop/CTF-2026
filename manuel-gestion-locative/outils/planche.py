# Planche-contact d'un PDF pour contrôle visuel de la mise en page : python3 outils/planche.py <pdf> <dossier_sortie>
import sys, glob, subprocess, os
from PIL import Image
pdf, D = sys.argv[1], sys.argv[2]
os.makedirs(D, exist_ok=True)
for f in glob.glob(D + '/*.png'): os.remove(f)
subprocess.run(['pdftoppm', '-r', '40', '-png', pdf, D + '/p'], check=True)
ims = [Image.open(f) for f in sorted(glob.glob(D + '/p-*.png'))]; w, h = ims[0].size
for k in range(0, len(ims), 15):
    sh = Image.new('RGB', (w * 5, h * 3), 'white')
    for i, im in enumerate(ims[k:k + 15]): sh.paste(im, ((i % 5) * w, (i // 5) * h))
    sh.save(f'{D}/sheet{k // 15}.png')
print(len(ims), 'pages')
