# Set local execution policy for PowerShell scripts
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

# Create explicit virtual environment
Write-Host "Creating Python Virtual Environment (.venv)..."
python -m venv .venv

# Activate and update pip
Write-Host "Activating venv and upgrading pip..."
.\.venv\Scripts\activate
python -m pip install --upgrade pip

# Install required packages
Write-Host "Installing Vnstock and Data Science tools..."
pip install -U vnstock pandas matplotlib plotly jupyter python-dotenv

Write-Host "Vibe coding environment setup complete."
Write-Host "To start working, run: .\.venv\Scripts\activate"
Write-Host "If you have an API key, don't forget to set up your .env file."
