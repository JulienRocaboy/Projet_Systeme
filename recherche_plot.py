#!/usr/bin/env python3

import re, os
import matplotlib.pyplot as plt
from intensite import rep, long_t, inte_t, docu
from matplotlib.widgets import Button, Slider


fig, axes = plt.subplots(2, 1, figsize=(9,6),gridspec_kw={"height_ratios": [10, 1]})
axes[0].plot(long_t, inte_t)
axes[0].set_title("Specte photoluminescence")
axes[0].set_ylabel('Intensité')
axes[0].set_xlabel("Longueur d'onde")
axes[0].grid('both')
axes[1].axis('off')

# Curseur

cles = list(rep.keys())

fig = plt.gcf()
texte_cle = fig.text(0.74, 0.10, f"Intervalle: {cles[0]}", fontsize=11)

inter_curseur = Slider(
    ax=plt.axes([0.10, 0.09, 0.62, 0.04]),
    label="",
    valmin=0,
    valmax=len(cles) - 1,
    valinit=0,                
    valstep=1,
)
    
inter_curseur.valtext.set_visible(False)

def afficher_cle(position):
    texte_cle.set_text(f"Intervalles : {cles[int(position)]}")
        

inter_curseur.on_changed(afficher_cle)

i=1

# Boutons 

def fermer(clic):
    plt.close(clic.canvas.figure)

nom=os.path.splitext(docu)[0]

def sauvegarder1(clic):
    global i
    plt.savefig(f'{nom}_{i}.png')
    i+=1

def sauvegarder2(clic):
    plt.savefig(f'{nom}_({cles[int(inter_curseur.val)]}).png')

def zoomer(clic):
    donnees=rep[cles[int(inter_curseur.val)]]
    intensite=donnees[0]
    longueur_onde=donnees[1]
    fig, axes = plt.subplots(1, 2, figsize=(8,5),gridspec_kw={"width_ratios": [3, 1]})
    axes[0].plot(longueur_onde, intensite)
    axes[0].set_title(f"Specte photoluminescence {cles[int(inter_curseur.val)]}")
    axes[0].set_ylabel('Intensité')
    axes[0].set_xlabel("Longueur d'onde")
    axes[0].grid('both')
    axes[1].axis("off")

    axfermer = plt.axes([0.68, 0.01, 0.14, 0.04])
    bfermer = Button(axfermer, 'Fermer')
    bfermer.on_clicked(fermer)

    axsauver = plt.axes([0.84, 0.01, 0.14, 0.04])
    bsauver = Button(axsauver, 'Sauvegarder')
    bsauver.on_clicked(sauvegarder2)
    
    fig = plt.gcf() 
    texte_info = fig.text(
        0.7, 0.5,
        f"Nombre d'intensités : {donnees[2]}\n\n"
        f"Intensité moyenne : {donnees[4]:.2f}\n\n"
        f"Intensité minimale : {donnees[3]}\n\n"
        f"Intensité maximale : {donnees[5]}", 
        fontsize=11
    )

    plt.show()
    plt.close()
    

axfermer = plt.axes([0.84, 0.02, 0.14, 0.04])
axsauver= plt.axes([0.68, 0.02, 0.14, 0.04])
axzoom= plt.axes([0.52, 0.02, 0.14, 0.04])

bfermer = Button(axfermer, 'Fermer')
bsauver = Button(axsauver, 'Sauvegarder')
bzoom = Button(axzoom, 'Zoomer')

bfermer.on_clicked(fermer)
bsauver.on_clicked(sauvegarder1)
bzoom.on_clicked(zoomer)

plt.show()