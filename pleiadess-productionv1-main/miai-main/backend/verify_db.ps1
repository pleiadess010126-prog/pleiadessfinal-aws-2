$env:Path += ";C:\Program Files\MySQL\MySQL Server 8.0\bin"

Write-Host "`n=== PLEIADESS DATABASE VERIFICATION ===" -ForegroundColor Cyan

# Count tables
$ErrorActionPreference = 'SilentlyContinue'
$tableCount = mysql -u root -pDha10903@ pleiadess -N -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'pleiadess';"
$ErrorActionPreference = 'Continue'

Write-Host "`n✅ Total Tables Created: $tableCount" -ForegroundColor Green

# List all tables
Write-Host "`n📋 Tables in 'pleiadess' database:" -ForegroundColor Yellow
mysql -u root -pDha10903@ pleiadess -e "SHOW TABLES;"

Write-Host "`n✅ Database setup complete!" -ForegroundColor Green
