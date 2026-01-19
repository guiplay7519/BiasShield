import pandas as pd

def make_sitrep(df: pd.DataFrame) -> str:
    n = len(df)
    avg = df["score"].mean() if n else 0

    top = df.sort_values("score", ascending=False).head(5)[["score", "texte"]]
    top_lines = "\n".join([f"- ({row.score:.0f}) {row.texte[:160]}..." for _, row in top.iterrows()])

    src_block = ""
    if "source" in df.columns:
        src = df.groupby("source")["score"].mean().sort_values(ascending=False).head(5)
        src_block = "\n".join([f"- {k}: {v:.1f}" for k, v in src.items()])
        src_block = f"\n## Sources (score moyen)\n{src_block}\n"

    author_block = ""
    if "auteur" in df.columns:
        au = df.groupby("auteur")["score"].mean().sort_values(ascending=False).head(5)
        author_block = "\n".join([f"- {k}: {v:.1f}" for k, v in au.items()])
        author_block = f"\n## Auteurs (score moyen)\n{author_block}\n"

    md = f"""# Rapport de situation (SITREP)

## Synthèse
- Volume analysé : **{n}** messages
- Score moyen : **{avg:.1f}/100**

## Messages à vérifier en priorité (top 5)
{top_lines}

{src_block}
{author_block}

## Limites
- Heuristique basée sur lexiques : elle **signale** des risques, ne “prouve” pas la désinformation.
- Faux positifs possibles (humour, citation, contexte manquant).
"""
    return md
