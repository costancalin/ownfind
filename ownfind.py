"""OwnFind - cauta fisiere si foldere pornind de la un folder radacina."""

import argparse  # citeste argumentele din comanda
import os  # lucreaza cu fisiere si foldere
import sys  # pentru sys.exit (oprire program)


def citeste_argumentele():
    """Citeste argumentele din linia de comanda si le returneaza."""
    parser = argparse.ArgumentParser(description="Cauta fisiere si foldere.")  # creeaza cititorul
    parser.add_argument("root", help="folderul de pornire")  # obligatoriu
    return parser.parse_args()  # returneaza args.root


def avertisment(eroare):
    """Afiseaza un mesaj cand un folder nu poate fi deschis."""
    print(f"Nu am acces la: {eroare.filename}")  # mesaj, dar continua


def main():
    """Parcurge recursiv radacina si afiseaza toate fisierele si folderele."""
    args = citeste_argumentele()  # citeste comanda
    radacina = os.path.abspath(args.root)  # cale completa

    if not os.path.isdir(radacina):  # nu exista sau nu e folder
        print(f'Eroare: "{args.root}" nu exista sau nu este un folder.')  # mesaj eroare
        sys.exit(1)  # opreste programul

    gasite = 0  # contor rezultate

    for folder, subfoldere, fisiere in os.walk(radacina, onerror=avertisment):  # parcurgere recursiva
        subfoldere.sort()  # ordine alfabetica
        fisiere.sort()  # ordine alfabetica

        for nume in subfoldere:  # fiecare subfolder
            print(os.path.join(folder, nume))  # afiseaza calea completa
            gasite += 1  # creste contorul

        for nume in fisiere:  # fiecare fisier
            print(os.path.join(folder, nume))  # afiseaza calea completa
            gasite += 1  # creste contorul

    if gasite == 0:  # folder gol
        print("Niciun rezultat.")  # mesaj


if __name__ == "__main__":  # doar daca rulezi fisierul direct
    main()  # porneste programul
