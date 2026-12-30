# Applied Script – AS20 2026

Här samlar jag mina tre övningar i Applied Script. Jag har använt Bash, Python och PowerShell för att undersöka en Linuxmiljö, studera lösenordssäkerhet och följa upp ett antivirustest i Windows.

## Övningar

| Övning | Testmiljö | Vad jag undersökte |
| --- | --- | --- |
| [1. Systemöversikt](1-mini-linux/README.md) | Kali Linux · Bash | Hur jag kan läsa av bland annat minnesanvändning, ledigt diskutrymme och drifttid utan att ändra systemet. |
| [2. Lösenordssäkerhet och hashning](2-mini-hash/README.md) | Kali Linux · Python och Bash | Hur lösenordspolicy och lagringsmetod påverkar säkerheten och varför MD5 är olämpligt för lösenord. |
| [3. Antivirustest](3-mini-edr/README.md) | Windows · Python och PowerShell | Hur Pythons kontroll av en EICAR-testfil förhåller sig till tidpunkterna då Microsoft Defender registrerade upptäckt och karantän. |

## Skärmbilder från mina körningar

- [Systemöversikt i Kali Linux](1-mini-linux/dump.png)
- [Resultat från den individuella lösenordslabben](2-mini-hash/pwned.png)
- [Antivirustest och logghändelser i Microsoft Defender](3-mini-edr/dump.png)
