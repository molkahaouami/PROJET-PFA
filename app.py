import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

df = None  # variable globale


# ==============================
# Charger les données
# ==============================
def charger_donnees():
    global df
    try:
        df = pd.read_csv("ventes.csv")

        df['CA_Brut'] = df['Prix'] * df['Quantite']
        df['Remise_Montant'] = df['CA_Brut'] * df['Remise'] / 100
        df['CA_Net'] = df['CA_Brut'] - df['Remise_Montant']
        df['TVA'] = df['CA_Net'] * 0.20

        afficher_tableau()
        messagebox.showinfo("Succès", "Données chargées avec succès")

    except Exception as e:
        messagebox.showerror("Erreur", str(e))


# ==============================
# Afficher tableau
# ==============================
def afficher_tableau():
    for row in table.get_children():
        table.delete(row)

    for _, row in df.iterrows():
        table.insert("", "end", values=list(row))


# ==============================
# Afficher les 4 graphiques
# ==============================
def afficher_graphiques():
    try:
        if df is None:
            messagebox.showwarning("Attention", "Chargez les données d'abord !")
            return

        fig, axes = plt.subplots(2, 2, figsize=(12, 8))
        fig.suptitle("Analyse des ventes", fontsize=14)

        # 1. CA Net
        axes[0, 0].bar(df['ID'], df['CA_Net'])
        axes[0, 0].set_title("CA Net par produit")

        # 2. CA Brut vs Net
        x = range(len(df))
        axes[0, 1].bar(x, df['CA_Brut'], width=0.4, label="CA Brut")
        axes[0, 1].bar([i + 0.4 for i in x], df['CA_Net'], width=0.4, label="CA Net")
        axes[0, 1].set_title("CA Brut vs CA Net")
        axes[0, 1].legend()

        # 3. Remises (pie)
        axes[1, 0].pie(df['Remise_Montant'], labels=df['ID'], autopct='%1.1f%%')
        axes[1, 0].set_title("Répartition des remises")

        # 4. TVA
        axes[1, 1].bar(df['ID'], df['TVA'])
        axes[1, 1].set_title("TVA par produit")

        plt.tight_layout()
        plt.show()

    except Exception as e:
        messagebox.showerror("Erreur", str(e))


# ==============================
# Interface
# ==============================
fenetre = tk.Tk()
fenetre.title("Analyse des ventes")
fenetre.geometry("900x500")

# Boutons
btn_load = tk.Button(fenetre, text="Charger CSV", command=charger_donnees)
btn_load.pack(pady=5)

btn_graph = tk.Button(fenetre, text="Afficher graphiques", command=afficher_graphiques)
btn_graph.pack(pady=5)

# Tableau
colonnes = ["ID", "Prix", "Quantite", "Remise", "CA_Brut", "Remise_Montant", "CA_Net", "TVA"]

table = ttk.Treeview(fenetre, columns=colonnes, show="headings")

for col in colonnes:
    table.heading(col, text=col)
    table.column(col, width=100)

table.pack(expand=True, fill="both")

fenetre.mainloop()