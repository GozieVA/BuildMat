Write-Host "=== BuildMat.com - Pushing to GitHub ===" -ForegroundColor Green
Write-Host ""

# Check git status
Write-Host "1. Checking git status..." -ForegroundColor Cyan
git status

Write-Host ""

# Try to push to main or master
Write-Host "2. Pushing to GitHub..." -ForegroundColor Cyan
Write-Host ""
Write-Host "Attempting to push to 'main' branch..." -ForegroundColor Yellow
git push -u origin main

if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "Main branch not found, trying 'master' branch..." -ForegroundColor Yellow
    git push -u origin master
}

Write-Host ""
Write-Host "=== Done! ===" -ForegroundColor Green
Write-Host "If you saw no errors, check your repository at:" -ForegroundColor Cyan
Write-Host "https://github.com/GozieVA/BuildMat" -ForegroundColor Blue
