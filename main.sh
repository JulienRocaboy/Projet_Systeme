#!/usr/bin/env bash

if [[ $# -ne 1 || ! $1 =~ ^[0-9]+$ ]]; then # argument différent de 1 et premier argument différent d un nombre
    printf 'Usage : On demande un seul argument qui sera utilisé comme intervalle entre les valeurs et qui est un nombre'
    exit 1
fi

for fichier in intensite.py recherche_plot.py; do
    if [ ! -f "$fichier" ]; then
        printf 'Erreur : fichier requis absent du dossier courant'
        exit 1
    fi
done

python3 intensite.py "$1" && python3 recherche_plot.py