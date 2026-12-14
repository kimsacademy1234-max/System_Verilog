$a=[Runtime.InteropServices.Marshal]::GetActiveObject('PowerPoint.Application')
foreach($p in $a.Presentations){ "$($p.FullName) | slides $($p.Slides.Count) | saved $($p.Saved) | ro $($p.ReadOnly) | windows $($p.Windows.Count)" }
