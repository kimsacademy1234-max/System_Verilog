param($src, $outdir, $slides, $prefix)
$app = New-Object -ComObject PowerPoint.Application
$p = $app.Presentations.Open($src, $true, $false, $false)
foreach ($i in $slides.Split(',')) { $p.Slides.Item([int]$i).Export("$outdir\$prefix$i.png", "PNG", 1920, 1080) }
$p.Close()
