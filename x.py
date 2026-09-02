# ==========================================  
# Ausgaben-Tracker (Expense Tracker)  
# Autor: Spandana Katla  
# Beschreibung: Eine einfache Python-Anwendung zur  
# Verwaltung persönlicher Ausgaben.  
# Die Daten werden in einer JSON-Datei  
# gespeichert.  
# ==========================================  







##..Benötigte Module importieren (Bibliotheken)  
import json  
import os  
from datetime import datetime  

##..# JSON-Datei zur Speicherung der Ausgaben DATA_FILE = "expenses.json"  
DATEI = "ausgaben.json"  


# Verfügbare Ausgabenkategorien:  
KATEGORIEN = [  
    "Essen", "Transport", "Wohnen",  
    "Gesundheit", "Unterhaltung", "Einkaufen", "Sonstiges"  
]  



# Lädt die gespeicherten Ausgaben aus der JSON-Datei  
def lade_ausgaben():  
    if os.path.exists(DATEI):  
        with open(DATEI, "r", encoding="utf-8") as f:  
            return json.load(f)  
    return []  


# Speichert die Ausgaben in der JSON-Datei  
def speichere_ausgaben(ausgaben):  
    with open(DATEI, "w", encoding="utf-8") as f:  
        json.dump(ausgaben, f, indent=2, ensure_ascii=False)  

# Fügt eine neue Ausgabe hinzu  
def ausgabe_hinzufuegen(ausgaben):  
    print("\n--- Ausgabe hinzufügen ---")  
    beschreibung = input("Beschreibung: ").strip()  

    if not beschreibung:  
        print("Beschreibung darf nicht leer sein.")  
        return  

    print("Kategorien:")  
    for i, kategorie in enumerate(KATEGORIEN, 1):  
        print(f"  {i}. {kategorie}")  

    try:  
        auswahl = int(input("Kategorie wählen (1-7): "))  
        kategorie = KATEGORIEN[auswahl - 1]  
    except (ValueError, IndexError):  
        print("Ungültige Kategorie.")  
        return  

    try:  
        betrag = float(input("Betrag (€): "))  
        if betrag <= 0:  
            raise ValueError  
    except ValueError:  
        print("Ungültiger Betrag.")  
        return  

    ausgabe = {  
        "id": int(datetime.now().timestamp() * 1000),  
        "beschreibung": beschreibung,  
        "kategorie": kategorie,  
        "betrag": round(betrag, 2),  
        "datum": datetime.today().strftime("%Y-%m-%d")  
    }  

    ausgaben.append(ausgabe)  
    speichere_ausgaben(ausgaben)  

    print(f"✓ Hinzugefügt: {beschreibung} — €{betrag:.2f} ({kategorie})")  

# Zeigt alle gespeicherten Ausgaben an  
def ausgaben_anzeigen(ausgaben):  
    if not ausgaben:  
        print("\nNoch keine Ausgaben vorhanden.")  
        return  

    print("\n--- Alle Ausgaben ---")  
    print(f"{'#':<4} {'Datum':<12} {'Beschreibung':<25} {'Kategorie':<14} {'Betrag':>8}")  
    print("-" * 67)  

    for i, a in enumerate(ausgaben, 1):  
        print(  
            f"{i:<4} "  
            f"{a['datum']:<12} "  
            f"{a['beschreibung'][:24]:<25} "  
            f"{a['kategorie']:<14} "  
            f"€{a['betrag']:>7.2f}"  
        )  

    gesamt = sum(a["betrag"] for a in ausgaben)  
    print("-" * 67)  
    print(f"{'Gesamt':<53} €{gesamt:>7.2f}")  

# Zeigt eine Zusammenfassung der Ausgaben def summary(expenses):  
def zusammenfassung(ausgaben):  
    if not ausgaben:  
        print("\nKeine Ausgaben für die Zusammenfassung vorhanden.")  
        return  

    print("\n--- Zusammenfassung ---")  

    gesamt = sum(a["betrag"] for a in ausgaben)  
    groesste_ausgabe = max(a["betrag"] for a in ausgaben)  

    print(f"Gesamtausgaben:      €{gesamt:.2f}")  
    print(f"Anzahl der Einträge: {len(ausgaben)}")  
    print(f"Größte Ausgabe:      €{groesste_ausgabe:.2f}")  

    aktueller_monat = datetime.today().strftime("%Y-%m")  
    monatssumme = sum(  
        a["betrag"] for a in ausgaben  
        if a["datum"].startswith(aktueller_monat)  
    )  

    print(f"Diesen Monat:        €{monatssumme:.2f}")  

    print("\nNach Kategorie:")  

    kategorie_summen = {}  

    for a in ausgaben:  
        kategorie = a["kategorie"]  
        kategorie_summen[kategorie] = kategorie_summen.get(kategorie, 0) + a["betrag"]  

    for kategorie, betrag in sorted(kategorie_summen.items(), key=lambda x: -x[1]):  
        balken = "█" * int(betrag / gesamt * 20)  
        print(f"  {kategorie:<14} €{betrag:>7.2f}  {balken}")  

# Löscht eine ausgewählte Ausgabe def delete_expense(expenses):  
def ausgabe_loeschen(ausgaben):  
    ausgaben_anzeigen(ausgaben)  

    if not ausgaben:  
        return  

    try:  
        nummer = int(input("\nNummer zum Löschen eingeben (0 zum Abbrechen): "))  

        if nummer == 0:  
            return  

        entfernte_ausgabe = ausgaben.pop(nummer - 1)  
        speichere_ausgaben(ausgaben)  

        print(f"✓ Gelöscht: {entfernte_ausgabe['beschreibung']}")  

    except (ValueError, IndexError):  
        print("Ungültige Auswahl.")  

# Hauptmenü der Anwendung def main():  
def hauptmenue():  
    ausgaben = lade_ausgaben()  

    while True:  
        print("\n=== Ausgaben-Tracker ===")  
        print("1. Ausgabe hinzufügen")  
        print("2. Ausgaben anzeigen")  
        print("3. Zusammenfassung anzeigen")  
        print("4. Ausgabe löschen")  
        print("5. Beenden")  

        auswahl = input("Option wählen: ").strip()  

        if auswahl == "1":  
            ausgabe_hinzufuegen(ausgaben)  
        elif auswahl == "2":  
            ausgaben_anzeigen(ausgaben)  
        elif auswahl == "3":  
            zusammenfassung(ausgaben)  
        elif auswahl == "4":  
            ausgabe_loeschen(ausgaben)  
        elif auswahl == "5":  
            print("Auf Wiedersehen!")  
            break  
        else:  
            print("Ungültige Option.")  

# Programmeinstiegspunkt # Startet die Anwendung beim Ausführen der Datei  
if __name__ == "__main__":  
    hauptmenue()  



##########......Ende.....#######  