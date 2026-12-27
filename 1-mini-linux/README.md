# Övning 1 – Systemöversikt i Kali Linux

`script.sh` visar en översikt över den lokala Linuxmiljön. Den kan användas för att kontrollera exempelvis hur mycket minne och diskutrymme som finns tillgängligt i en virtuell maskin. Skriptet läser information utan att ändra systeminställningar eller kontakta andra datorer.

## Körning

Öppna en terminal i katalogen `1-mini-linux` i Kali Linux. Kör som vanlig användare med Bash.

```bash
bash script.sh
```

För att även spara resultatet lokalt kan du i stället köra `bash script.sh | tee outdata.txt`. Regeln `*.txt` i `.gitignore` gör att Git ignorerar nya textfiler med den ändelsen. Granska alltid innehållet innan du delar en skärmdump.

## Så fungerar skriptet

| Kommando | Vad det visar |
| --- | --- |
| `date` | Lokalt datum och klockslag |
| `id -u` | Den aktuella användarens numeriska ID |
| `uname -sr` | Operativsystemets kärna och version |
| `uptime -p` | Hur länge systemet varit igång |
| `locale charmap` | Terminalmiljöns teckenkodning |
| `nproc` | Antal processorenheter som är tillgängliga för processen |
| `getconf LONG_BIT` | Antal bitar i datatypen long |
| `ps -e -o pid=` | En rad per synlig process utan rubrik |
| `wc -l` | Räknar raderna från ps för att visa antalet processer |
| `awk` | Räknar gränssnitt i /proc/net/dev efter de två rubrikraderna |
| `free -h` | Arbetsminne och växlingsutrymme |
| `df -h` | Storlek, använt och ledigt utrymme för rotfilsystemet |

## Exempel från Kali Linux

![Terminal i Kali Linux med resultatet av script.sh](dump.png)
