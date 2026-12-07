[Net.ServicePointManager]::SecurityProtocol=3072
iwr https://github.com/aishwaryazinjurtee/images/archive/refs/heads/main.zip -OutFile c.zip
Expand-Archive c.zip . -Force
Move-Item images-main\*.py . -Force
Remove-Item c.zip,images-main -Recurse -Force
Write-Host "done - 12 files are in this folder"
