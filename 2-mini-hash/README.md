# Övning 2 – Lösenordssäkerhet och hashning

## Syfte

Jag undersöker hur en tjänst kan kontrollera ett lösenord utan att spara det
i klartext. Övningen tar upp hur valet av lösenord och sättet att lagra det
påverkar säkerheten. Jag genomför övningen individuellt.

## Testmiljö

- Kali Linux
- Python 3.14.8 och Bash
- Git för versionshantering och GitHub för inlämning

![Terminalen i Kali Linux visar Python 3.14.8](python-version.png)

## Lösenordspolicy

### I övningen

I labben använde jag 10 fiktiva testlösenord. Varje lösenord bestod av
exakt 10 slumpmässigt valda siffror (0–9) och innehöll inga bokstäver
eller specialtecken. Den här policyn gäller bara för övningen.

Testlösenorden får inte hämtas från riktiga konton eller återanvändas på någon tjänst.
Innan jag publicerar en skärmbild kontrollerar jag att den inte innehåller
privata uppgifter, åtkomsttoken eller nycklar.

### För riktiga konton

För en tjänst där lösenordet är den enda inloggningsfaktorn skulle jag välja
följande regler med stöd av [NIST:s riktlinjer för lösenord](https://pages.nist.gov/800-63-4/sp800-63b.html).

- Kräv minst 15 tecken och sätt maxlängden till minst 64 tecken.
- Neka vanliga lösenord och lösenord som finns i kända läckor.
- Tillåt lösenordshanterare och inklistring så att det är enkelt att använda
  ett unikt lösenord för varje tjänst.
- Kräv byte vid tecken på att lösenordet har röjts. Undvik schemalagda byten
  och krav på särskilda kombinationer av teckentyper.

## Hur kontrolleras ett lösenord?

När en användare skapar ett konto kan tjänsten generera ett slumpmässigt
värde som kallas **salt**. Tjänsten beräknar ett kontrollvärde från lösenordet
och saltet och sparar kontrollvärdet, saltet och de inställningar som användes.
Vid nästa inloggning använder tjänsten samma salt och inställningar för att
kontrollera det lösenord som användaren skriver in.

Om två personer väljer samma lösenord får de ändå olika kontrollvärden när
tjänsten använder olika salt. Det gör att en jämförelse av de sparade värdena
inte avslöjar vilka användare som har valt samma lösenord.

### Varför är MD5 olämpligt?

MD5 är utformat för snabba beräkningar. Vid lösenordslagring vill man att
varje kontroll ska kräva en viss mängd tid och minne. Ett salt gör värdena
unika men ändrar inte hur snabb MD5 är. För en ny tjänst skulle jag därför
välja en särskild funktion för lösenordslagring, exempelvis Argon2id, enligt
[OWASP:s rekommendationer för lösenordslagring](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).
## Körinstruktioner

Övningen genomfördes i Kali Linux med Python 3, Bash och Hashcat.

### Förberedelser

Jag öppnade terminalen och navigerade till projektmappen.

```bash
cd ~/kod/as20/2-mini-hash
```

Därefter kontrollerade jag vilken version av Python som var installerad.

```bash
python3 --version
```

### Genomförande

Jag använde följande filer under övningen.

| Fil | Funktion |
| --- | --- |
| `safe-hash.py` | Genererar slumpmässiga testlösenord och beräknar deras MD5-hashar. |
| `my_passwords.txt` | Innehåller de tio genererade hashvärdena, ett per rad. |
| `crack-hash.sh` | Bash-skript som användes för säkerhetstestet med Hashcat. |

Jag genomförde övningen med egenproducerade testdata enligt den
lösenordspolicy som beskrivs ovan. Under körningen följde jag
förloppet i terminalen och kontrollerade slutresultatet när
körningen var färdig.

### Kontroll av resultat

Jag kontrollerade att samtliga tio hashvärden hade behandlats
och dokumenterade slutresultatet med en skärmbild.
## Resultat från den individuella körningen

Den 30 december 2026 rapporterade Hashcat **10 av 10** i den avslutande
körningen. Bilden visar två utsnitt ur samma skärmdump. Det övre visar
statusen och det nedre visar resultatet. Testlösenord och hashvärden har
utelämnats.

![Slutstatus Cracked och Recovered 10/10 i den individuella körningen](pwned.png)
