# Virtual Environment Setup

## Changes Made

The project has been updated to use a Python virtual environment (`.venv`) for dependency isolation.

### Modified Files

1. **setup.sh**
   - Now creates a `.venv` virtual environment if it doesn't exist
   - Activates the virtual environment before installing dependencies
   - Upgrades pip before installing requirements
   - Updated instructions to mention activating the venv

2. **.gitignore**
   - Added `.venv/` to ignore list

3. **README.md**
   - Added "Quick Setup" section highlighting `./setup.sh`
   - Added manual venv creation instructions
   - Updated usage section to show venv activation

4. **QUICKSTART.md**
   - Updated installation steps to mention venv creation
   - Added venv activation step before running the scraper

## How to Use

### First Time Setup

```bash
# Run the setup script
./setup.sh
```

This will:
1. Create `.venv` directory
2. Install all dependencies inside the virtual environment
3. Install Playwright browsers
4. Set up configuration files

### Daily Usage

Before running the scraper, activate the virtual environment:

```bash
# On macOS/Linux
source .venv/bin/activate

# On Windows
.venv\Scripts\activate
```

Then run the scraper:

```bash
python -m src.main
```

### Deactivating

When done, deactivate the virtual environment:

```bash
deactivate
```

## Benefits

✅ **Isolation**: Dependencies don't conflict with system Python  
✅ **Reproducibility**: Same environment across different machines  
✅ **Clean**: Easy to delete and recreate if needed  
✅ **Best Practice**: Standard Python development workflow  

## Troubleshooting

**Virtual environment not activating?**
- Make sure you're in the project directory
- Check that `.venv` directory exists
- Try recreating: `rm -rf .venv && ./setup.sh`

**Permission denied on setup.sh?**
```bash
chmod +x setup.sh
```

**Dependencies not found when running?**
- Make sure virtual environment is activated
- Check that `$VIRTUAL_ENV` is set: `echo $VIRTUAL_ENV`
- Should show path to `.venv` directory

## Manual Virtual Environment Management

### Create Virtual Environment
```bash
python3 -m venv .venv
```

### Activate
```bash
# macOS/Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
playwright install chromium
```

### Deactivate
```bash
deactivate
```

### Remove Virtual Environment
```bash
rm -rf .venv
```

## Integration with IDEs

### VS Code
Add to `.vscode/settings.json`:
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/.venv/bin/python"
}
```

### PyCharm
1. Go to Settings → Project → Python Interpreter
2. Click gear icon → Add
3. Select "Existing environment"
4. Browse to `.venv/bin/python`

## Why Virtual Environments?

Virtual environments are a Python best practice that:

1. **Prevent Conflicts**: Each project has its own dependencies
2. **Version Control**: Lock specific package versions per project
3. **Clean System**: Don't pollute system Python installation
4. **Portability**: Easy to share exact environment via requirements.txt
5. **Testing**: Test with different Python/package versions

## Alternative: Using venv vs virtualenv vs conda

This project uses Python's built-in `venv` module, which is:
- ✅ Built into Python 3.3+
- ✅ No additional installation needed
- ✅ Lightweight and fast
- ✅ Standard Python tool

Alternatives:
- **virtualenv**: Older tool, more features, requires installation
- **conda**: For data science, manages non-Python dependencies
- **pipenv**: Combines pip and virtualenv, uses Pipfile

For this project, `venv` is sufficient and recommended.


