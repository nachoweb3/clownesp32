$yt = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&list=RDdQw4w9WgXcQ&start_radio=1"
for ($i=0; $i -lt 5; $i++) { Start-Process $yt; Start-Sleep -Milliseconds 350 }
