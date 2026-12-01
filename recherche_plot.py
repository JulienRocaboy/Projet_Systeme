#!/usr/bin/env python3

import re, os
import matplotlib.pyplot as plt
from intensite import rep, inter



interv1=int(input("Borne inférieur : "))


donnees = [] #liste pour récupérer les données qui nous intérresse
cle = (interv1, interv1 + inter)
while True:    # Pour empêcher de donner une clé qui n'existe pas
    if cle in rep:
        donnees = rep[cle]
        break
    else:
        interv1=int(input("Donnez un borne inférieur qui se trouve dans la banque de clé : "))
        cle = (interv1, interv1 + inter)

print("\n\nDonnées pour la fenêtre [", interv1,",",(interv1+10),"] :\n\n- Nombre d'intensité :",donnees[2],"\n- Intensité minimum :",donnees[3],"\n- Intensité moyenne :",donnees[4],"\n- Intensité maximum :",donnees[5]) # On print tout sauf les listes

intensite=donnees[0]
longueur_onde=donnees[1]

#print(longueur_onde)

plt.plot(longueur_onde, intensite)
plt.title("Specte photoluminescence borné")
plt.ylabel('Intensité')
plt.xlabel("Longueur d'onde")
plt.grid('both')
plt.show()
plt.close()