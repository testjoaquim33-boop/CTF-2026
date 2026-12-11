# Ajoute des pastilles numérotées sur les captures officielles (source : aide.crypto.fr)
import sys, os
from PIL import Image, ImageDraw, ImageFont
SRC, DST = sys.argv[1], sys.argv[2]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 15)
A = {
 "607-remb_DG_menu": [(128,180),(360,115),(350,194),(425,414),(430,552),(445,614)],
 "63-facturation_honoraires_entree": [(130,170),(360,186),(425,238),(425,278)],
 "Compte_ecran_entier": [(200,50),(838,50),(330,82),(620,146),(580,468),(400,440),(70,508),(296,490),(285,551),(447,490)],
 "607-remb_DG_assistant_page_2": [(150,130),(490,168),(712,376),(540,471),(872,430),(725,594),(445,678)],
 "taxe_fonciere_2eme_ecran_saisie": [(623,52),(725,52),(820,52),(911,52),(1007,52),(680,570),(455,575)],
 "6011_regul_lots_isoles_ecran_saisie": [(410,168),(945,68),(645,240),(742,240),(836,240),(75,430),(430,656),(622,695),(648,717)],
 "Nouveau_locataire_compte": [(205,172),(755,129),(620,221),(398,316),(772,205),(398,437),(1015,112)],
 "607-module_paiement_remb_DG": [(265,77),(375,157),(455,280),(530,522),(968,620)],
 "Compte_proprio_situation_locataires-1": [], "Compte_bouton_solde_progressif": [],
 "607-remb_DG_assistant_page_1": [], "607-remb_DG_assistant_page_3": [], "taxe_fonciere_resultat_compta_prop": [],
 "Compte_globaliser_avant": [], "Compte_globaliser_apres-1": [], "Raccourci_nouveau_mandat": [], "621-regul_lots_isoles-ajouter-complete": [],
}
for name, pts in A.items():
    im = Image.open(os.path.join(SRC, name + ".png")).convert("RGB")
    d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(pts, 1):
        r = 14
        d.ellipse((x-r-2, y-r-2, x+r+2, y+r+2), fill="white")
        d.ellipse((x-r, y-r, x+r, y+r), fill=(27, 42, 86))
        t = str(i); w = d.textlength(t, font=F)
        d.text((x - w/2, y - 9), t, fill="white", font=F)
    # liseré gris pour l'impression
    d.rectangle((0, 0, im.width-1, im.height-1), outline=(150,150,150))
    im.save(os.path.join(DST, "crypto_" + name.replace("-", "_") + ".png"))
print("ok", len(A))
