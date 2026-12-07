# ScamLight – Schutz vor Fake-Shops auf Android

🇬🇧 [English version](README.en.md)

## 🎬 Demo-Video

[![ScamLight in Aktion – Video ansehen](https://img.youtube.com/vi/gFjKjQpw49U/hqdefault.jpg)](https://youtu.be/gFjKjQpw49U)

**ScamLight in Aktion (1:53):** 5 Prüfungen, Rot oder Grün – Live-Schutz im Browser und Prüfung per Bildschirmfoto mit quer gehaltenem Handy: https://youtu.be/gFjKjQpw49U

## 📲 Download

**[⬇ ScamLight 0.1.1 herunterladen (APK, 46 MB)](https://github.com/RubynVedder/scamlight-web/releases/download/v0.1.1/ScamLight-0.1.1.apk)** · [Alle Versionen](https://github.com/RubynVedder/scamlight-web/releases)

Testversion für Android 8 oder neuer, zum direkten Installieren: Datei auf dem Handy öffnen → „Installation aus
dieser Quelle erlauben“ → Installieren. Im Google Play Store ist ScamLight noch nicht erhältlich.
Signatur (SHA-256): `53f7f8e0cc68cb225bb9a4f2f777ec2f6cfaa7efe15fbda1497afb5f449ad835`

ScamLight zeigt beim Surfen eine einfache Ampel und warnt vor Fake-Shops und Betrugsseiten – ohne Werbung, ohne
Tracking, ohne Konto. Mehr unter **https://scamlight.de**.

## 📷 Shop per Bildschirmfoto prüfen – Handy quer halten!
Hochkant zeigt der Browser auf dem Handy oft nur das **Ende** der Adresse (aus `royalqueenseeds.de` wird
`queenseeds.de`). ScamLight prüft dann die falsche Seite. Deshalb:

- **Handy quer (waagerecht) drehen**, dann das Bildschirmfoto machen – quer ist die ganze Adresse zu sehen.
- Noch einfacher: im Browser auf **„Teilen“** tippen und **ScamLight** wählen – dann kommt die vollständige Adresse an.

---

## Über dieses Repo
Webseite der Android-App ScamLight (Impressum, Datenschutz) und die täglich aktualisierten Listen
`listen/vz_fakeshops.txt` (Fake-Shop-Warnungen der Verbraucherzentralen, Quelle: warnung.fakeshop-finder.de) und
`listen/hagezi_fake.txt` (Spiegel der HaGeZi-Liste „Fake“).

Die Seiten werden im App-Projekt mit `python3 scripts/build_site.py ~/scamlight-web` erzeugt – hier nicht von
Hand bearbeiten. Die Liste aktualisiert `.github/workflows/listen-aktualisieren.yml` jeden Tag automatisch.

## Quellen und Lizenzen
- Fake-Shop-Warnungen: Verbraucherzentralen, https://warnung.fakeshop-finder.de/
- `listen/hagezi_fake.txt`: Includes data from HaGeZi DNS Blocklists (https://github.com/hagezi/dns-blocklists), licensed under GPL-3.0 (Lizenztext: `listen/HAGEZI_LICENSE_GPL-3.0.txt`)
- `tools/known_domains.bin`: Hash-Werte aus der Majestic Million (CC BY 3.0, https://majestic.com)
- Kontakt: kontakt@scamlight.de · Impressum: https://scamlight.de/impressum/

---

Ideen, Konzeptionen und Umsetzungen in Zusammenarbeit mit Richel Vedder.
