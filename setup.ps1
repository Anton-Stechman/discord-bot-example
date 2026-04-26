# Read deps.json
$deps = Get-Content -Raw -Path "$PSScriptRoot\deps.json" | ConvertFrom-Json
$requiredVersion = $deps.python.version
$packages = $deps.python.packages

# Resolve a Python executable matching the required version.
# Returns a hashtable @{ Exe = "..."; Args = @(...) } or $null.
function Get-PythonExe {
    param([string]$Version)

    # Try the Python Launcher with an explicit version (preferred on Windows)
    if (Get-Command "py" -ErrorAction SilentlyContinue) {
        $ver = & py "-$Version" -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>$null
        if ($ver -eq $Version) { return @{ Exe = "py"; Args = @("-$Version") } }
    }

    # Fall back to generic python / python3 commands
    foreach ($cmd in @("python", "python3")) {
        if (Get-Command $cmd -ErrorAction SilentlyContinue) {
            $ver = & $cmd -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')" 2>$null
            if ($ver -eq $Version) { return @{ Exe = $cmd; Args = @() } }
        }
    }

    return $null
}

$python = Get-PythonExe -Version $requiredVersion

if ($python) {
    Write-Host "Found Python $requiredVersion ($($python.Exe) $($python.Args -join ' '))." -ForegroundColor Green
} else {
    Write-Host "Python $requiredVersion not found. Please install it from https://www.python.org/downloads/release/python-$($requiredVersion -replace '\.','')/" -ForegroundColor Yellow
    $install = Read-Host "Press Enter after installing Python $requiredVersion, or type 'exit' to quit"
    if ($install -eq "exit") { exit 1 }

    $python = Get-PythonExe -Version $requiredVersion
    if (-not $python) {
        Write-Error "Python $requiredVersion still not found. Exiting."
        exit 1
    }
}

# Create .venv
$venvPath = "$PSScriptRoot\.venv"
if (-not (Test-Path $venvPath)) {
    Write-Host "Creating virtual environment at $venvPath..." -ForegroundColor Cyan
    & $python.Exe @($python.Args) -m venv $venvPath
} else {
    Write-Host "Virtual environment already exists." -ForegroundColor Green
}

# Activate .venv
$activateScript = "$venvPath\Scripts\Activate.ps1"
if (-not (Test-Path $activateScript)) {
    Write-Error "Could not find venv activation script at $activateScript"
    exit 1
}
. $activateScript
Write-Host "Virtual environment activated." -ForegroundColor Cyan

# Install packages
Write-Host "Installing packages: $($packages -join ', ')..." -ForegroundColor Cyan
pip install @packages
Write-Host "Setup complete." -ForegroundColor Green
