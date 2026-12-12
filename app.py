import json
import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime

# ==========================================
# 1. CONFIGURATION DE LA PAGE
# ==========================================

st.set_page_config(
    page_title="Évaluation des ménages - Dschang",
    page_icon="🏠",
    layout="centered"
)

# ==========================================
# DESIGN ET COULEURS DE L'APPLICATION
# ==========================================

st.markdown("""
<style>
/* Titres des sections */
h2 {
    background: #EAF5FC;
    padding: 12px 16px;
    border-left: 5px solid #2196D2;
    border-radius: 8px;
    margin-top: 25px;
}

/* Bouton d'enregistrement */
.stFormSubmitButton button {
    background: linear-gradient(90deg, #123B63, #2196D2) !important;
    min-height: 48px;
    font-size: 16px !important;
}
/* Fond général */
.stApp {
    background: linear-gradient(135deg, #EAF5FC 0%, #FFFFFF 55%, #E5F1FA 100%);
}

/* Zone principale */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 950px;
}

/* Grand titre */
h1 {
    color: #123B63 !important;
    font-weight: 800 !important;
    text-align: center;
}

/* Sous-titres */
h2, h3 {
    color: #176B9B !important;
    font-weight: 700 !important;
}

/* Paragraphes */
p, label, .stMarkdown {
    color: #263B50;
}

/* Formulaire */
[data-testid="stForm"] {
    background-color: #FFFFFF;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #B9D9ED;
    box-shadow: 0 4px 15px rgba(18, 59, 99, 0.10);
}

/* Champs de saisie */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #F5FAFE !important;
    border: 1px solid #9BC9E5 !important;
    border-radius: 9px !important;
}

/* Menus déroulants */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #F5FAFE;
    border-radius: 9px;
    border-color: #9BC9E5;
}

/* Boutons */
.stButton button,
.stFormSubmitButton button,
.stDownloadButton button {
    background-color: #176B9B !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: bold !important;
    padding: 10px 20px !important;
    transition: 0.3s;
}

/* Effet au passage de la souris */
.stButton button:hover,
.stFormSubmitButton button:hover,
.stDownloadButton button:hover {
    background-color: #123B63 !important;
    border: none !important;
}

/* Séparateurs */
hr {
    border-color: #B9D9ED !important;
}

/* Messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Tableaux */
[data-testid="stDataFrame"] {
    border: 1px solid #B9D9ED;
    border-radius: 10px;
}

/* Pied de page */
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# Dossier de stockage
DOSSIER = Path("data")
DOSSIER.mkdir(exist_ok=True)
FICHIER = DOSSIER / "menages.csv"

# ==========================================
# TABLEAU DE BORD
# ==========================================

st.subheader("📊 Tableau de bord")

if FICHIER.exists():
    tableau = pd.read_csv(FICHIER)
    total_menages = len(tableau)
    total_difficultes = (
        tableau["Difficultes_alimentaires"]
        .astype(str)
        .str.lower()
        .eq("oui")
        .sum()
    )
    total_personnes = tableau["Nombre_personnes"].sum()
else:
    total_menages = 0
    total_difficultes = 0
    total_personnes = 0

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🏠 Ménages enregistrés", total_menages)
with col2:
    st.metric("⚠️ Ménages déclarant des difficultés", total_difficultes)
with col3:
    st.metric("👥 Personnes concernées", int(total_personnes))

st.divider()

# ==========================================
# BANDEAU PRINCIPAL
# ==========================================

st.markdown("""
<div style="
    background: linear-gradient(120deg, #123B63, #2196D2);
    padding: 28px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 5px 15px rgba(18,59,99,0.20);
">
    <h1 style="color:white !important; font-size:32px;">
        🏠 SYSTÈME INTELLIGENT
    </h1>
    <p style="color:white !important; font-size:17px;">
        Évaluation de la vulnérabilité des ménages
        à l'insécurité alimentaire
    </p>
    <p style="color:#EAF5FC !important;">
        📍 Ville de Dschang - Cameroun
    </p>
</div>
""", unsafe_allow_html=True)

st.info(
    "Ce formulaire permet de recueillir des informations "
    "sur les conditions de vie et l'accès alimentaire des ménages."
)

st.divider()

# ==========================================
# 3. FORMULAIRE DE SAISIE
# ==========================================

with st.form("formulaire_menage"):
    # Composition du ménage
    st.header("👨‍👩‍👧 Composition du ménage")

    nombre_personnes = st.number_input(
        "Combien de personnes composent ce ménage ?",
        min_value=1,
        max_value=30,
        value=1,
        step=1
    )

    st.markdown("### Informations sur les membres")

    membres = []
    for i in range(int(nombre_personnes)):
        st.markdown(f"#### Membre {i + 1}")

        col1, col2 = st.columns(2)

        with col1:
            nom = st.text_input(
                "Nom ou identifiant",
                key=f"nom_{i}"
            )
            age = st.number_input(
                "Âge",
                min_value=0,
                max_value=120,
                value=18,
                key=f"age_{i}"
            )

        with col2:
            sexe = st.selectbox(
                "Sexe",
                ["Masculin", "Féminin"],
                key=f"sexe_{i}"
            )
            lien = st.selectbox(
                "Lien avec le chef du ménage",
                ["Chef du ménage", "Conjoint(e)", "Enfant", "Parent", "Autre"],
                key=f"lien_{i}"
            )

        membres.append({
            "nom": nom,
            "age": age,
            "sexe": sexe,
            "lien": lien
        })

        st.divider()

    # --------------------------------------
    # A. INFORMATIONS GÉNÉRALES
    # --------------------------------------
    st.header("1. Informations générales")

    code = st.text_input(
        "Code du ménage *",
        placeholder="Exemple : M001"
    )

    quartier = st.selectbox(
        "Quartier de résidence *",
        [
            "Choisir un quartier",
            "Centre-ville",
            "Foreke",
            "Tsinkop",
            "Mingmeto",
            "Haoussa",
            "Autre"
        ]
    )

    if quartier == "Autre":
        autre_quartier = st.text_input("Précisez le quartier")
    else:
        autre_quartier = ""

    st.divider()

    # --------------------------------------
    # B. INFORMATIONS ÉCONOMIQUES
    # --------------------------------------
    st.header("2. Informations économiques")

    source_revenus = st.selectbox(
        "Quelle est la principale source de revenus du ménage ?",
        [
            "Choisir une source",
            "Emploi salarié",
            "Commerce",
            "Agriculture",
            "Élevage",
            "Activité informelle",
            "Aide familiale",
            "Autre"
        ]
    )

    revenu = st.selectbox(
        "Quel est le niveau approximatif du revenu mensuel du ménage ?",
        [
            "Choisir une tranche",
            "Moins de 50 000 FCFA",
            "50 000 à 100 000 FCFA",
            "100 001 à 200 000 FCFA",
            "200 001 à 300 000 FCFA",
            "Plus de 300 000 FCFA",
            "Ne sait pas / Préfère ne pas répondre"
        ]
    )

    activite = st.text_input(
        "Activité principale du ménage (facultatif)",
        placeholder="Exemple : petit commerce"
    )

    st.divider()

    # --------------------------------------
    # C. ACCÈS ALIMENTAIRE
    # --------------------------------------
    st.header("3. Accès alimentaire")

    difficulte = st.radio(
        "Le ménage rencontre-t-il des difficultés pour obtenir suffisamment de nourriture ?",
        ["Oui", "Non"]
    )

    repas = st.selectbox(
        "Combien de repas le ménage prend-il généralement par jour ?",
        ["1 repas", "2 repas", "3 repas", "Plus de 3 repas", "Variable"]
    )

    reduction = st.radio(
        "Le ménage a-t-il déjà dû réduire la quantité de nourriture consommée faute de ressources ?",
        ["Oui", "Non", "Ne sait pas"]
    )

    qualite = st.radio(
        "Le ménage rencontre-t-il des difficultés à obtenir des aliments variés ?",
        ["Oui", "Non", "Parfois"]
    )

    st.divider()

    # --------------------------------------
    # D. STRATÉGIES D'ADAPTATION
    # --------------------------------------
    st.header("4. Stratégies d'adaptation")

    st.write(
        "Que fait généralement le ménage lorsqu'il ne dispose pas "
        "de suffisamment de nourriture ?"
    )

    strategies = st.multiselect(
        "Sélectionnez les stratégies utilisées",
        [
            "Emprunter de l'argent",
            "Emprunter de la nourriture",
            "Réduire le nombre de repas",
            "Consommer des aliments moins préférés",
            "Demander de l'aide à la famille",
            "Demander de l'aide à des proches",
            "Aucune de ces stratégies",
            "Autre"
        ]
    )

    st.divider()

    # --------------------------------------
    # E. OBSERVATIONS
    # --------------------------------------
    st.header("5. Observations complémentaires")

    observations = st.text_area(
        "Observations de l'enquêteur (facultatif)",
        placeholder="Ajoutez ici des informations complémentaires..."
    )

    st.caption("* Champs obligatoires")

    # Bouton d'enregistrement
    enregistrer = st.form_submit_button(
        "💾 Enregistrer les informations",
        use_container_width=True
    )

# ==========================================
# 4. VALIDATION ET ENREGISTREMENT
# ==========================================

if enregistrer:

    erreurs = []

    if not code.strip():
        erreurs.append("Le code du ménage est obligatoire.")

    if quartier == "Choisir un quartier":
        erreurs.append("Veuillez sélectionner un quartier.")

    if quartier == "Autre" and not autre_quartier.strip():
        erreurs.append("Veuillez préciser le quartier.")

    if source_revenus == "Choisir une source":
        erreurs.append("Veuillez sélectionner une source de revenus.")

    if revenu == "Choisir une tranche":
        erreurs.append("Veuillez sélectionner une tranche de revenus.")

    if not strategies:
        erreurs.append("Veuillez sélectionner au moins une stratégie, ou 'Aucune de ces stratégies'.")

    if "Aucune de ces stratégies" in strategies and len(strategies) > 1:
        erreurs.append("Si aucune stratégie n'est utilisée, ne sélectionnez pas d'autres stratégies.")

    if membres and not membres[0]["nom"].strip():
        erreurs.append("Le nom du premier membre (chef de ménage) est obligatoire.")

    if erreurs:
        for erreur in erreurs:
            st.error(erreur)
    else:
        quartier_final = autre_quartier.strip() if quartier == "Autre" else quartier

        nouveau_menage = {
            "Date_enregistrement": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Code_menage": code.strip().upper(),
            "Quartier": quartier_final,
            "Nombre_personnes": nombre_personnes,
            "Membres": json.dumps(membres, ensure_ascii=False),
            "Source_revenus": source_revenus,
            "Revenu_mensuel": revenu,
            "Activite_principale": activite,
            "Difficultes_alimentaires": difficulte,
            "Nombre_repas": repas,
            "Reduction_quantite": reduction,
            "Diversite_alimentaire": qualite,
            "Strategies_adaptation": ", ".join(strategies),
            "Observations": observations
        }

        # Vérifier les doublons
        if FICHIER.exists():
            anciens = pd.read_csv(FICHIER)
            if anciens["Code_menage"].astype(str).str.upper().eq(code.strip().upper()).any():
                st.error("Ce code de ménage existe déjà. Veuillez utiliser un autre code.")
                st.stop()

            nouveaux = pd.concat(
                [anciens, pd.DataFrame([nouveau_menage])],
                ignore_index=True
            )
        else:
            nouveaux = pd.DataFrame([nouveau_menage])

        # Sauvegarder les données
        nouveaux.to_csv(FICHIER, index=False, encoding="utf-8-sig")

        st.success("✅ Informations enregistrées avec succès !")

        st.subheader("Récapitulatif du ménage")
        st.write("**Code :**", code.upper())
        st.write("**Quartier :**", quartier_final)
        st.write("**Nombre de personnes :**", nombre_personnes)
        st.write("**Source de revenus :**", source_revenus)
        st.write("**Difficultés alimentaires :**", difficulte)

        st.info("Les informations ont été sauvegardées dans le fichier data/menages.csv.")

# ==========================================
# 5. AFFICHAGE DES DONNÉES ENREGISTRÉES (DESIGN CARTES)
# ==========================================

st.divider()
st.header("6. Données enregistrées")

if FICHIER.exists():
    donnees = pd.read_csv(FICHIER)

    st.metric("Nombre total de ménages enregistrés", len(donnees))

    with st.expander("Consulter les détails des ménages enregistrés"):

        # --- Affichage des cartes pour chaque ménage ---
        for index, row in donnees.iterrows():
            st.markdown(f"### 🏠 Ménage {row['Code_menage']}")
            
            # Convertir la chaîne JSON des membres en liste Python
            try:
                liste_membres = json.loads(row['Membres']) if pd.notna(row['Membres']) else []
            except:
                liste_membres = []
            
            st.markdown(f"**Quartier :** {row['Quartier']} | **Nombre de personnes :** {row['Nombre_personnes']}")
            
            if liste_membres:
                for i, membre in enumerate(liste_membres):
                    # Création de la carte HTML pour chaque membre
                    st.markdown(f"""
                    <div style="
                        background-color: #F8FAFC;
                        border: 1px solid #E2E8F0;
                        border-radius: 12px;
                        padding: 15px;
                        margin-bottom: 10px;
                        display: flex;
                        justify-content: space-between;
                        align-items: center;
                        box-shadow: 0 2px 5px rgba(0,0,0,0.02);
                    ">
                        <div style="display: flex; align-items: center; gap: 15px;">
                            <div style="font-size: 24px; color: #2196D2;">👤</div>
                            <div>
                                <div style="font-weight: bold; font-size: 16px; color: #123B63;">
                                    Membre {i+1}
                                </div>
                                <div style="color: #64748B; font-size: 14px;">
                                    {membre.get('lien', 'Non précisé')} · {membre.get('age', '?')} ans · {membre.get('sexe', 'Non précisé')}
                                </div>
                            </div>
                        </div>
                        <div style="
                            background-color: #EAF5FC;
                            color: #176B9B;
                            padding: 4px 12px;
                            border-radius: 20px;
                            font-size: 12px;
                            font-weight: 600;
                        ">
                            Membre
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("Aucun membre détaillé pour ce ménage.")
            
            st.divider()

    # Bouton de téléchargement
    fichier_csv = donnees.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        "📥 Télécharger les données (CSV)",
        data=fichier_csv,
        file_name="donnees_menages_dschang.csv",
        mime="text/csv"
    )

else:
    st.warning("Aucun ménage n'a encore été enregistré.")

# ==========================================
# 6. PIED DE PAGE
# ==========================================

st.divider()
st.caption(
    "Projet académique - Système intelligent "
    "à base de connaissances - Ville de Dschang"
)