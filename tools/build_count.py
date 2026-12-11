# Erzeugt listen/anzahl.txt mit der Anzahl bekannter Fake-Shop-Domains (dedupliziert ueber beide Listen).
# Laeuft taeglich im Bot-Workflow; die Webseite zeigt die Zahl per fetch() an.
import pathlib

listen = pathlib.Path(__file__).resolve().parent.parent / "listen"
domains = set()
for name in ("vz_fakeshops.txt", "hagezi_fake.txt"):
    for line in (listen / name).read_text(encoding="utf-8").splitlines():
        line = line.strip().lstrip("*.").lower()
        if line and not line.startswith("#"):
            domains.add(line)
(listen / "anzahl.txt").write_text(f"{len(domains)}\n", encoding="utf-8")
print(f"listen/anzahl.txt: {len(domains)}")