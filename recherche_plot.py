#!/usr/bin/env python3

import re, os
import matplotlib.pyplot as plt
from intensite import rep, inter, donnees, cle



interv1=int(input("Borne inférieur : "))



print("\n\nDonnées pour la fenêtre [",cle,"] :\n\n- Nombre d'intensité :",donnees[2],"\n- Intensité minimum :",donnees[3],"\n- Intensité moyenne :",donnees[4],"\n- Intensité maximum :",donnees[5]) # On print tout sauf les listes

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