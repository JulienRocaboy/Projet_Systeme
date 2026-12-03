#!/usr/bin/env python3

import re, os
import matplotlib.pyplot as plt
from intensite import rep, inter, long_t, inte_t
from matplotlib.widgets import Button, Slider



#interv1=int(input("Borne inférieur : "))
#print("\n\nDonnées pour la fenêtre [",cle,"] :\n\n- Nombre d'intensité :",donnees[2],"\n- Intensité minimum :",donnees[3],"\n- Intensité moyenne :",donnees[4],"\n- Intensité maximum :",donnees[5]) # On print tout sauf les listes

#intensite=donnees[0]
#longueur_onde=donnees[1]

#print(longueur_onde)

#plt.plot(longueur_onde, intensite)
#plt.title("Specte photoluminescence borné")
#plt.ylabel('Intensité')
#plt.xlabel("Longueur d'onde")
#plt.grid('both')
#plt.show()
#plt.close()

plt.plot(long_t, inte_t)
plt.title("Specte photoluminescence")
plt.ylabel('Intensité')
plt.xlabel("Longueur d'onde")
plt.grid('both')


## Curseur

cles = list(rep.keys())

fig = plt.gcf() 
texte_cle = fig.text(0.68, 0.95, f"Intervalle: {cles[0]}")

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
    texte_cle.set_text(f"Intervalles : {cles[int(position)]}")
        

inter_slider.on_changed(afficher_cle)



## Boutons 

def fermer(event):
    plt.close(event.canvas.figure)

def sauvegarder(event):
    plt.savefig('spc_photo.png')

def zoomer(event):
    donnees=rep[cles[int(inter_slider.val)]]
    intensite=donnees[0]
    longueur_onde=donnees[1]
    fig = plt.subplots()
    plt.plot(longueur_onde, intensite)
    plt.title("Specte photoluminescence borné")
    plt.ylabel('Intensité')
    plt.xlabel("Longueur d'onde")
    plt.grid('both')

    axclose = plt.axes([0.68, 0.01, 0.14, 0.04])
    bclose = Button(axclose, 'Fermer')
    bclose.on_clicked(fermer)

    axsave = plt.axes([0.84, 0.01, 0.14, 0.04])
    bsave = Button(axsave, 'Sauvegarder')
    bsave.on_clicked(sauvegarder)
    
    fig = plt.gcf() 
    texte_info1 = fig.text(
        0.01, 0.99,
        f"Nombre d'intensités : {donnees[2]}\n"
        f"Intensité moyenne : {donnees[4]:.2f}\n",
        va="top",
    )

    texte_info2 = fig.text(
        0.65, 0.99,
        f"Intensité minimale : {donnees[3]}\n"
        f"Intensité maximale : {donnees[5]}",
        va="top",
    )

    plt.show()
    plt.close()
    

axclose = plt.axes([0.68, 0.01, 0.14, 0.04])
axsave = plt.axes([0.84, 0.01, 0.14, 0.04])
axzoom= plt.axes([0.78, 0.90, 0.14, 0.04])

bclose = Button(axclose, 'Fermer')
bsave = Button(axsave, 'Sauvegarder')
bzoom = Button(axzoom, 'Zoomer')

bclose.on_clicked(fermer)
bsave.on_clicked(sauvegarder)
bzoom.on_clicked(zoomer)

plt.show()