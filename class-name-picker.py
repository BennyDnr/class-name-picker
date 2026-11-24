import hashlib
import hmac
import json
import os
import random
import shutil
import tempfile
import pandas as pd
import streamlit as st

APP_DIR = os.path.dirname(os.path.abspath(__file__))


def ermittle_datenordner() -> str:
  datenordner = os.environ.get("DATA_DIR", "")
  if not datenordner:
    try:
      datenordner = str(st.secrets["data_dir"]).strip()
    except Exception:
      datenordner = ""
  if not datenordner:
    datenordner = APP_DIR
  datenordner = os.path.abspath(os.path.expanduser(datenordner))
  os.makedirs(datenordner, exist_ok=True)
  return datenordner


DATA_DIR = ermittle_datenordner()
DATA_FILE = os.path.join(DATA_DIR, "schueler_daten_v3.json")
USERS_FILE = os.path.join(DATA_DIR, "benutzer_daten.json")

for quell_dateiname, ziel_dateipfad in (
    ("schueler_daten_v3.json", DATA_FILE),
    ("benutzer_daten.json", USERS_FILE),
):
  quell_dateipfad = os.path.join(APP_DIR, quell_dateiname)
  if not os.path.exists(ziel_dateipfad) and os.path.isfile(quell_dateipfad):
    shutil.copy2(quell_dateipfad, ziel_dateipfad)


def atomar_json_schreiben(dateipfad: str, daten: object) -> None:
  dateiverzeichnis = os.path.dirname(dateipfad)
  os.makedirs(dateiverzeichnis, exist_ok=True)
  with tempfile.NamedTemporaryFile(
      "w",
      encoding="utf-8",
      dir=dateiverzeichnis,
      prefix=".daten_",
      suffix=".tmp",
      delete=False,
  ) as temp_datei:
    json.dump(daten, temp_datei, ensure_ascii=False, indent=4)
    temp_datei.flush()
    os.fsync(temp_datei.fileno())
    temp_dateipfad = temp_datei.name
  os.replace(temp_dateipfad, dateipfad)


def hash_passwort(passwort: str, salt: str | None = None) -> str:
  if salt is None:
    salt = os.urandom(16).hex()
  digest = hashlib.pbkdf2_hmac(
      "sha256", passwort.encode("utf-8"), salt.encode("utf-8"), 100_000
  ).hex()
  return f"{salt}${digest}"


def pruefe_passwort(passwort: str, gespeichert: str) -> bool:
  try:
    salt, digest = gespeichert.split("$", 1)
    vergleich = hashlib.pbkdf2_hmac(
        "sha256", passwort.encode("utf-8"), salt.encode("utf-8"), 100_000
    ).hex()
    return hmac.compare_digest(digest, vergleich)
  except ValueError:
    return False


INITIAL_USERS = {"depnerbe": hash_passwort("minigames")}

INITIAL_DATA = [
    # The Russians
    {
        "Nutzer": "depnerbe",
        "Name": "Alina",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Rafi",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Flora",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Erik",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Ilia",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Jonah",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Nico",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Mia",
        "Klasse": "8c",
        "Gruppe": "The Russians",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    # Champions
    {
        "Nutzer": "depnerbe",
        "Name": "Lukas",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Levin",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Joni",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Noemi",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Merle",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Timo",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Darren",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Kilian",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Marie",
        "Klasse": "8c",
        "Gruppe": "Champions",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    # Forklift
    {
        "Nutzer": "depnerbe",
        "Name": "Maxi",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Sofia",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Noah",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Estelle",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Alicia",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Marlon",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Selina",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "w",
        "Anzahl dran": 0,
    },
    {
        "Nutzer": "depnerbe",
        "Name": "Cem",
        "Klasse": "8c",
        "Gruppe": "Forklift",
        "Geschlecht": "m",
        "Anzahl dran": 0,
    },
]

COLUMNS = ["Nutzer", "Name", "Klasse", "Gruppe", "Geschlecht", "Anzahl dran"]


def lade_nutzer() -> dict[str, str]:
  if os.path.exists(USERS_FILE):
    try:
      with open(USERS_FILE, "r", encoding="utf-8") as f:
        daten = json.load(f)
      if isinstance(daten, dict) and daten:
        return daten
    except (json.JSONDecodeError, OSError):
      pass
  atomar_json_schreiben(USERS_FILE, INITIAL_USERS)
  return INITIAL_USERS.copy()


def speichere_nutzer(nutzer_dict: dict[str, str]) -> None:
  atomar_json_schreiben(USERS_FILE, nutzer_dict)


def lade_daten() -> pd.DataFrame:
  if os.path.exists(DATA_FILE):
    try:
      with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw = json.load(f)
      df = pd.DataFrame(raw)
    except (json.JSONDecodeError, OSError, TypeError):
      df = pd.DataFrame(INITIAL_DATA)
  else:
    df = pd.DataFrame(INITIAL_DATA)
    atomar_json_schreiben(DATA_FILE, df[COLUMNS].to_dict(orient="records"))

  if df.empty:
    return pd.DataFrame(columns=COLUMNS)

  if "Nutzer" not in df.columns:
    df["Nutzer"] = "depnerbe"
  else:
    df["Nutzer"] = df["Nutzer"].fillna("depnerbe").astype(str)

  if "Anzahl dran" not in df.columns:
    if "Dran gewesen" in df.columns:
      wahre_werte = {"true", "1", "ja", "yes", "wahr"}
      df["Anzahl dran"] = df["Dran gewesen"].map(
          lambda wert: 1 if str(wert).strip().lower() in wahre_werte else 0
      )
    else:
      df["Anzahl dran"] = 0
  df["Anzahl dran"] = (
      pd.to_numeric(df["Anzahl dran"], errors="coerce")
      .fillna(0)
      .astype(int)
      .clip(lower=0)
  )

  if "Dran gewesen" in df.columns:
    df = df.drop(columns=["Dran gewesen"])

  for col in ["Name", "Klasse", "Gruppe", "Geschlecht"]:
    if col not in df.columns:
      df[col] = ""
    df[col] = df[col].fillna("").astype(str).str.strip()

  return df[COLUMNS]


def speichere_daten(df: pd.DataFrame) -> None:
  df_clean = df.copy()
  df_clean["Anzahl dran"] = (
      pd.to_numeric(df_clean["Anzahl dran"], errors="coerce")
      .fillna(0)
      .astype(int)
      .clip(lower=0)
  )
  atomar_json_schreiben(DATA_FILE, df_clean[COLUMNS].to_dict(orient="records"))


def ziehe_fair_aus_gruppe(df_all: pd.DataFrame, group_indices: list, count: int) -> list:
  """Wählt `count` Einträge bevorzugt mit dem niedrigsten `Anzahl dran`-Wert (bei Gleichstand zufällig)."""
  if not group_indices or count <= 0:
    return []
  gewaehlt = []
  verfuegbar = list(group_indices)
  for _ in range(min(count, len(verfuegbar))):
    counts = df_all.loc[verfuegbar, "Anzahl dran"]
    min_val = counts.min()
    kandidaten = [idx for idx in verfuegbar if df_all.loc[idx, "Anzahl dran"] == min_val]
    treffer = random.choice(kandidaten)
    gewaehlt.append(treffer)
    verfuegbar.remove(treffer)
  return gewaehlt


def erstelle_reihenfolge(df_pool: pd.DataFrame, abwechselnd_mw: bool) -> list[tuple[str, str]]:
  """Gibt Liste von (Name, Geschlecht) zurück. Bei `abwechselnd_mw` werden m und w abgewechselt, Reste hinten angehängt."""
  eintraege = [
      (str(row["Name"]), str(row["Geschlecht"]).strip().lower())
      for _, row in df_pool.iterrows()
      if str(row["Name"]).strip()
  ]
  if not abwechselnd_mw:
    random.shuffle(eintraege)
    return eintraege

  maedchen = [x for x in eintraege if x[1] == "w"]
  jungs = [x for x in eintraege if x[1] == "m"]
  rest_ohne_g = [x for x in eintraege if x[1] not in ("m", "w")]

  random.shuffle(maedchen)
  random.shuffle(jungs)
  random.shuffle(rest_ohne_g)

  ergebnis: list[tuple[str, str]] = []
  start_mit_w = random.choice([True, False]) if (maedchen and jungs) else bool(maedchen)
  naechste_w = start_mit_w

  while maedchen or jungs:
    if naechste_w:
      if maedchen:
        ergebnis.append(maedchen.pop(0))
      elif jungs:
        ergebnis.append(jungs.pop(0))
    else:
      if jungs:
        ergebnis.append(jungs.pop(0))
      elif maedchen:
        ergebnis.append(maedchen.pop(0))
    naechste_w = not naechste_w

  ergebnis.extend(rest_ohne_g)
  return ergebnis


def bilde_paare(df_pool: pd.DataFrame, modus: str) -> tuple[list[tuple[str, str]], list[str]]:
  """Bildet Paare nach Modus ('Junge mit Mädchen', 'Gleiches Geschlecht', 'Zufällig') und hängt Überzähliges an."""
  personen = [
      (str(row["Name"]), str(row["Geschlecht"]).strip().lower())
      for _, row in df_pool.iterrows()
      if str(row["Name"]).strip()
  ]
  random.shuffle(personen)

  paare: list[tuple[str, str]] = []
  uebrig: list[str] = []

  if modus == "Junge mit Mädchen":
    jungs = [n for n, g in personen if g == "m"]
    maedchen = [n for n, g in personen if g == "w"]
    sonstige = [n for n, g in personen if g not in ("m", "w")]

    while jungs and maedchen:
      paare.append((jungs.pop(0), maedchen.pop(0)))

    reste = jungs + maedchen + sonstige
    while len(reste) >= 2:
      paare.append((reste.pop(0), reste.pop(0)))
    uebrig = reste

  elif modus == "Gleiches Geschlecht":
    jungs = [n for n, g in personen if g == "m"]
    maedchen = [n for n, g in personen if g == "w"]
    sonstige = [n for n, g in personen if g not in ("m", "w")]

    reste: list[str] = []
    for gruppe in (jungs, maedchen):
      while len(gruppe) >= 2:
        paare.append((gruppe.pop(0), gruppe.pop(0)))
      reste.extend(gruppe)
    reste.extend(sonstige)

    while len(reste) >= 2:
      paare.append((reste.pop(0), reste.pop(0)))
    uebrig = reste

  else:  # "Zufällig"
    namen = [n for n, _ in personen]
    while len(namen) >= 2:
      paare.append((namen.pop(0), namen.pop(0)))
    uebrig = namen

  return paare, uebrig


st.set_page_config(page_title="Mini Games & Paare", page_icon="🎮", layout="centered")

if "nutzer" not in st.session_state:
  st.session_state.nutzer = None

nutzer_db = lade_nutzer()

if not st.session_state.nutzer:
  st.title("🔐 Login – Mini Games & Paare")
  tab_login, tab_reg = st.tabs(["Anmelden", "Neues Konto anlegen"])

  with tab_login:
    with st.form("login_form"):
      u_name = st.text_input("Benutzername").strip()
      u_pw = st.text_input("Passwort", type="password")
      submitted = st.form_submit_button("Einloggen", type="primary")
      if submitted:
        if u_name in nutzer_db and pruefe_passwort(u_pw, nutzer_db[u_name]):
          st.session_state.nutzer = u_name
          st.rerun()
        else:
          st.error("Benutzername oder Passwort falsch.")

  with tab_reg:
    with st.form("register_form"):
      neu_user = st.text_input("Neuer Benutzername").strip()
      neu_pw1 = st.text_input("Passwort", type="password")
      neu_pw2 = st.text_input("Passwort wiederholen", type="password")
      reg_sub = st.form_submit_button("Konto erstellen")
      if reg_sub:
        if not neu_user or not neu_pw1:
          st.error("Bitte Benutzername und Passwort angeben.")
        elif neu_user in nutzer_db:
          st.error("Dieser Benutzername ist bereits vergeben.")
        elif neu_pw1 != neu_pw2:
          st.error("Die Passwörter stimmen nicht überein.")
        else:
          nutzer_db[neu_user] = hash_passwort(neu_pw1)
          speichere_nutzer(nutzer_db)
          st.session_state.nutzer = neu_user
          st.success("Konto erstellt – du bist jetzt eingeloggt.")
          st.rerun()
  st.stop()

aktueller_nutzer = st.session_state.nutzer
df_alle = lade_daten()
df_nutzer = df_alle[df_alle["Nutzer"] == aktueller_nutzer].copy()

top_col1, top_col2 = st.columns([4, 1])
with top_col1:
  st.title("🎮 Schul-Tool: Mini Games & Paare")
  st.caption(f"Angemeldet als: **{aktueller_nutzer}**")
with top_col2:
  st.write("")
  if st.button("Logout"):
    st.session_state.nutzer = None
    st.rerun()

tab_minigames, tab_reihenfolge, tab_paare, tab_verwaltung = st.tabs([
    "🎯 Mini Games",
    "📋 Reihenfolge",
    "👥 Paare",
    "⚙️ Klassen & Schüler",
])

with tab_minigames:
  st.header("Mini Games – Team-Ziehung")

  if df_nutzer.empty:
    st.warning("Keine eigenen Klassen vorhanden. Bitte unter 'Klassen & Schüler' anlegen.")
  else:
    klassen = sorted(df_nutzer["Klasse"].unique().tolist())
    wahl_klasse = st.selectbox("Klasse für Mini Game wählen", klassen, key="mg_klasse")

    df_klasse = df_nutzer[df_nutzer["Klasse"] == wahl_klasse]
    gruppen_in_klasse = sorted(df_klasse["Gruppe"].unique().tolist())

    st.info(f"Gruppen in Klasse **{wahl_klasse}**: {', '.join(gruppen_in_klasse)}")
    anzahl_pro_gruppe = st.number_input(
        "Anzahl Spieler pro Gruppe", min_value=1, max_value=10, value=1, key="mg_anz"
    )

    if st.button("🎯 Spieler für Mini Game ziehen", type="primary"):
      st.subheader("Ausgeloste Spieler:")
      for grp in gruppen_in_klasse:
        grp_indices = df_klasse[df_klasse["Gruppe"] == grp].index.tolist()
        gezogene = ziehe_fair_aus_gruppe(df_alle, grp_indices, int(anzahl_pro_gruppe))
        df_alle.loc[gezogene, "Anzahl dran"] = df_alle.loc[gezogene, "Anzahl dran"] + 1

        st.markdown(f"**Gruppe: {grp}**")
        for idx in gezogene:
          name = df_alle.loc[idx, "Name"]
          anz = int(df_alle.loc[idx, "Anzahl dran"])
          st.success(f"• {name} *(insgesamt {anz}× dran)*")

      speichere_daten(df_alle)

    if st.button("Zähler für diese Klasse auf 0 setzen"):
      df_alle.loc[df_klasse.index, "Anzahl dran"] = 0
      speichere_daten(df_alle)
      st.success("Zähler zurückgesetzt.")
      st.rerun()

    st.subheader("Aktuelle Übersicht (wie oft schon dran)")
    uebersicht = df_klasse[["Name", "Gruppe", "Geschlecht", "Anzahl dran"]].sort_values(
        by=["Gruppe", "Anzahl dran", "Name"]
    )
    bearbeitete_uebersicht = st.data_editor(
        uebersicht,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Name": st.column_config.TextColumn("Name", disabled=True),
            "Gruppe": st.column_config.TextColumn("Gruppe", disabled=True),
            "Geschlecht": st.column_config.TextColumn("Geschlecht", disabled=True),
            "Anzahl dran": st.column_config.NumberColumn(
                "Anzahl dran", min_value=0, step=1, format="%d"
            ),
        },
        key=f"counter_editor_{wahl_klasse}",
    )
    if st.button("Zähler bearbeiten speichern", key=f"save_counters_{wahl_klasse}"):
      neue_counts = (
          pd.to_numeric(bearbeitete_uebersicht["Anzahl dran"], errors="coerce")
          .fillna(0)
          .astype(int)
          .clip(lower=0)
      )
      df_alle.loc[bearbeitete_uebersicht.index, "Anzahl dran"] = neue_counts
      speichere_daten(df_alle)
      st.success("Zähler aktualisiert.")
      st.rerun()

with tab_reihenfolge:
  st.header("Reihenfolge auslosen")
  st.caption("Ideal für Kreistanz, Präsentationen oder Vorträge.")

  if df_nutzer.empty:
    st.warning("Keine eigenen Klassen vorhanden.")
  else:
    klassen_rf = sorted(df_nutzer["Klasse"].unique().tolist())
    wahl_klasse_rf = st.selectbox("Klasse wählen", ["Alle eigenen Klassen"] + klassen_rf, key="rf_klasse")

    df_rf = (
        df_nutzer
        if wahl_klasse_rf == "Alle eigenen Klassen"
        else df_nutzer[df_nutzer["Klasse"] == wahl_klasse_rf]
    )

    gruppen_rf = ["Alle Gruppen"] + sorted(df_rf["Gruppe"].unique().tolist())
    wahl_gruppe_rf = st.selectbox("Gruppe einschränken (optional)", gruppen_rf, key="rf_gruppe")
    if wahl_gruppe_rf != "Alle Gruppen":
      df_rf = df_rf[df_rf["Gruppe"] == wahl_gruppe_rf]

    abwechselnd = st.checkbox("Mädchen und Jungs abwechselnd auswählen", value=False, key="rf_mw")

    if st.button("📋 Reihenfolge erstellen", type="primary"):
      reihenfolge = erstelle_reihenfolge(df_rf, abwechselnd_mw=abwechselnd)
      if not reihenfolge:
        st.warning("Keine Personen in der Auswahl.")
      else:
        for pos, (name, g) in enumerate(reihenfolge, start=1):
          label_g = f" ({g})" if g in ("m", "w") else ""
          st.markdown(f"**{pos}.** {name}{label_g}")

with tab_paare:
  st.header("Paare bilden")

  if df_nutzer.empty:
    st.warning("Keine eigenen Klassen vorhanden.")
  else:
    klassen_p = sorted(df_nutzer["Klasse"].unique().tolist())
    wahl_klasse_p = st.selectbox(
        "Klasse für Paare wählen", ["Alle eigenen Klassen"] + klassen_p, key="p_klasse"
    )
    paar_modus = st.selectbox(
        "Paarungs-Modus",
        ["Junge mit Mädchen", "Gleiches Geschlecht", "Zufällig"],
        key="p_modus",
    )

    df_p = (
        df_nutzer
        if wahl_klasse_p == "Alle eigenen Klassen"
        else df_nutzer[df_nutzer["Klasse"] == wahl_klasse_p]
    )

    if st.button("Paare generieren", type="primary"):
      paare, uebrig = bilde_paare(df_p, paar_modus)
      st.subheader("Paare:")
      for p1, p2 in paare:
        st.markdown(f"* **{p1}** & **{p2}**")
      for rest_name in uebrig:
        st.markdown(f"* **{rest_name}** *(übrig / angehängt)*")

with tab_verwaltung:
  st.header("Klassen & Schüler verwalten")

  col_exp, col_imp = st.columns(2)
  with col_exp:
    export_cols = ["Name", "Klasse", "Gruppe", "Geschlecht", "Anzahl dran"]
    csv_bytes = df_nutzer[export_cols].to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Eigene Daten als CSV exportieren",
        data=csv_bytes,
        file_name=f"schueler_{aktueller_nutzer}.csv",
        mime="text/csv",
    )

  with col_imp:
    with st.popover("📁 Daten per CSV importieren"):
      st.markdown("""
          **Struktur der CSV-Datei:**
          Mit oder ohne Kopfzeile, getrennt durch Komma oder Semikolon (`;`).
          Ohne Kopfzeile wird die Reihenfolge `Name;Klasse;Gruppe;Geschlecht;Anzahl dran (optional)` erwartet.
          """)
      uploaded_csv = st.file_uploader("CSV-Datei auswählen", type=["csv"], key="csv_up")
      if uploaded_csv is not None:
        try:
          first_line = uploaded_csv.readline().decode("utf-8", errors="replace")
          uploaded_csv.seek(0)
          has_header = any(
              k in first_line.lower() for k in ["name", "klasse", "geschlecht"]
          )
          if has_header:
            df_imp = pd.read_csv(uploaded_csv, sep=None, engine="python")
          else:
            df_imp = pd.read_csv(uploaded_csv, sep=None, engine="python", header=None)
            if len(df_imp.columns) >= 4:
              rename_map = {
                  0: "Name",
                  1: "Klasse",
                  2: "Gruppe",
                  3: "Geschlecht",
              }
              if len(df_imp.columns) >= 5:
                rename_map[4] = "Anzahl dran"
              df_imp = df_imp.rename(columns=rename_map)
            else:
              st.error("Zu wenige Spalten in der CSV-Datei.")
              st.stop()

          if all(c in df_imp.columns for c in ["Name", "Klasse", "Geschlecht"]):
            if "Gruppe" not in df_imp.columns:
              df_imp["Gruppe"] = "Gruppe 1"
            if "Anzahl dran" not in df_imp.columns and "Dran gewesen" in df_imp.columns:
              wahre_werte = {"true", "1", "ja", "yes", "wahr"}
              df_imp["Anzahl dran"] = df_imp["Dran gewesen"].map(
                  lambda wert: 1 if str(wert).strip().lower() in wahre_werte else 0
              )
            if "Anzahl dran" not in df_imp.columns:
              df_imp["Anzahl dran"] = 0
            df_imp = df_imp.drop(columns=["Dran gewesen"], errors="ignore")
            df_imp["Nutzer"] = aktueller_nutzer
            df_imp = df_imp[COLUMNS]

            if st.button("Importierte Daten in meine Klassen übernehmen"):
              df_andere = df_alle[df_alle["Nutzer"] != aktueller_nutzer]
              df_neu_nutzer = pd.concat([df_nutzer, df_imp], ignore_index=True)
              df_neu_nutzer = df_neu_nutzer.drop_duplicates(
                  subset=["Name", "Klasse"], keep="last"
              )
              df_alle = pd.concat([df_andere, df_neu_nutzer], ignore_index=True)
              speichere_daten(df_alle)
              st.success("CSV importiert!")
              st.rerun()
          else:
            st.error("Spalten `Name`, `Klasse` und `Geschlecht` werden benötigt.")
        except Exception as e:
          st.error(f"Fehler beim Lesen der CSV-Datei: {e}")

  st.divider()

  with st.expander("➕ Neue Klasse per Textfeld anlegen & aufteilen"):
    st.markdown("""
        Pro Zeile ein Name, optional mit Komma und **m** oder **w**:
        ```text
        Flora, w
        Rafi, m
        Lukas
        ```
        """)
    neue_klasse_name = st.text_input("Name der neuen Klasse (z.B. 7b)").strip()
    anzahl_gruppen = st.number_input("Anzahl der Gruppen", min_value=1, max_value=10, value=3)
    rohtext = st.text_area(
        "Schülerliste einfügen",
        height=220,
        placeholder="Flora, w\nRafi, m\nLukas, m",
        help="Für jeden Schüler eine neue Zeile verwenden.",
        key="neue_schuelerliste",
    )

    if st.button("Klasse erstellen & Schüler aufteilen"):
      if not neue_klasse_name or not rohtext.strip():
        st.error("Bitte Klassenname und Schülerliste angeben.")
      else:
        parsed = []
        for zeile in rohtext.strip().splitlines():
          parts = [p.strip() for p in zeile.split(",")]
          name = parts[0] if parts else ""
          geschlecht = ""
          if len(parts) > 1 and parts[1].lower() in ("m", "w"):
            geschlecht = parts[1].lower()
          if name:
            parsed.append({"Name": name, "Geschlecht": geschlecht})

        random.shuffle(parsed)
        gruppen_namen = [f"Gruppe {i + 1}" for i in range(int(anzahl_gruppen))]
        neue_zeilen = [
            {
                "Nutzer": aktueller_nutzer,
                "Name": s["Name"],
                "Klasse": neue_klasse_name,
                "Gruppe": gruppen_namen[idx % len(gruppen_namen)],
                "Geschlecht": s["Geschlecht"],
                "Anzahl dran": 0,
            }
            for idx, s in enumerate(parsed)
        ]

        df_alle = pd.concat([df_alle, pd.DataFrame(neue_zeilen)], ignore_index=True)
        speichere_daten(df_alle)
        st.success(f"Klasse '{neue_klasse_name}' mit {len(neue_zeilen)} Schülern angelegt.")
        st.rerun()

  st.divider()

  if df_nutzer.empty:
    st.info("Noch keine Klassen vorhanden.")
  else:
    klassen_verw = sorted(df_nutzer["Klasse"].unique().tolist())
    klassen_tabs = st.tabs([f"Klasse: {k}" for k in klassen_verw])

    for i, kl in enumerate(klassen_verw):
      with klassen_tabs[i]:
        st.subheader(f"Verwaltung für Klasse: {kl}")
        df_kl = df_nutzer[df_nutzer["Klasse"] == kl].copy()
        vorhandene_gruppen = sorted(df_kl["Gruppe"].unique().tolist())

        col_g1, col_g2 = st.columns(2)

        with col_g1:
          with st.expander("✏️ Gruppennamen bearbeiten"):
            altes_g = st.selectbox("Gruppe wählen", vorhandene_gruppen, key=f"sel_g_{kl}")
            neues_g = st.text_input("Neuer Gruppenname", value=altes_g, key=f"txt_g_{kl}").strip()
            if st.button("Gruppe umbenennen", key=f"btn_g_{kl}"):
              if neues_g:
                maske = (
                    (df_alle["Nutzer"] == aktueller_nutzer)
                    & (df_alle["Klasse"] == kl)
                    & (df_alle["Gruppe"] == altes_g)
                )
                df_alle.loc[maske, "Gruppe"] = neues_g
                speichere_daten(df_alle)
                st.success(f"'{altes_g}' → '{neues_g}' aktualisiert.")
                st.rerun()

        with col_g2:
          with st.expander("🔀 Gruppen neu mischen"):
            misch_anzahl = st.number_input(
                "Anzahl Zielgruppen",
                min_value=1,
                max_value=10,
                value=len(vorhandene_gruppen) if vorhandene_gruppen else 3,
                key=f"misch_anz_{kl}",
            )
            if st.button("Alle Schüler neu zuweisen", key=f"btn_misch_{kl}"):
              maske = (df_alle["Nutzer"] == aktueller_nutzer) & (df_alle["Klasse"] == kl)
              indices = df_alle[maske].index.tolist()
              random.shuffle(indices)
              neue_gruppen = [f"Gruppe {x + 1}" for x in range(int(misch_anzahl))]
              for pos, idx in enumerate(indices):
                df_alle.loc[idx, "Gruppe"] = neue_gruppen[pos % len(neue_gruppen)]
              speichere_daten(df_alle)
              st.success("Gruppen neu gemischt.")
              st.rerun()

        st.caption(
            "Zeilen direkt bearbeiten, `Anzahl dran` anpassen oder links Zeilen markieren und unten löschen."
        )

        edit_cols = ["Name", "Gruppe", "Geschlecht", "Anzahl dran"]
        edited_kl = st.data_editor(
            df_kl[edit_cols],
            num_rows="dynamic",
            use_container_width=True,
            column_config={
                "Geschlecht": st.column_config.SelectboxColumn(
                    "Geschlecht", options=["", "m", "w"], required=False
                ),
                "Anzahl dran": st.column_config.NumberColumn(
                    "Anzahl dran", min_value=0, step=1, format="%d"
                ),
            },
            key=f"editor_{kl}",
        )

        col1, col2 = st.columns(2)
        with col1:
          if st.button(f"💾 Änderungen für {kl} speichern", key=f"save_{kl}", type="primary"):
            df_rest = df_alle[
                ~((df_alle["Nutzer"] == aktueller_nutzer) & (df_alle["Klasse"] == kl))
            ]
            edited_voll = edited_kl.copy()
            edited_voll["Nutzer"] = aktueller_nutzer
            edited_voll["Klasse"] = kl
            edited_voll["Name"] = edited_voll["Name"].fillna("").astype(str).str.strip()
            edited_voll = edited_voll[edited_voll["Name"] != ""]
            edited_voll["Gruppe"] = edited_voll["Gruppe"].fillna("Gruppe 1").astype(str).str.strip()
            edited_voll["Geschlecht"] = edited_voll["Geschlecht"].fillna("").astype(str).str.strip()
            edited_voll["Anzahl dran"] = (
                pd.to_numeric(edited_voll["Anzahl dran"], errors="coerce")
                .fillna(0)
                .astype(int)
                .clip(lower=0)
            )
            df_alle = pd.concat([df_rest, edited_voll[COLUMNS]], ignore_index=True)
            speichere_daten(df_alle)
            st.success(f"Klasse {kl} gespeichert.")
            st.rerun()

        with col2:
          if st.button(f"🗑️ Klasse {kl} komplett löschen", key=f"del_{kl}"):
            df_alle = df_alle[
                ~((df_alle["Nutzer"] == aktueller_nutzer) & (df_alle["Klasse"] == kl))
            ]
            speichere_daten(df_alle)
            st.warning(f"Klasse {kl} gelöscht.")
            st.rerun()