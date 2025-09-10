# run_demo.ps1
# -------------------------------------------------------
# AI Hacker Demo Script: Spinner + Python Scan + Error
# -------------------------------------------------------

# Step 0: Change directory to where the files are located
cd "C:\Users\HP\Desktop\AiHacker\Tools A"

# Step 1: Open spinner in the default browser
Write-Host "Opening spinner in browser..."
Start-Process ".\spinner.html"

# Step 2: Run the results script
Write-Host "Running scan results..."
try {
    python .\resultTableHighlight.py
    Write-Host "Scan results completed successfully."
}
catch {
    Write-Host "Scan results script failed. Running error handler..."
    python .\clearErrors.py
}

# Step 3: Final message
Write-Host "Scan complete! Check the browser for spinner and console for results/errors."
