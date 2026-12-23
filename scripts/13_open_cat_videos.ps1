$urls = @(
  "https://www.youtube.com/watch?v=J---aiyznGQ",
  "https://www.youtube.com/watch?v=0Bmhjf0rKe8",
  "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
)
foreach ($u in $urls) { Start-Process $u; Start-Sleep -Milliseconds 400 }
