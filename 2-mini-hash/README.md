# Övning 2 – Lösenordssäkerhet och hashning

## Syfte

Jag undersöker hur en tjänst kan kontrollera ett lösenord utan att spara det
i klartext. Övningen tar upp hur valet av lösenord och sättet att lagra det
påverkar säkerheten. Jag genomför övningen individuellt.

## Testmiljö

- Kali Linux
- Python 3.14.8, Bash och Hashcat 7.1.2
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

## Filer i övningen

| Fil | Innehåll |
| --- | --- |
| `safe-hash.py` | Python-skriptet som skapar tio slumpmässiga testlösenord enligt policyn ovan och bara skriver ut deras MD5-värden. |
| `my_passwords.txt` | De tio hashvärden som hör till den redovisade körningen, ett per rad. |
| `crack-hash.sh` | Bash-skriptet som användes i labben med Hashcat. |
| `pwned.png` | Två utsnitt ur samma skärmbild med slutstatus och resultat. |

## Så genomförde jag labben

Jag körde båda skripten i terminalen i Kali Linux från mappen `2-mini-hash`.
Jag använde Python 3 för `safe-hash.py` och Bash för `crack-hash.sh`.
Python-skriptet skrev ut hashvärdena som jag sparade i `my_passwords.txt`.
För att bedöma resultatet av Bash-skriptet läste jag av slutstatusen i
Hashcat och dokumenterade den i `pwned.png`.

## Kontroll av den sparade inlämningen

Öppna en terminal i repots rot och kör följande kommandon i Bash.
De visar Pythonversionen och räknar raderna i den sparade filen utan att ändra den.

```bash
cd 2-mini-hash
python3 --version
wc -l < my_passwords.txt
```

I min labb var Pythonversionen 3.14.8. Radantalet ska vara **10**.
Kontrollen startar inget av skripten.
Eftersom Python-skriptet använder slumpen kan en ny körning ge andra värden.
Skärmbilden hör till den ursprungliga körningen.

## Resultat från den individuella körningen

Vid mitt första försök kunde Hashcat inte starta testet. Bash-skriptet skrev
ändå ut ”Allt OK!”. Därför utgår jag från den slutstatus och det antal
som Hashcat själv rapporterade.

Den 30 december 2026 visade den avslutande körningen **Cracked** och
**Recovered 10/10** efter 2 minuter och 8 sekunder. Jag har utelämnat
testlösenorden och hashvärdena från bilden.

![Slutstatus Cracked och Recovered 10/10 i den individuella körningen](pwned.png)

## Slutsats

Alla tio testlösenord gick att återskapa trots att siffrorna valdes slumpmässigt.
För riktiga konton skulle jag använda längre, unika lösenord och lagra dem
med Argon2id och ett eget slumpmässigt salt för varje lösenord.
