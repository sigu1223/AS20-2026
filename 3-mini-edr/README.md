# Övning 3 – Antivirustest i Windows

Jag undersöker hur Microsoft Defender reagerar på EICAR, en standardiserad teststräng för antivirus. Jag jämför vad Python kan läsa efter tre sekunder med vad Defender registrerar i sin händelselogg.

## Testmiljö

Windows med Microsoft Defender, Python 3.6 eller senare och Windows PowerShell. Skripten använder inbyggda funktioner och Pythons standardbibliotek.

Kör bara i en godkänd labbmiljö. EICAR kan utlösa riktiga säkerhetslarm. Låt skyddet vara aktiverat och använd inte en produktionsdator eller en centralt övervakad dator.

## Körning

Öppna Windows PowerShell i mappen `3-mini-edr`.

```powershell
python .\av-test.py
```

Skriptet kontrollerar operativsystemet och avbryter utanför Windows. Det beräknar SHA-256 för teststrängen och skriver ut en VirusTotal-länk. Länken går till hashens rapport. Skriptet laddar inte upp någon fil.

Python försöker skriva en testfil i en tillfällig mapp utanför repot. Efter tre sekunder kontrollerar skriptet om filen finns kvar och om den fortfarande har samma innehåll. Skriptet städar sedan bort sin tillfälliga mapp. Ett skrivfel kan också inträffa direkt. Defenders logg visar om antiviruset ingrep.

```powershell
.\get-telemetry.ps1
```

PowerShell visar de fyra senaste händelserna med ID 1116 eller 1117. Läs tidpunkt, händelse-ID och meddelande. Kontrollera att tiden och sökvägen gäller just testet med `AS20-EICAR-test.txt`. Om åtgärden dröjer kan du köra loggskriptet igen.

```powershell
eventvwr.msc
```

Öppnar Loggboken. Följ **Program- och tjänsteloggar → Microsoft → Windows → Windows Defender → Operational** och jämför med PowerShell. Öppna även VirusTotal-länken som Python skrev ut och kontrollera att SHA-256 stämmer.

## Testresultat

| Kontroll | Observation från den egna körningen |
| --- | --- |
| Datum och tid för testet | Ej kontrollerat |
| Filens status vid Pythons kontroll | Ej kontrollerat |
| Hotnamn i händelse 1116 | Ej kontrollerat |
| Åtgärd i händelse 1117 | Ej kontrollerat |
| SHA-256 och resultat på VirusTotal | Ej kontrollerat |

Skärmdumpen läggs till efter körningen.
<!-- Ersätt raden ovan och denna kommentar med följande bild när filen finns.
![Python, PowerShell, Defender och VirusTotal vid testet](dump.png)
-->
