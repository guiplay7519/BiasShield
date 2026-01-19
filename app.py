import streamlit as st
import pandas as pd
from analyzer import analyze_text
from report import make_sitrep

st.set_page_config(page_title="BiasShield", layout="wide")
st.title("BiasShield — Détection de signaux manipulatoires (biais cognitifs)")

uploaded = st.file_uploader("Importe un CSV (colonnes: date, source, auteur, texte, url optionnel)", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
    if "texte" not in df.columns:
        st.error("Le CSV doit contenir une colonne 'texte'.")
        st.stop()

    results = df["texte"].astype(str).apply(analyze_text)
    df["score"] = results.apply(lambda r: r["score"])
    df["raisons"] = results.apply(lambda r: ", ".join(r["reasons"]))

    st.subheader("Résultats")
    c1, c2 = st.columns([2, 1])
    with c1:
        st.dataframe(df.sort_values("score", ascending=False), use_container_width=True)
    with c2:
        st.metric("Score moyen", f"{df['score'].mean():.1f}/100")
        st.metric("Max", f"{df['score'].max():.0f}/100")
        st.metric("Min", f"{df['score'].min():.0f}/100")

    st.subheader("Rapport de situation (copier-coller)")
    md = make_sitrep(df)
    st.text_area("SITREP", md, height=350)

    st.download_button("Télécharger le rapport (.md)", md, file_name="sitrep.md")
else:
    st.info("Charge un CSV pour lancer l’analyse.")
    st.markdown("""
**Exemple de lignes CSV**
- date,source,auteur,texte,url  
- 2026-01-01,forumX,user42,"C'EST URGENT !!! On nous cache la vérité...",  
""")
