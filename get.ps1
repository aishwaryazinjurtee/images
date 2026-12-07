[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
iwr https://github.com/aishwaryazinjurtee/images/archive/refs/heads/main.zip -OutFile c.zip
Expand-Archive c.zip . -Force
Write-Host "done - open the folder images-main"
