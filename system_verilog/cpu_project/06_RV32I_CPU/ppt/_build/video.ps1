param($src, $out)
$app = New-Object -ComObject PowerPoint.Application
$p = $app.Presentations.Open($src, $true, $false, $false)
$p.CreateVideo($out, $false, 2, 720, 12, 80)
while ($p.CreateVideoStatus -eq 1 -or $p.CreateVideoStatus -eq 2) { Start-Sleep -Seconds 2 }
"status $($p.CreateVideoStatus)"
$p.Close()
