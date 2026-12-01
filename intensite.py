#!/usr/bin/env python3

import re, subprocess, sys, os
import matplotlib.pyplot as plt
from matplotlib.widgets import Button, Slider


repo = os.getcwd() # Vérification de présence du fichier txt
liste_fichier = os.listdir(repo)
#print(liste_fichier)
if "Spc_photo.txt" not in liste_fichier:
    raise FileNotFoundError("Il manque le fichier txt")

if len(sys.argv)>1:  # Vérif de présence de l'argument
    inter=int(sys.argv[1])
else:
    inter=10


rep = {}
spc=open('Spc_photo.txt')
inte=[]
long=[]
inte_t=[]
long_t=[]
i=0
nb = re.compile(r"^(\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)$") # recherche de motif "nombre.nombre nombre.nombre"

mini = None

for ligne in spc:  # Calcul de la borne minimum
    x = nb.match(ligne)
    if x:
        mini = int(float(x.group(1)))
        break

if mini is None:
    raise ValueError("Aucune valeur numérique trouvée")

mini1=mini
spc.seek(0) #replace la lecture au début
maxi = mini + inter

for ligne in spc:
    x = nb.match(ligne)
    if x :
        longueur_onde = float(x.group(1))
        intensite = float(x.group(2))
        if longueur_onde<maxi:
            i+=1
            inte.append(intensite)
            long.append(longueur_onde)
            inte_t.append(intensite)
            long_t.append(longueur_onde)
        else:
            rep[mini,maxi] = inte,long,i,min(inte),sum(inte)/len(inte),max(inte)
            i=1
            mini += inter
            maxi += inter
            inte=[]
            long=[]
            inte.append(intensite)
            long.append(longueur_onde)
    if len(inte)>1 and not x: # Pour la fin des valeurs
            rep[mini,maxi] = inte,long,i,min(inte),sum(inte)/len(inte),max(inte)
            inte.append(intensite)
            long.append(longueur_onde)

if __name__ == "__main__":    #empeche de ploter deux fois
    plt.plot(long_t, inte_t)
    plt.title("Specte photoluminescence")
    plt.ylabel('Intensité')
    plt.xlabel("Longueur d'onde")
    plt.grid('both')

    ## Boutons 

    def fermer(event):
        plt.close('all')

    def sauvegarder(event):
        plt.savefig('spc_photo.png')

    axclose = plt.axes([0.68, 0.01, 0.14, 0.04])
    axsave = plt.axes([0.84, 0.01, 0.14, 0.04])
    bclose = Button(axclose, 'Fermer')
    bsave = Button(axsave, 'Sauvegarder')
    bclose.on_clicked(fermer)
    bsave.on_clicked(sauvegarder)

    ## Curseur

    cles = list(rep.keys())
    axcle = plt.axes([0.7, 0.93, 0.30, 0.04])
    axcle.set_axis_off() # Pas de rectangle
    texte_cle = axcle.text(0.1, 0.5, f"Intervalle: {cles[0]}")

    inter_slider = Slider(
        ax=plt.axes([0.05, 0.94, 0.62, 0.04]),
        label="",
        valmin=0,
        valmax=len(cles) - 1,
        valinit=0,                
        valstep=1,
    )
    
    inter_slider.valtext.set_visible(False)

    def afficher_cle(position):
        cle = cles[int(position)]
        texte_cle.set_text(f"Intervalles : {cles[int(position)]}")
        donnees = rep[cle]

    inter_slider.on_changed(afficher_cle)

    plt.show()
