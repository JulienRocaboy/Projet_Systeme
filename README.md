# Analyse de spectres de photoluminescence

## Description
Application Python interactive d'analyse de spectres de photoluminescence. Elle charge un fichier texte de mesures, affiche le spectre sous forme de graphique, découpe les longueurs d'onde en intervalles de largeur réglable, permet d'examiner les statistiques locales (nombre, moyenne, valeur max et valeur min des intensités dans chaque intervalle) et d'enregistrer les courbes au format PNG.

## Prérequis
- Python 3
- Matplotlib : `python3 -m pip install matplotlib`
- Un terminal compatible bash
- Un environnement graphique compatible avec Matplotlib

## Installation
```bash
git clone https://github.com/JulienRocaboy/Projet_Systeme.git
cd Projet_Systeme
```

## Format des données
Placez votre fichier '.txt' dans le même dossier que le programme. Il doit suivre le format de l'exemple 'Spc_photo.txt' : deux colonnes séparées par un ou plusieurs espaces.

- colonne 1 : longueurs d'onde
- colonne 2 : intensités

## Utilisation
Choisissez la largeur des intervalles de longueur d'onde qui serviront à segmenter les valeurs, puis passez-la en argument :

```bash
bash chemin/vers/dossier/main.sh <intervalle>
```

Exemples :

```bash
bash ~/Documents/Projet_Systeme/main.sh 20
bash main.sh 20    # si vous êtes déjà dans le dossier
```

L'intervalle doit être un entier positif, strictement inférieur à l'écart entre la plus grande et la plus petite longueur d'onde de votre fichier.

Sélectionnez votre fichier avec les boutons **⬆** et **⬇**, puis cliquez sur **Valider**.

Le graphique global du fichier s'affiche. Utilisez le curseur pour choisir la fenêtre qui vous intéresse, puis cliquez sur **Zoomer**.

Les statistiques de la fenêtre (nombre, moyenne, maximum, minimum des intensités) s'affichent.

Fermez la fenêtre de zoom pour en choisir une autre.

Le bouton **Sauvegarder** enregistre une capture de l'interface au format '.png' dans le dossier du programme.

Le programme se termine quand toutes les fenêtres sont fermées.


## Aide
En cas de problème, utilisez la commande 'help' :

```bash
bash chemin/vers/dossier/main.sh help
```
