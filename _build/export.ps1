param([string]$pptx, [string]$out)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$app = New-Object -ComObject PowerPoint.Application
$pres = $app.Presentations.Open($pptx, $true, $false, $false)
$i = 1
foreach ($s in $pres.Slides) { $s.Export((Join-Path $out ("slide-{0:D2}.png" -f $i)), "PNG", 1280, 720); $i++ }
$pres.Close()
