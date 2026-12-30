"""Övning 3. Testa antivirusskydd i en godkänd Windows-labbmiljö."""

import hashlib
import platform
import tempfile
import time
from pathlib import Path


# Standardiserad EICAR-teststräng, 68 byte utan radbrytning.
EICAR = rb"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"


def testa_fil(fil):
    print(f"Testfil: {fil.name}")
    try:
        # xb skapar en ny fil i binärt läge och skriver aldrig över en fil.
        with fil.open("xb") as utfil:
            utfil.write(EICAR)
    except OSError as fel:
        print(f"Filen kunde inte skrivas: {fel}")
        return 1

    print("Väntar 30 sekunder innan filen kontrolleras...")
    time.sleep(30)
    try:
        innehall = fil.read_bytes()
    except FileNotFoundError:
        print("Filen finns inte kvar. Kontrollera åtgärden i loggen.")
    except OSError as fel:
        print(f"Filen kunde inte läsas: {fel}")
        return 1
    else:
        if innehall == EICAR:
            print("Filen gick fortfarande att läsa och innehållet var oförändrat.")
        else:
            print("Filen fanns kvar men innehållet hade ändrats.")
    return 0


def main():
    system = platform.system()
    if system != "Windows":
        namn = {"Darwin": "macOS", "Linux": "Linux"}.get(system, system or "Okänt system")
        print(f"{namn} upptäckt. Testet kräver Windows. Ingen testfil skapades.")
        return 2

    print("Windows upptäckt. Lokalt EICAR-test", time.strftime("%Y-%m-%d %H:%M:%S"))
    sha256 = hashlib.sha256(EICAR).hexdigest()
    print(f"SHA-256: {sha256}")
    print(f"VirusTotal: https://www.virustotal.com/gui/file/{sha256}")

    # Testet körs utanför Git-repot. Kvarvarande testfil städas bort.
    try:
        with tempfile.TemporaryDirectory(prefix="as20-") as mapp:
            resultat = testa_fil(Path(mapp) / "AS20-EICAR-test.txt")
    except OSError as fel:
        print(f"Problem med den tillfälliga mappen: {fel}")
        resultat = 1

    print("Kontrollera tid, filnamn och åtgärd i Defender med .\\get-telemetry.ps1")
    return resultat


if __name__ == "__main__":
    raise SystemExit(main())
