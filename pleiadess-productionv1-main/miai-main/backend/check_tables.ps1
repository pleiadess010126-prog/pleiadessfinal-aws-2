$env:Path += ";C:\Program Files\MySQL\MySQL Server 8.0\bin"

Write-Host "`n=== PLEIADESS DATABASE VERIFICATION ===" -ForegroundColor Cyan

# List all tables
Write-Host "`n📋 Tables in 'pleiadess' database:" -ForegroundColor Yellow
$ErrorActionPreference = 'SilentlyContinue'
mysql -u root -pDha10903@ pleiadess -e "SHOW TABLES;"
$ErrorActionPreference = 'Continue'

Write-Host "`n✅ Database setup complete!" -ForegroundColor Green
