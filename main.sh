#!/usr/bin/env bash
cd "$(dirname "$0")"

if [[ $1 == help ]]; then
    printf "\nL'argument définis la taille des intervalles, si pour voulez les données par tranche de 20 tappez par exemple : bash main.sh 20 \nVeillez à ce que l'argument soit plus petit que (Valeur Max - Valeur min) de votre document! \nSi vous ne voyez pas votre document, verifiez qu'il est bien dans le même dossier que main.sh."
    exit 1
fi

if [[ $# -gt 0 ]]; then
        if [ $# -gt 1 ]; then
            printf "Un seul argument est demandé, 'help' en argument pour plus d'informations"
            exit 1
        fi
        if [[ $1 == -* ]]; then
            printf "Un argument positif est demandé, 'help' en argument pour plus d'informations"
            exit 1
        fi
        if [[ ! $1 =~ ^[0-9]+$ ]]; then
            printf "L'argument doit être un nombre entier, 'help' en argument pour plus d'informations"
            exit 1
        fi
                if [[ $1 =~ ^0+$ ]]; then
            printf "L'argument doit être un nombre non nul, 'help' en argument pour plus d'informations"
            exit 1
        fi
fi

for fichier in intensite.py recherche_plot.py; do
    if [ ! -f "$fichier" ]; then
        printf 'Erreur : fichier requis absent du dossier courant'
        exit 1
    fi
done

python3 recherche_plot.py "$@"