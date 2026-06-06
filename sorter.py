import os
import time

# --- 1. Algorithmen ---
def bubble_sort(arr):
    # Simpler Swap-Algorithmus - gut als langsame Baseline für den Speed-Test
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j+1]: arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def quick_sort(arr):
    # Divide & Conquer Ansatz - deutlich performanter
    if len(arr) <= 1: return arr
    pivot = arr[0]
    # List-Comprehensions halten den Code schön clean
    return quick_sort([x for x in arr[1:] if x <= pivot]) + [pivot] + quick_sort([x for x in arr[1:] if x > pivot])

# --- 2. Main Programm ---
def main():
    while True:
        # UI säubern (Clear Screen für einen aufgeräumten Look)
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("╭────────────────────────────────────────╮")
        print("│       MINIMALIST SORTING SYSTEM        │")
        print("╰────────────────────────────────────────╯\n")
        
        # 1. Datenquelle
        print("Woher kommen die Daten?")
        print("[1] Direkte Konsoleneingabe")
        print("[2] Aus einer Datei (.txt oder .md)\n")
        src = input("Wahl (1/2): ").strip()
        
        print("\n" + "─" * 40)
        
        # Daten einlesen (strikte Komma-Trennung)
        if src == '1':
            raw_input = input("Werte eingeben (strikt mit Komma getrennt, z.B. 4,8,2): ")
            raw = raw_input.split(',')
        else:
            print("INFO ZUM DATEI-IMPORT:")
            print("1. Die Datei muss im exakt selben Ordner wie dieses Python-Skript liegen.")
            print("2. Alle Werte in der Datei MÜSSEN durch Kommas getrennt sein.")
            print("3. Beispiel: apfel, birne, banane\n")
            file = input("Dateiname inkl. Endung (z.B. daten.txt): ").strip()
            
            # Datei lesen und am Komma splitten
            raw = open(file).read().split(',') if os.path.exists(file) else []

        # Whitespaces entfernen und leere Einträge (durch z.B. versehentliche Doppelkommas) filtern
        raw = [x.strip() for x in raw if x.strip()]

        if not raw: 
            print("\n[!] Keine gültigen Daten gefunden. Neustart...")
            time.sleep(2)
            continue

        print("─" * 40 + "\n")

        # 2. Datentyp
        print("Welcher Datentyp liegt vor?")
        print("[1] Zahlen (Numerisch)")
        print("[2] Text (Alphabetisch)\n")
        mode = input("Wahl (1/2): ").strip()
        
        try:
            # Type-Casting mit Error-Handling
            data = [float(x) for x in raw] if mode == '1' else [x.lower() for x in raw]
        except ValueError:
            print("\n[!] Type-Error: Du hast 'Zahlen' gewählt, aber Text eingegeben.")
            time.sleep(2.5)
            continue

        print("\n" + "─" * 40 + "\n")

        # 3. Algorithmus
        print("Welcher Algorithmus soll testen?")
        print("[1] Bubble Sort (Langsam, zum Vergleich)")
        print("[2] Quick Sort (Custom Code)")
        print("[3] Timsort (Pythons native C-Implementation)\n")
        algo = input("Wahl (1/2/3): ").strip()
        
        print("\n" + "─" * 40)
        
        # Start der Zeitmessung (perf_counter ist deutlich genauer als time.time)
        start_time = time.perf_counter()
        
        # Ausführung
        match algo:
            case '1': sorted_data = bubble_sort(data)
            case '2': sorted_data = quick_sort(data)
            case '3': sorted_data = sorted(data)
            case _: 
                print("\n[!] Ungültige Wahl.")
                time.sleep(2)
                continue
                
        # Ende der Zeitmessung (in Millisekunden umrechnen)
        end_time = time.perf_counter()
        time_taken = (end_time - start_time) * 1000

        # 4. Cleaner Output
        print("\n" + " ERGEBNIS ".center(40, "="))
        
        # .0 bei glatten Zahlen entfernen für eine bessere Optik im Array
        if mode == '1':
            print([int(x) if x.is_integer() else x for x in sorted_data])
        else:
            print(sorted_data)
            
        print("=" * 40)
        print(f"⏱️  Dauer: {time_taken:.4f} Millisekunden\n")

        # 5. Repeat-Loop check
        if input("Nochmal? (y/n): ").strip().lower() != 'y':
            print("\nSkript beendet.")
            break

if __name__ == "__main__":
    main()