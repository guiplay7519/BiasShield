import re

LEX = {
    "urgence": [
        r"\burgent\b", r"\bmaintenant\b", r"\btout de suite\b", r"\bdernière chance\b",
        r"\bavant qu'il ne soit trop tard\b", r"\bdépêchez(-| )vous\b"
    ],
    "peur": [
        r"\bdanger\b", r"\bmenace\b", r"\bcatastrophe\b", r"\bils vont\b", r"\bon va mourir\b",
        r"\bexplose\b", r"\bterror\b", r"\bpanique\b"
    ],
    "autorite": [
        r"\bofficiel\b", r"\bexpert(s)?\b", r"\bpreuve(s)?\b", r"\bsource sûre\b",
        r"\bles médias mentent\b", r"\bon nous cache\b", r"\bla vérité\b"
    ],
    "polarisation": [
        r"\beux\b", r"\bnous\b", r"\btra[iî]tres?\b", r"\bvendu(s)?\b",
        r"\bréveillez(-| )vous\b", r"\bpropagande\b"
    ],
    "absolutisme": [
        r"\btoujours\b", r"\bjamais\b", r"\btout le monde\b", r"\bpersonne\b", r"\b100%\b"
    ],
    "insultes": [
        r"\bidio(t|ts)\b", r"\bimb[eé]cile(s)?\b", r"\bcr[eé]tin(s)?\b", r"\bmerde\b"
    ],
}

def _count_matches(text: str, patterns) -> int:
    return sum(1 for p in patterns if re.search(p, text, flags=re.IGNORECASE))

def analyze_text(text: str) -> dict:
    t = (text or "").strip()
    if not t:
        return {"score": 0, "reasons": [], "signals": {}}

    signals = {}
    for k, pats in LEX.items():
        signals[k] = _count_matches(t, pats)

    score = 0
    score += 18 * min(signals["urgence"], 2)
    score += 16 * min(signals["peur"], 2)
    score += 14 * min(signals["autorite"], 2)
    score += 12 * min(signals["polarisation"], 2)
    score += 10 * min(signals["absolutisme"], 2)
    score += 8  * min(signals["insultes"], 2)

    if t.count("!") >= 2:
        score += 8
    if sum(1 for c in t if c.isupper()) >= max(10, int(0.2 * len(t))):
        score += 6

    score = max(0, min(100, score))

    reasons = [k for k, v in signals.items() if v > 0]
    if t.count("!") >= 2:
        reasons.append("ponctuation_excessive")
    if sum(1 for c in t if c.isupper()) >= max(10, int(0.2 * len(t))):
        reasons.append("majuscules")

    return {"score": score, "reasons": reasons, "signals": signals}
