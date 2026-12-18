"""Gemeinsame Hilfen: Steuer-Naeherung (deutsches Privatdepot), Spreads und Fremdpositionen."""
import copy
import datetime as dt

RATE = 0.26375  # 25 % Abgeltungsteuer + 5,5 % Soli, ohne Kirchensteuer

# Fremdpositionen: Vorgaben des Nutzers (Depotuebertrag vom 16.12.2026). Sie zaehlen nie in Depotwert, Index,
# Cash-Quote oder Gewichte und werden nur auf Anweisung des Nutzers oder bei Laufzeitende entfernt.
# Anleihen: Wert = Uebertragswert (basis) * aktueller Kurs / Uebertragskurs (bei USD zusaetzlich Dollarkurs-Veraenderung).
FREMD_SEED = [
    {"name": "Bitcoin", "kind": "crypto", "ticker": "BTC-EUR", "td": "BTC/EUR", "ccy": "EUR", "qty": 0.0132,
     "basis": 555.35, "ref_price": 42065.0, "since": "2026-12-16", "note": "Depotuebertrag"},
    {"name": "Ethereum", "kind": "crypto", "ticker": "ETH-EUR", "td": "ETH/EUR", "ccy": "EUR", "qty": 0.533309,
     "basis": 735.0, "ref_price": 1377.0, "since": "2026-12-16", "note": "Depotuebertrag"},
    {"name": "Katjes International 6,75 % 2028", "kind": "bond", "isin": "NO0012888769", "wkn": "A30V78", "ccy": "EUR",
     "qty": 3765.55, "basis": 3918.29, "ref_price": 103.20, "ls": True, "coupon": 6.75, "maturity": "2028-09",
     "since": "2026-12-16", "note": "Depotuebertrag, Nennwert in EUR"},
    {"name": "BMW 4,75 % 2028 (USD)", "kind": "bond", "isin": "USU09513KJ76", "wkn": "A4D8V0", "ccy": "USD",
     "qty": 2304.77, "basis": 2192.36, "ref_price": 99.7, "ls": False, "coupon": 4.75, "maturity": "2028-03",
     "since": "2026-12-16", "note": "Depotuebertrag, Nennwert als EUR-Gegenwert, Kurs manuell, Dollarkurs live"},
]

def fremd_ensure(st):
    """Legt die Fremdpositionen beim ersten Lauf an (Depotuebertrag), danach unveraendert."""
    if "fremd" not in st:
        st["fremd"] = copy.deepcopy(FREMD_SEED)
    st.setdefault("fremd_closed", [])
    return st["fremd"]

def fremd_value(it, price, fx):
    """Wert einer Fremdposition in EUR."""
    if it["kind"] == "crypto":
        return it["qty"] * price
    v = it["basis"] * price / it["ref_price"]
    if it.get("ccy") == "USD":
        v *= (it.get("ref_fx") or fx) / fx
    return v

def fremd_find(st, name):
    """Sucht eine Fremdposition (Gross-/Kleinschreibung egal, auch Teil des Namens). None, wenn nicht eindeutig."""
    n = name.strip().lower()
    hit = [x for x in st.get("fremd", []) if x["name"].lower() == n] or \
          [x for x in st.get("fremd", []) if n in x["name"].lower()]
    return hit[0] if len(hit) == 1 else None

def cls_of(name):
    n = name.lower()
    return "gold" if "gold" in n else "crypto" if "bitcoin" in n else "etf" if n.startswith("ishares") else "stock"

def ensure(st):
    today = dt.date.today()
    st.setdefault("tax", {"year": today.year, "rate": RATE, "allowance": 1000.0, "base": 0.0, "paid": 0.0})
    t = st["tax"]
    if t["year"] != today.year:  # neues Jahr: Freibetrag und Topf zuruecksetzen
        t.update({"year": today.year, "base": 0.0, "paid": 0.0})
    for p in st["positions"]:
        p.setdefault("cls", cls_of(p["name"]))
        if "since" not in p:
            ds = [x["date"] for x in st["trades"] if x["name"] == p["name"] and x["side"] == "Kauf"]
            p["since"] = min(ds) if ds else st["start_date"]

def factor(p, today):
    """Anteil des Ertrags, der steuerpflichtig ist (Teilfreistellung, Haltefrist)."""
    c = p.get("cls", "stock")
    if c == "etf":
        return 0.7  # 30 % Teilfreistellung bei Aktienfonds
    if c in ("gold", "crypto"):
        return 0.0 if (today - dt.date.fromisoformat(p["since"])).days > 365 else 1.0
    return 1.0

def tax_on(st, taxable):
    """Bucht Steuer auf steuerpflichtigen Betrag (Gewinn +, Verlust -). Rueckgabe: gezahlte (+) bzw. erstattete (-) Steuer."""
    t = st["tax"]
    t["base"] = round(t["base"] + taxable, 2)
    due = max(0.0, t["base"] - t["allowance"]) * t["rate"]
    delta = round(due - t["paid"], 2)
    t["paid"] = round(due, 2)
    st["cash"] = round(st["cash"] - delta, 2)
    return delta

def spread(cls):
    return 0.005 if cls == "crypto" else 0.0

def core(st):
    """Kern-Sparplan: Anteil der Wochenrate, Zielgewichte (von Claude festgelegt) und Pause-Schalter."""
    return st.setdefault("core", {"share": 0.5, "paused": False, "targets": {
        "iShares Core MSCI World": 0.6, "iShares Core MSCI EM IMI": 0.2, "iShares Core MSCI Japan IMI": 0.2}})

META = {  # Region, Branche (breite ETFs zaehlen als eigene Gruppe)
    "iShares Core MSCI World": ("Welt", "ETF breit"), "iShares Core MSCI EM IMI": ("Schwellenländer", "ETF breit"),
    "iShares Core MSCI Japan IMI": ("Japan", "ETF breit"), "Xetra-Gold": ("Global", "Gold"), "Bitcoin": ("Global", "Krypto"),
    "ASML": ("Europa", "Technologie"), "TSMC": ("Asien", "Technologie"), "Alphabet (Klasse A)": ("USA", "Technologie"),
    "Eli Lilly": ("USA", "Gesundheit"), "JPMorgan Chase": ("USA", "Finanzen"), "TotalEnergies": ("Europa", "Energie"),
    "Siemens": ("Europa", "Industrie"), "Deutsche Telekom": ("Europa", "Telekommunikation"),
    "Microsoft": ("USA", "Technologie"),
}

def meta(p):
    m = META.get(p["name"], ("Sonstige", "Sonstige"))
    return p.get("region", m[0]), p.get("sector", m[1])

def origin(st, name):
    for t in st["trades"]:
        if t["name"] == name and t["side"] == "Kauf":
            n = t.get("note", "").lower()
            return "durch Nutzerthema angestoßen" if "nutzerthema" in n else "Kern-Sparplan" if "kern-sparplan" in n else "eigene Recherche"
    return "eigene Recherche"
