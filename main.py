import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import csv
from SZJ_munkaido import SZJ_munkaora, SZJ_statisztika


class SZJ_MunkaidoApp:
    def __init__(self, root):
        self.root = root
        self.adatok = []
        root.title('Munkaidő-nyilvántartó')
        root.geometry('850x500')
        root.minsize(760, 450)
        panel = ttk.Frame(root, padding=15)
        panel.pack(fill='both', expand=True)
        ttk.Label(panel, text='Munkaidő-nyilvántartó', font=('Arial', 20, 'bold')).pack(anchor='w', pady=(0, 12))
        urlap = ttk.Frame(panel)
        urlap.pack(fill='x')
        self.mezok = []
        for i, (nev, alap) in enumerate(zip(('Dolgozó', 'Dátum (ÉÉÉÉ-HH-NN)', 'Kezdés', 'Befejezés', 'Szünet (perc)'), ('', datetime.now().strftime('%Y-%m-%d'), '08:00', '16:30', '30'))):
            ttk.Label(urlap, text=nev).grid(row=0, column=i, sticky='w', padx=3)
            mezo = ttk.Entry(urlap, width=19)
            mezo.insert(0, alap)
            mezo.grid(row=1, column=i, padx=3, pady=5, sticky='ew')
            urlap.columnconfigure(i, weight=1)
            self.mezok.append(mezo)
        gombok = ttk.Frame(panel)
        gombok.pack(fill='x', pady=10)
        for felirat, muvelet in [('Rögzítés', self.SZJ_rogzit), ('Kijelölt sor törlése', self.SZJ_torol), ('CSV mentése', self.SZJ_ment)]:
            ttk.Button(gombok, text=felirat, command=muvelet).pack(side='left', padx=(0, 8))
        oszlopok = ('Dolgozó', 'Dátum', 'Kezdés', 'Befejezés', 'Szünet (perc)', 'Munkaóra')
        self.tabla = ttk.Treeview(panel, columns=oszlopok, show='headings', selectmode='browse')
        for oszlop in oszlopok:
            self.tabla.heading(oszlop, text=oszlop)
            self.tabla.column(oszlop, width=115, anchor='center')
        self.tabla.pack(fill='both', expand=True)
        self.ossz = ttk.Label(panel, wraplength=720)
        self.ossz.pack(anchor='w', pady=12)
        root.bind('<Return>', self.SZJ_rogzit)
        self.SZJ_frissit()

    def SZJ_rogzit(self, event=None):
        try:
            nev, datum, kezdes, vege, szunet = [m.get().strip() for m in self.mezok]
            if not nev:
                raise ValueError('Add meg a dolgozó nevét!')
            datum = datetime.strptime(datum, '%Y-%m-%d').strftime('%Y-%m-%d')
            if any(s[0].casefold() == nev.casefold() and s[1] == datum for s in self.adatok):
                raise ValueError('Ehhez a dolgozóhoz és naphoz már tartozik bejegyzés.')
            ora = SZJ_munkaora(kezdes, vege, int(szunet))
            self.adatok.append((nev, datum, kezdes, vege, int(szunet), ora))
            self.SZJ_frissit()
        except ValueError as hiba:
            messagebox.showerror('Hibás adat', str(hiba))

    def SZJ_frissit(self):
        for elem in self.tabla.get_children():
            self.tabla.delete(elem)
        for i, sor in enumerate(self.adatok):
            self.tabla.insert('', 'end', iid=str(i), values=(*sor[:-1], f'{sor[-1]:.2f}'))
        orak = [s[-1] for s in self.adatok]
        atlag, median, szoras = SZJ_statisztika(orak)
        self.ossz.config(text=f'Bejegyzések: {len(orak)} | Összesen: {sum(orak):.2f} óra | Átlag: {atlag:.2f} | Medián: {median:.2f} | Szórás: {szoras:.2f} óra')

    def SZJ_torol(self):
        kijelolt = self.tabla.selection()
        if kijelolt and messagebox.askyesno('Törlés', 'Törlöd a kijelölt bejegyzést?'):
            del self.adatok[int(kijelolt[0])]
            self.SZJ_frissit()

    def SZJ_ment(self):
        if not self.adatok:
            messagebox.showinfo('Mentés', 'Nincs menthető adat.')
            return
        ut = filedialog.asksaveasfilename(defaultextension='.csv', filetypes=[('CSV fájl', '*.csv')])
        if not ut:
            return
        try:
            with open(ut, 'w', encoding='utf-8-sig', newline='') as fajl:
                iro = csv.writer(fajl, delimiter=';')
                iro.writerow(('Dolgozó', 'Dátum', 'Kezdés', 'Befejezés', 'Szünet (perc)', 'Munkaóra'))
                iro.writerows([(*s[:-1], f'{s[-1]:.2f}'.replace('.', ',')) for s in self.adatok])
            messagebox.showinfo('Mentés', 'Az adatok mentése sikeres.')
        except OSError as hiba:
            messagebox.showerror('Mentési hiba', str(hiba))


if __name__ == '__main__':
    root = tk.Tk()
    app = SZJ_MunkaidoApp(root)
    root.mainloop()
