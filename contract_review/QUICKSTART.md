# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Set Up Environment

```bash
# Navigate to contract_review directory
cd Langchain_Assignment/contract_review

# Create .env file
copy .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here
```

### Step 2: Test the Application

```bash
# Run test with sample contract
python test_contract_review.py
```

### Step 3: Review Your Contract

```bash
# Run the main application
python contract_review.py

# Follow the prompts:
# 1. Enter path to your PDF contract
# 2. Select review type
# 3. View results
```

## 📋 Example Commands

### Windows PowerShell
```powershell
cd "C:\Users\Asus\OneDrive\Documents\Iauro Certification2\Langchain_Assignment\contract_review"
python contract_review.py
```

### Command Prompt
```cmd
cd C:\Users\Asus\OneDrive\Documents\Iauro Certification2\Langchain_Assignment\contract_review
python contract_review.py
```

## 🔑 Getting an OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key
5. Add to `.env` file:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

## 📄 Sample Contract for Testing

If you don't have a contract PDF, you can:

1. **Use the test script** (includes sample contract):
   ```bash
   python test_contract_review.py
   ```

2. **Create a sample PDF**:
   - Open Microsoft Word or Google Docs
   - Copy any contract template
   - Save as PDF
   - Use that PDF with the application

3. **Download sample contracts**:
   - Search for "sample contract PDF" online
   - Use any business agreement template

## ⚡ Quick Test Without PDF

```python
# Run Python interpreter
python

# Import and test
from contract_review import review_contract
import os

os.environ["OPENAI_API_KEY"] = "your-key-here"

sample = "This is a contract between Party A and Party B..."
result = review_contract(sample, "general")
print(result)
```

## 🎯 Review Type Guide

| Type | Use When | Output |
|------|----------|--------|
| General | First overview | Summary, key terms, parties |
| Legal | Legal concerns | Compliance, risks, clauses |
| Financial | Cost analysis | Payment terms, obligations |
| Risk | Risk assessment | Liabilities, termination |
| All | Comprehensive | All of the above |

## 💡 Tips

- Start with "General Review" for overview
- Use "All Reviews" for important contracts
- Save results for documentation
- Review multiple times with different focus areas
- Always have legal professionals review important contracts

## ❓ Common Issues

**Issue**: "OPENAI_API_KEY not found"
**Fix**: Create `.env` file with your API key

**Issue**: "File not found"
**Fix**: Use full path to PDF file

**Issue**: "Module not found"
**Fix**: Install requirements from parent directory:
```bash
cd ..
pip install -r requirements.txt
cd contract_review
```

## 📞 Need Help?

Check the full README.md for detailed documentation.
