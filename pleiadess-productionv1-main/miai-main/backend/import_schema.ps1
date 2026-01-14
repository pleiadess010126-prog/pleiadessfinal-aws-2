$env:Path += ";C:\Program Files\MySQL\MySQL Server 8.0\bin"
Get-Content schema.sql | mysql -u root -p"Dha10903@" pleiadess
Write-Host "`n✅ Schema imported successfully into 'pleiadess' database!" -ForegroundColor Green
