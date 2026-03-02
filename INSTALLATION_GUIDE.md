# Installation Guide for Langchain Assignment

## Quick Start

### Method 1: Double-click the batch file (Easiest)
Simply double-click `install_requirements.bat` in Windows Explorer

### Method 2: Run PowerShell script
```powershell
cd "C:\Users\Asus\OneDrive\Documents\Iauro Certification2\Langchain_Assignment"
.\install_requirements.ps1
```

### Method 3: Manual Installation (Step by Step)

#### Step 1: Open PowerShell or Command Prompt
Navigate to the project directory:
```powershell
cd "C:\Users\Asus\OneDrive\Documents\Iauro Certification2\Langchain_Assignment"
```

#### Step 2: Activate Virtual Environment

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

**Git Bash:**
```bash
source venv/Scripts/activate
```

#### Step 3: Upgrade pip (Optional but recommended)
```bash
python -m pip install --upgrade pip
```

#### Step 4: Install Requirements
```bash
pip install -r requirements.txt
```

## What Will Be Installed

The following packages will be installed:
- **langchain** - Framework for LLM applications
- **langchain-openai** - OpenAI integration for LangChain
- **langgraph** - Graph-based workflows for LangChain
- **pypdf** - PDF file processing
- **openai** - OpenAI API client
- **pydantic** - Data validation
- **python-dotenv** - Environment variable management
- **requests** - HTTP library

## Troubleshooting

### Issue 1: "Activate.ps1 cannot be loaded"
**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue 2: "pip is not recognized"
**Solution:**
Make sure virtual environment is activated (you should see `(venv)` in your prompt)

### Issue 3: Installation is slow
**Solution:**
This is normal. LangChain and its dependencies are large packages. It may take 5-10 minutes.

### Issue 4: Permission denied
**Solution:**
Run PowerShell or Command Prompt as Administrator

### Issue 5: Network/SSL errors
**Solution:**
```bash
pip install --trusted-host pypi.org --trusted-host files.pythonhosted.org -r requirements.txt
```

## Verify Installation

After installation, verify packages are installed:

```bash
pip list
```

You should see all the packages listed above.

## Alternative: Install Packages One by One

If the requirements.txt installation fails, install packages individually:

```bash
pip install langchain
pip install langchain-openai
pip install langgraph
pip install pypdf
pip install openai
pip install pydantic
pip install python-dotenv
pip install requests
```

## Next Steps

After successful installation:
1. Create a `.env` file with your API keys
2. Run your LangChain application
3. Check the project README for usage instructions

## Estimated Installation Time

- Fast internet: 3-5 minutes
- Slow internet: 10-15 minutes
- Total download size: ~200-300 MB

## System Requirements

- Python 3.8 or higher
- 500 MB free disk space
- Internet connection
- Windows 10/11 (for this guide)
