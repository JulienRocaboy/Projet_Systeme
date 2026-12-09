#!/usr/bin/env python3

import re, sys, os
import matplotlib.pyplot as plt
from matplotlib.widgets import Button

repo = os.getcwd() # Vérification de présence du fichier txt
liste_fichier = os.listdir(repo)
#print(liste_fichier)
liste_txt=[]

for fichier in liste_fichier:
    f=os.path.splitext(fichier)[1]
    if f=='.txt':
        liste_txt.append(fichier)

#print(liste_txt)


if not len(liste_txt):
    raise FileNotFoundError("Il manque un fichier txt")

# Choix du document

plt.plot()
plt.axis("off")
fig=plt.gcf()
doc_texte=fig.text(0.1,0.9,"Choisir un fichier")

i=0.8

for txt in liste_txt:
    fig.text(0.1,i,f"{txt}")
    i=i-0.1

y=0.8
j=0
viseur=fig.text(0.4,y,"<--")

def bas(clic):
    global j,y
    if j<len(liste_txt)-1:
        viseur.set_position((0.4,y-0.1))
        j+=1
        y-=0.1
        fig.canvas.draw_idle()

def haut(clic):
    global j,y
    if j>0:
        viseur.set_position((0.4,y+0.1))
        j-=1
        y+=0.1
        fig.canvas.draw_idle()

axbas=plt.axes([0.6,0.2,0.14,0.04])
axhaut=plt.axes([0.6,0.3,0.14,0.04])

bbas = Button(axbas,'⬇')
bhaut = Button(axhaut,'⬆')

bbas.on_clicked(bas)
bhaut.on_clicked(haut)

plt.show()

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

spc.seek(0) 
maxi = mini + inter
#print(mini)
#print(maxi)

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
            inte_t.append(intensite)
            long_t.append(longueur_onde)
    if len(inte)>1 and not x:
            rep[mini,maxi] = inte,long,i,min(inte),sum(inte)/len(inte),max(inte)
            inte.append(intensite)
            long.append(longueur_onde)


