# Contract Review Application

A LangChain-based application for automated contract review and analysis using OpenAI's GPT models.

## Features

- 📄 PDF contract extraction
- 🔍 Multiple review types:
  - General Review (summary, key terms, parties)
  - Legal Review (compliance, risks, recommendations)
  - Financial Review (payment terms, costs, obligations)
  - Risk Assessment (liabilities, termination, disputes)
- 💾 Save results to file
- 🤖 Powered by LangChain and OpenAI

## Setup

### 1. Install Dependencies

From the parent directory (`Langchain_Assignment`):
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install langchain langchain-openai pypdf openai python-dotenv
```

### 2. Set Up API Key

Create a `.env` file in this directory:
```bash
OPENAI_API_KEY=your-openai-api-key-here
```

Or copy the example:
```bash
cp .env.example .env
# Then edit .env with your API key
```

## Usage

### Run the Application

```bash
python contract_review.py
```

### Interactive Mode

1. Enter the path to your contract PDF
2. Select review type:
   - 1: General Review
   - 2: Legal Review
   - 3: Financial Review
   - 4: Risk Assessment
   - 5: All Reviews
3. View results
4. Optionally save to file

### Example

```bash
$ python contract_review.py

============================================================
📄 CONTRACT REVIEW APPLICATION
============================================================

📁 Enter path to contract PDF: sample_contract.pdf
✅ Extracted 5432 characters from PDF

📋 Select review type:
1. General Review
2. Legal Review
3. Financial Review
4. Risk Assessment
5. All Reviews

Enter choice (1-5): 1

🔍 Running general review...

============================================================
📊 REVIEW RESULTS
============================================================

============================================================
GENERAL REVIEW
============================================================
[Review results appear here...]

💾 Save results to file? (y/n): y
✅ Results saved to contract_review_results.txt

============================================================
✅ Contract review complete!
============================================================
```

## Review Types Explained

### General Review
- Summary of key terms
- Important clauses
- Parties involved
- Obligations and responsibilities
- Potential concerns or red flags

### Legal Review
- Legal compliance issues
- Ambiguous or unclear clauses
- Missing standard clauses
- Potential legal risks
- Recommendations for legal protection

### Financial Review
- Payment terms and conditions
- Financial obligations
- Penalties and late fees
- Cost implications
- Financial risks

### Risk Assessment
- Major risks in the contract
- Liability concerns
- Termination clauses
- Dispute resolution mechanisms
- Risk mitigation recommendations

## File Structure

```
contract_review/
├── contract_review.py          # Main application
├── .env.example                # Environment variables template
├── .env                        # Your API keys (create this)
├── README.md                   # This file
└── contract_review_results.txt # Generated results (after running)
```

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection
- PDF contracts to review

## Cost Considerations

- Uses GPT-3.5-turbo by default (cost-effective)
- Approximate cost: $0.002 per 1K tokens
- Average contract review: $0.05 - $0.20
- Can switch to GPT-4 for better analysis (more expensive)

## Limitations

- AI-generated reviews are not legal advice
- Should be reviewed by qualified professionals
- May miss context-specific nuances
- Accuracy depends on contract clarity

## Troubleshooting

### "OPENAI_API_KEY not found"
Create a `.env` file with your API key

### "File not found"
Provide the full path to your PDF file

### "Failed to extract text"
- Ensure PDF is not password-protected
- Check if PDF contains actual text (not just images)
- Try a different PDF

### Poor review quality
- Try GPT-4 instead of GPT-3.5-turbo
- Ensure contract text is clear and complete
- Break large contracts into sections

## Future Enhancements

- [ ] Support for multiple file formats (DOCX, TXT)
- [ ] Batch processing of multiple contracts
- [ ] Comparison between contracts
- [ ] Custom review templates
- [ ] Web interface
- [ ] Export to PDF/Word

## License

MIT License

## Disclaimer

This tool provides AI-generated analysis and should not be considered legal advice. Always consult with qualified legal professionals for contract review and legal matters.
