param($out)
$a=[Runtime.InteropServices.Marshal]::GetActiveObject('PowerPoint.Application')
foreach($p in $a.Presentations){ if($p.Name -eq 'draft_slide11_v20.pptx'){ $p.SaveCopyAs($out); "copied saved=$($p.Saved) slides=$($p.Slides.Count)" } }
