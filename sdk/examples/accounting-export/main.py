"""Export comptable CSV : une ligne par impression terminée ou échouée.

Le fichier est écrit dans le dossier de données du plugin (variable STELLIO_PLUGIN_DATA, seul endroit où un plugin peut écrire).
Configuration (Plugins › Export comptable CSV › Configuration, JSON) :
    {"separator": ";", "hourly_rate": 1.5, "currency": "EUR"}
"""
import csv, json, os, sys
from datetime import datetime

payload = json.loads(sys.stdin.read() or "{}")
event, data = payload.get("event", ""), payload.get("data", {}) or {}
config = json.loads(os.environ.get("STELLIO_PLUGIN_CONFIG") or "{}")

sep = str(config.get("separator") or ";")[:1]
rate = float(config.get("hourly_rate") or 0)          # coût machine par heure (0 = non calculé)
currency = str(config.get("currency") or "EUR")[:3]

printer = data.get("printer") or {}
printer_name = printer.get("name") if isinstance(printer, dict) else str(printer)
duration_min = round(int(data.get("duration_s") or 0) / 60, 1)
cost = round(duration_min / 60 * rate, 2) if rate else ""

folder = os.environ.get("STELLIO_PLUGIN_DATA") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(folder, exist_ok=True)
path = os.path.join(folder, "prints.csv")
new = not os.path.exists(path)
with open(path, "a", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=sep)
    if new:
        w.writerow(["date", "evenement", "imprimante", "fichier", "duree_min", "cout_machine", "devise"])
    w.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "reussie" if event == "print.finished" else "ratee",
                printer_name or "", data.get("file") or "", duration_min, cost, currency])
print(f"accounting-export: {event} -> {path}")
