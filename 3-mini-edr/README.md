# Övning 3 – Antivirustest i Windows

Jag testade hur Microsoft Defender reagerade på EICAR, en ofarlig teststräng för antivirusprogram. Jag jämförde vad Python kunde läsa från disken med vad Defender registrerade i sin händelselogg.

## Resultat den 30 december 2026

| Lokal tid | Vad som hände |
| --- | --- |
| 04:34:44 | Jag startade `av-test.py`. Skriptet skapade `AS20-EICAR-test.txt` i en tillfällig mapp. |
| 04:34:59 | Defender registrerade `Virus:DOS/EICAR_Test_File` i händelse **1116**. |
| Cirka 04:35:14 | Efter 30 sekunder kunde Python fortfarande läsa filen. Innehållet var oförändrat. |
| 04:35:27 | Defender registrerade åtgärden **Karantän** i händelse **1117**. Åtgärden slutfördes med felkod `0x00000000`. |

Vid de första försöken hittade jag inga händelser med ID 1116 eller 1117, även när jag ökade väntetiden från 3 till 30 sekunder. Under körningen ovan startade jag också en manuell genomsökning av testfilen i ett andra PowerShell-fönster.

Båda loggposterna gällde samma sökväg. Det gick 28 sekunder mellan upptäckten och den loggade åtgärden. Pythons kontroll hamnade mitt i det intervallet. Att filen gick att läsa efter 30 sekunder räckte därför inte för att avgöra om Defender hade upptäckt den.

## Kontroll med VirusTotal

Testfilen var 68 byte. Jag kontrollerade filens SHA-256 med `Get-FileHash` och fick samma värde som i Python och [rapporten på VirusTotal](https://www.virustotal.com/gui/file/275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f). Vid kontrollen flaggade **65 av 67** motorer filen.

```text
275a021bbfb6489e54d471899f7db9d1663fc695ec2fe2a2c4538aabf651fd0f
```

## Så kör du testet

Använd en godkänd Windows-labbmiljö med Microsoft Defender, Python 3 och Windows PowerShell. Låt skyddet vara aktiverat. EICAR kan utlösa riktiga säkerhetslarm. Öppna PowerShell i mappen `3-mini-edr`.

```powershell
python .\av-test.py
```

Skriptet kontrollerar att datorn kör Windows, beräknar SHA-256 och skriver ut en länk till VirusTotal utan att ladda upp filen. Det skriver testfilen utanför Git-repot, väntar 30 sekunder och kontrollerar om filen går att läsa och har samma innehåll. Python försöker sedan städa bort den tillfälliga mappen.

### Manuell genomsökning vid behov

```powershell
Get-ChildItem -Path "$env:TEMP\as20-*" -Directory |
    Get-ChildItem -File -Filter "AS20-EICAR-test.txt" |
    ForEach-Object {
        Start-MpScan -ScanType CustomScan -ScanPath $_.FullName -ErrorAction Stop
    }
```

Kör kommandot i ett andra PowerShell-fönster medan Python väntar. Det letar efter testfilen i de tillfälliga testmapparna och ber Defender att söka igenom varje träff. När Python har städat bort mappen går det inte längre att hitta filen där.

### Läs Defenders logg

```powershell
.\get-telemetry.ps1
```

Skriptet visar de fyra senaste händelserna med ID 1116 (upptäckt) eller 1117 (åtgärd). Jämför tid, hotnamn och hela sökvägen för att koppla händelserna till rätt test. Kör loggskriptet igen om åtgärden dröjer.

```powershell
eventvwr.msc
```

Kommandot öppnar Loggboken. Samma händelser finns under **Program- och tjänsteloggar → Microsoft → Windows → Windows Defender → Operational**.

## Skärmbilder

Den första bilden visar en tidigare körning utan träffar. Därefter visas testet med manuell genomsökning, de två loggposterna och kontrollen på VirusTotal.

![Python, PowerShell, Defender-händelserna 1116 och 1117 samt VirusTotal](dump.png)
