# ScamLight – Fake-shop protection for Android

🇩🇪 [Deutsche Fassung](README.md)

## 🎬 Demo video

[![ScamLight in action – watch the video](https://img.youtube.com/vi/gFjKjQpw49U/hqdefault.jpg)](https://youtu.be/gFjKjQpw49U)

**ScamLight in action (1:53):** 5 checks, red or green – live protection in the browser and checking by screenshot with the phone held sideways: https://youtu.be/gFjKjQpw49U

## 📲 Download

**[⬇ Download ScamLight 0.1.1 (APK, 46 MB)](https://github.com/RubynVedder/scamlight-web/releases/download/v0.1.1/ScamLight-0.1.1.apk)** · [All releases](https://github.com/RubynVedder/scamlight-web/releases)

Test version for Android 8 or newer, for direct installation: open the file on your phone → “allow installs
from this source” → Install. ScamLight is not yet available on Google Play.
Signing certificate (SHA-256): `53f7f8e0cc68cb225bb9a4f2f777ec2f6cfaa7efe15fbda1497afb5f449ad835`

ScamLight shows a simple traffic light while you browse and warns about fake shops and scam sites – no ads,
no tracking, no account. All checks run on the phone. The app is in German and focused on the German market.
More at **https://scamlight.de**.

## 📷 Checking a shop by screenshot – hold the phone sideways!
In portrait mode, mobile browsers often show only the **end** of the address (`royalqueenseeds.de` becomes
`queenseeds.de`). ScamLight would then check the wrong site. So:

- **Turn the phone sideways (landscape)** before taking the screenshot – in landscape the full address is visible.
- Even easier: tap **"Share"** in the browser and pick **ScamLight** – it then receives the complete address.

## How it decides

- **Known lists:** the fake-shop warning list of the German consumer advice centres (Verbraucherzentralen)
  and the open HaGeZi “Fake” list, matched on the device.
- **Heuristics for unknown shops:** rarely seen sites with typical fake-shop endings (.shop, .store …),
  imitated brand names, look-alike characters, very young domains.
- **Careful wording:** red means “on a known fake-shop list” or “strong signs of fraud”, never a legal verdict.
  False alarms can be reported from the app with one tap.

---

## About this repository
Website of the ScamLight Android app (legal notice, privacy policy) and the daily updated lists
`listen/vz_fakeshops.txt` (fake-shop warnings of the German consumer advice centres, source:
warnung.fakeshop-finder.de) and `listen/hagezi_fake.txt` (mirror of the HaGeZi “Fake” list).

The pages are generated in the app project with `python3 scripts/build_site.py ~/scamlight-web` – do not edit
them by hand here. `.github/workflows/listen-aktualisieren.yml` updates the lists automatically every day.

## Sources and licenses
- Fake-shop warnings: Verbraucherzentralen, https://warnung.fakeshop-finder.de/
- `listen/hagezi_fake.txt`: Includes data from HaGeZi DNS Blocklists (https://github.com/hagezi/dns-blocklists), licensed under GPL-3.0 (license text: `listen/HAGEZI_LICENSE_GPL-3.0.txt`)
- `tools/known_domains.bin`: hash values from the Majestic Million (CC BY 3.0, https://majestic.com)
- Contact: kontakt@scamlight.de · Legal notice: https://scamlight.de/impressum/

---

Ideas, concepts and implementations in collaboration with Richel Vedder.
