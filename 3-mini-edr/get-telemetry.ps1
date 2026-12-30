# Läs de fyra senaste detektionerna och åtgärderna i Microsoft Defender.
$filter = @{
    LogName = 'Microsoft-Windows-Windows Defender/Operational'
    Id      = 1116, 1117
}

Write-Host 'Microsoft Defender | 1116 = upptäckt | 1117 = åtgärd' -ForegroundColor Cyan
try {
    $events = Get-WinEvent -FilterHashtable $filter -MaxEvents 4 -ErrorAction Stop
}
catch {
    if ($_.FullyQualifiedErrorId -like 'NoMatchingEventsFound*') {
        Write-Host 'Inga händelser med ID 1116 eller 1117 hittades i loggen.'
        return
    }

    Write-Error "Kunde inte läsa Defender-loggen. $($_.Exception.Message)"
    exit 1
}

Write-Host 'Jämför tid och sökväg med testet. Äldre händelser kan gälla andra filer.'
$events | Format-List -Property TimeCreated, Id, Message
