# Munkaidő-nyilvántartó alkalmazás

Hallgató: Szabó Judit

## Feladat
A program napi munkaidőadatokat rögzít, ellenőrzi a bevitt értékeket, kiszámítja a nettó munkaidőt, statisztikát jelenít meg és CSV-exportot biztosít. Egy dolgozóhoz naponta egy, éjfélen át nem nyúló műszak rögzíthető. Az adatok a program bezárásakor elvesznek, ezért előtte exportálni kell őket. Bemutatáshoz fiktív neveket használjunk.

## Indítás
Python 3.10 vagy újabb, Tkinter támogatással. Külső pip csomag nem szükséges. A két Python-fájl legyen ugyanabban a mappában. PyCharmban a main.py futtatandó, vagy terminálban: `python main.py`.

## Modulok és függvények
- datetime (feltételezett tanult modul): datetime.now(), datetime.strptime(), strftime(), total_seconds().
- statistics (bemutatandó modul): mean() – átlag, median() – medián, pstdev() – a rögzített teljes adathalmaz szórása.
- tkinter, ttk, messagebox, filedialog (grafikus felület): Tk(), Frame(), Label(), Entry(), Button(), Treeview(), pack(), grid(), bind(), mainloop(), showerror(), showinfo(), askyesno(), asksaveasfilename().
- csv (fájlkezelés): writer(), writerow(), writerows().
- SZJ_munkaido (saját modul): SZJ_munkaora(), SZJ_statisztika().

## Saját osztály
SZJ_MunkaidoApp: felület és eseménykezelés. Metódusai: __init__(), SZJ_rogzit(), SZJ_frissit(), SZJ_torol(), SZJ_ment(). A Rögzítés gomb és az Enter billentyű adatot rögzít; a törlés és mentés gombok a megfelelő metódust hívják.

## Kipróbálás
08:00–16:30, 30 perc szünet: 8 óra. Második dolgozó: 08:00–14:30, 30 perc szünet: 6 óra. Összesen 14, átlag és medián 7, szórás 1 óra. Próbáljuk ki a negatív szünetet, a duplikált napot, a törlést és a CSV-mentést is.
