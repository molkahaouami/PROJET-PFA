import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

# ============================================================================
# SCRIPT D'ANALYSE DES DONNÉES DE VENTES E-COMMERCE
# ============================================================================

# 1. GÉNÉRER LE FICHIER ventes.csv
# ============================================================================

def generer_fichier_ventes(nom_fichier='ventes.csv'):
    """
    Crée un fichier CSV avec les données initiales de ventes
    """
    donnees = {
        'ID': [101, 102, 103, 104, 105, 106, 107, 108],
        'Prix': [15.0, 25.0, 10.0, 30.0, 12.5, 45.0, 20.0, 35.0],
        'Quantite': [3, 2, 5, 4, 10, 2, 8, 3],
        'Remise': [10, 5, 0, 15, 5, 20, 10, 0]
    }
    
    df = pd.DataFrame(donnees)
    df.to_csv(nom_fichier, index=False)
    print(f"✓ Fichier '{nom_fichier}' généré avec succès !\n")
    return df


# 2. CHARGER ET ANALYSER LES DONNÉES
# ============================================================================

def analyser_ventes(nom_fichier='ventes.csv'):
    """
    Charge le fichier CSV et effectue tous les calculs nécessaires
    """
    # Charger les données
    df = pd.read_csv(nom_fichier)
    print("=" * 70)
    print("DONNÉES INITIALES")
    print("=" * 70)
    print(df)
    print("\n")
    
    # 2. Calculer le CA Brut (Prix × Quantité)
    df['CA_Brut'] = df['Prix'] * df['Quantite']
    
    # 3. Calculer le CA Net (CA Brut - Remise en %)
    df['Montant_Remise'] = (df['CA_Brut'] * df['Remise']) / 100
    df['CA_Net'] = df['CA_Brut'] - df['Montant_Remise']
    
    # 4. Calculer la TVA (20% sur CA Net)
    df['TVA'] = df['CA_Net'] * 0.20
    
    # Calculer le CA TTC (CA Net + TVA)
    df['CA_TTC'] = df['CA_Net'] + df['TVA']
    
    return df


# 3. CALCULER LES STATISTIQUES PRINCIPALES
# ============================================================================

def calculer_statistiques(df):
    """
    Calcule et affiche les statistiques principales
    """
    print("=" * 70)
    print("STATISTIQUES PRINCIPALES")
    print("=" * 70)
    
    # 5. CA Total de l'entreprise
    ca_total_brut = df['CA_Brut'].sum()
    ca_total_net = df['CA_Net'].sum()
    tva_total = df['TVA'].sum()
    ca_total_ttc = df['CA_TTC'].sum()
    
    print(f"💰 Chiffre d'Affaires Brut Total : {ca_total_brut:,.2f} €")
    print(f"💰 Chiffre d'Affaires Net Total : {ca_total_net:,.2f} €")
    print(f"🏛️  TVA Total (20%) : {tva_total:,.2f} €")
    print(f"💳 Chiffre d'Affaires TTC Total : {ca_total_ttc:,.2f} €")
    print(f"💸 Montant Total des Remises : {df['Montant_Remise'].sum():,.2f} €\n")
    
    # 6. Identifier le produit avec le plus gros bénéfice
    id_meilleur_produit = df.loc[df['CA_Net'].idxmax(), 'ID']
    ca_net_max = df['CA_Net'].max()
    
    print(f"🏆 Produit avec le meilleur CA Net :")
    print(f"   ID: {int(id_meilleur_produit)} | CA Net: {ca_net_max:,.2f} €\n")
    
    # Statistiques complémentaires
    print(f"📊 Nombre de produits analysés : {len(df)}")
    print(f"📈 CA Net Moyen par produit : {df['CA_Net'].mean():,.2f} €")
    print(f"📈 CA Net Médian : {df['CA_Net'].median():,.2f} €")
    print(f"📉 Produit avec le CA Net le plus faible : {df.loc[df['CA_Net'].idxmin(), 'ID']} ({df['CA_Net'].min():,.2f} €)\n")
    
    return {
        'ca_brut_total': ca_total_brut,
        'ca_net_total': ca_total_net,
        'tva_total': tva_total,
        'ca_ttc_total': ca_total_ttc,
        'meilleur_produit_id': id_meilleur_produit,
        'ca_net_max': ca_net_max
    }


# 4. AFFICHER LES RÉSULTATS DÉTAILLÉS
# ============================================================================

def afficher_resultats_detailles(df):
    """
    Affiche les résultats détaillés pour chaque produit
    """
    print("=" * 70)
    print("RÉSULTATS DÉTAILLÉS PAR PRODUIT")
    print("=" * 70)
    
    # Créer une copie pour l'affichage
    df_affichage = df[['ID', 'Prix', 'Quantite', 'Remise', 'CA_Brut', 
                       'Montant_Remise', 'CA_Net', 'TVA', 'CA_TTC']].copy()
    
    # Afficher avec formatage
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    pd.set_option('display.max_colwidth', None)
    
    for idx, row in df_affichage.iterrows():
        print(f"\n📦 Produit ID {int(row['ID'])}:")
        print(f"   Prix unitaire : {row['Prix']:.2f} € | Quantité : {int(row['Quantite'])}")
        print(f"   CA Brut : {row['CA_Brut']:.2f} € | Remise ({int(row['Remise'])}%) : {row['Montant_Remise']:.2f} €")
        print(f"   CA Net : {row['CA_Net']:.2f} € | TVA : {row['TVA']:.2f} € | CA TTC : {row['CA_TTC']:.2f} €")


# 5. EXPORTER LES RÉSULTATS
# ============================================================================

def exporter_resultats(df, nom_fichier='resultats_final.csv'):
    """
    Exporte les résultats dans un fichier CSV
    """
    # Sélectionner toutes les colonnes dans l'ordre logique
    colonnes_export = ['ID', 'Prix', 'Quantite', 'Remise', 'CA_Brut', 
                       'Montant_Remise', 'CA_Net', 'TVA', 'CA_TTC']
    
    df_export = df[colonnes_export].copy()
    df_export.to_csv(nom_fichier, index=False)
    
    print("=" * 70)
    print("EXPORT DES RÉSULTATS")
    print("=" * 70)
    print(f"✓ Fichier '{nom_fichier}' créé avec succès !")
    print(f"✓ Nombre de lignes exportées : {len(df_export)}")
    print(f"✓ Colonnes exportées : {', '.join(colonnes_export)}\n")


# 6. GÉNÉRER DES GRAPHIQUES (BONUS)
# ============================================================================

def generer_graphiques(df):
    """
    Crée des graphiques pour visualiser les données
    """
    print("=" * 70)
    print("GÉNÉRATION DES GRAPHIQUES")
    print("=" * 70)
    
    # Configuration matplotlib
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # Figure avec 3 subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Analyse des Ventes E-Commerce', fontsize=16, fontweight='bold')
    
    # 1. CA Net par produit (Graphique en barres)
    ax1 = axes[0, 0]
    ax1.bar(df['ID'].astype(str), df['CA_Net'], color='#2ecc71', edgecolor='black', linewidth=1.5)
    ax1.set_title('CA Net par Produit', fontweight='bold', fontsize=12)
    ax1.set_xlabel('ID Produit', fontweight='bold')
    ax1.set_ylabel('CA Net (€)', fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # Ajouter les valeurs sur les barres
    for i, v in enumerate(df['CA_Net']):
        ax1.text(i, v + 2, f'{v:.2f}€', ha='center', fontsize=9)
    
    # 2. CA Brut vs CA Net (Comparaison)
    ax2 = axes[0, 1]
    x_pos = range(len(df))
    width = 0.35
    ax2.bar([i - width/2 for i in x_pos], df['CA_Brut'], width, label='CA Brut', color='#3498db', edgecolor='black', linewidth=1.5)
    ax2.bar([i + width/2 for i in x_pos], df['CA_Net'], width, label='CA Net', color='#2ecc71', edgecolor='black', linewidth=1.5)
    ax2.set_title('Comparaison CA Brut vs CA Net', fontweight='bold', fontsize=12)
    ax2.set_xlabel('ID Produit', fontweight='bold')
    ax2.set_ylabel('Montant (€)', fontweight='bold')
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(df['ID'].astype(str))
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)
    
    # 3. Montant des remises par produit (Pie chart)
    ax3 = axes[1, 0]
    colors = plt.cm.Set3(range(len(df)))
    wedges, texts, autotexts = ax3.pie(df['Montant_Remise'], labels=df['ID'].astype(str), 
                                         autopct='%1.1f%%', colors=colors, startangle=90)
    ax3.set_title('Distribution des Remises', fontweight='bold', fontsize=12)
    for autotext in autotexts:
        autotext.set_color('black')
        autotext.set_fontweight('bold')
    
    # 4. TVA générée par produit (Graphique en barres)
    ax4 = axes[1, 1]
    ax4.bar(df['ID'].astype(str), df['TVA'], color='#e74c3c', edgecolor='black', linewidth=1.5)
    ax4.set_title('TVA par Produit', fontweight='bold', fontsize=12)
    ax4.set_xlabel('ID Produit', fontweight='bold')
    ax4.set_ylabel('Montant TVA (€)', fontweight='bold')
    ax4.grid(axis='y', alpha=0.3)
    
    # Ajouter les valeurs sur les barres
    for i, v in enumerate(df['TVA']):
        ax4.text(i, v + 0.5, f'{v:.2f}€', ha='center', fontsize=9)
    
    plt.tight_layout()
    
    # Sauvegarder et afficher
    nom_graphique = 'analyse_ventes.png'
    plt.savefig(nom_graphique, dpi=300, bbox_inches='tight')
    print(f"✓ Graphique '{nom_graphique}' généré avec succès !")
    
    plt.show()


# 7. FONCTION PRINCIPALE
# ============================================================================

def main():
    """
    Exécute le pipeline complet d'analyse des ventes
    """
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "ANALYSE DES DONNÉES DE VENTES" + " " * 25 + "║")
    print("╚" + "=" * 68 + "╝")
    print("\n")
    
    try:
        # Étape 1 : Générer le fichier ventes.csv
        df = generer_fichier_ventes('ventes.csv')
        
        # Étape 2-4 : Analyser et calculer
        df = analyser_ventes('ventes.csv')
        
        # Afficher les résultats détaillés
        afficher_resultats_detailles(df)
        print("\n")
        
        # Calculer et afficher les statistiques
        stats = calculer_statistiques(df)
        
        # Étape 5 : Exporter les résultats
        exporter_resultats(df, 'resultats_final.csv')
        
        # BONUS : Générer les graphiques
        print("Souhaitez-vous générer les graphiques ? (Oui/Non) : ", end="")
        reponse = input().strip().lower()
        if reponse in ['oui', 'o', 'yes', 'y']:
            generer_graphiques(df)
        else:
            print("Graphiques non générés.\n")
        
        print("=" * 70)
        print("✓ ANALYSE TERMINÉE AVEC SUCCÈS !")
        print("=" * 70)
        print(f"📁 Fichiers générés :")
        print(f"   • ventes.csv (données source)")
        print(f"   • resultats_final.csv (résultats avec tous les calculs)")
        print("=" * 70 + "\n")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'exécution : {str(e)}")
        print(f"   Veuillez vérifier que pandas est installé : pip install pandas matplotlib")


# ============================================================================
# POINT D'ENTRÉE
# ============================================================================

if __name__ == "__main__":
    main()