#!/usr/bin/env bash
# Övning 1 – visa lokal systeminformation i Kali Linux.
set -euo pipefail

printf '=== Systemöversikt ===\n'
printf 'Tid: '
date '+%Y-%m-%d %H:%M'
printf 'Användar-ID: '
id -u
printf 'System och kärna: '
uname -sr
printf 'Drifttid: '
uptime -p
printf 'Teckenkodning: '
locale charmap

printf '\n=== Resurser ===\n'
printf 'Tillgängliga processorenheter: '
nproc
printf 'Bitbredd (long): '
getconf LONG_BIT
printf 'Antal processer: '
ps -e -o pid= | wc -l
# Hoppa över två rubrikrader. Visa antal, inte adresser eller namn.
awk 'NR > 2 {antal++} END {print "Nätverksgränssnitt inklusive loopback:", antal+0}' /proc/net/dev

printf '\n=== Minne ===\n'
free -h
printf '\n=== Diskutrymme på / ===\n'
df -h --output=size,used,avail,pcent /
