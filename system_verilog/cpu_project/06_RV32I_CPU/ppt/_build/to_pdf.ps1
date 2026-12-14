param($srcDir, $outDir)
$ErrorActionPreference = 'Stop'
if (!(Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }

$app = New-Object -ComObject PowerPoint.Application
$app.DisplayAlerts = 1  # ppAlertsNone
$files = Get-ChildItem -Path $srcDir -Filter '*.pptx' | Sort-Object Name

try {
    foreach ($f in $files) {
        $pdfPath = Join-Path $outDir ($f.BaseName + '.pdf')
        Write-Host "Converting $($f.Name)..."
        $pres = $app.Presentations.Open($f.FullName, $true, $false, $false)
        try {
            $pres.SaveAs($pdfPath, 32)  # 32 = ppSaveAsPDF
        } finally {
            $pres.Close()
        }
    }
    Write-Host "ALL_DONE"
} finally {
    try {
        if ($app.Presentations.Count -eq 0) { $app.Quit() }
    } catch {}
}
