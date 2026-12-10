"""OwnFind - cauta fisiere si foldere pornind de la un folder radacina."""

import argparse  # citeste argumentele din comanda
import os  # lucreaza cu fisiere si foldere
import sys  # pentru sys.exit (oprire program)


def citeste_argumentele():
    """Citeste argumentele din linia de comanda si le returneaza."""
    parser = argparse.ArgumentParser(description="Cauta fisiere si foldere.")  # creeaza cititorul
    parser.add_argument("root", help="folderul de pornire")  # obligatoriu
    parser.add_argument("--name", help="text din nume")  # optional
    parser.add_argument("--ext", help="extensia (ex: .pdf)")  # optional
    parser.add_argument("--min", type=int, help="marime minima in bytes")  # optional, numar
    parser.add_argument("--max", type=int, help="marime maxima in bytes")  # optional, numar
    return parser.parse_args()  # returneaza args.root, args.name etc.


def se_potriveste(cale, este_fisier, args):
    """Returneaza True daca elementul trece de toate filtrele."""
    nume = os.path.basename(cale)  # doar numele, fara cale

    if args.name and args.name.lower() not in nume.lower():  # textul nu e in nume
        return False  # respins

    if args.ext or args.min is not None or args.max is not None:  # filtre doar pt fisiere
        if not este_fisier:  # e folder
            return False  # respins

    if args.ext:  # s-a dat --ext
        extensie = args.ext.lower()  # litere mici
        if not extensie.startswith("."):  # "pdf" -> ".pdf"
            extensie = "." + extensie  # adauga punctul
        if not nume.lower().endswith(extensie):  # alta extensie
            return False  # respins

    if args.min is not None or args.max is not None:  # s-a dat --min sau --max
        marime = os.path.getsize(cale)  # marimea in bytes
        if args.min is not None and marime < args.min:  # prea mic
            return False  # respins
        if args.max is not None and marime > args.max:  # prea mare
            return False  # respins

    return True  # a trecut de toate filtrele


def avertisment(eroare):
    """Afiseaza un mesaj cand un folder nu poate fi deschis."""
    print(f"Nu am acces la: {eroare.filename}")  # mesaj, dar continua


def main():
    """Parcurge recursiv radacina si afiseaza ce se potriveste."""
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
            cale = os.path.join(folder, nume)  # cale completa
            if se_potriveste(cale, False, args):  # False = folder
                print(cale)  # afiseaza
                gasite += 1  # creste contorul

        for nume in fisiere:  # fiecare fisier
            cale = os.path.join(folder, nume)  # cale completa
            if se_potriveste(cale, True, args):  # True = fisier
                print(cale)  # afiseaza
                gasite += 1  # creste contorul

    if gasite == 0:  # nimic gasit
        print("Niciun rezultat.")  # mesaj


if __name__ == "__main__":  # doar daca rulezi fisierul direct
    main()  # porneste programul
