# LangChain Assignment

A collection of LangChain-based applications demonstrating various use cases including contract review and clinical assistance.

## 📁 Projects

### 1. Contract Review Application
AI-powered contract analysis and review system.

**Features:**
- PDF contract extraction
- Multiple review types (General, Legal, Financial, Risk)
- Automated analysis and recommendations
- Results export

**Location:** `contract_review/`

[View Documentation](contract_review/README.md)

### 2. Clinical Assistant
Medical documentation and diagnosis support system.

**Features:**
- Clinical note generation
- Differential diagnosis suggestions
- Treatment planning
- Medical term explanations
- Lab results analysis
- Patient education materials
- Medication interaction checks

**Location:** `clinical_assistant/`

[View Documentation](clinical_assistant/README.md)

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key
- pip package manager

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/neeraj3624/Langchain-Assignment.git
cd Langchain-Assignment
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up environment variables**

Create a `.env` file in each project directory:
```bash
OPENAI_API_KEY=your-openai-api-key-here
```

### Running the Applications

#### Contract Review
```bash
cd contract_review
python contract_review.py
```

#### Clinical Assistant
```bash
cd clinical_assistant
python clinical_assistant.py
```

## 📦 Dependencies

- `langchain` - LangChain framework
- `langchain-openai` - OpenAI integration
- `langgraph` - Graph-based workflows
- `pypdf` - PDF processing
- `openai` - OpenAI API client
- `pydantic` - Data validation
- `python-dotenv` - Environment variables
- `requests` - HTTP library

## 🔧 Installation Scripts

For easier setup, use the provided installation scripts:

**Windows (PowerShell):**
```powershell
.\install_requirements.ps1
```

**Windows (Batch):**
```cmd
install_requirements.bat
```

**Manual:**
```bash
pip install -r requirements.txt
```

## 📖 Documentation

Each project has its own detailed documentation:

- [Contract Review Documentation](contract_review/README.md)
- [Contract Review Quick Start](contract_review/QUICKSTART.md)
- [Clinical Assistant Documentation](clinical_assistant/README.md)
- [Clinical Assistant Quick Start](clinical_assistant/QUICKSTART.md)

## 🧪 Testing

Each application includes test scripts:

```bash
# Test Contract Review
cd contract_review
python test_contract_review.py

# Test Clinical Assistant
cd clinical_assistant
python test_clinical.py
```

## 🔑 Getting an OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create an account
3. Click "Create new secret key"
4. Copy the key
5. Add to `.env` file in each project directory

## 💡 Use Cases

### Contract Review
- Legal document analysis
- Contract compliance checking
- Risk assessment
- Financial term analysis
- Due diligence support

### Clinical Assistant
- Medical documentation
- Diagnosis support
- Treatment planning
- Patient education
- Medical terminology explanation

## ⚠️ Important Notes

### Contract Review
- AI-generated reviews are not legal advice
- Should be reviewed by qualified professionals
- Use for preliminary analysis only

### Clinical Assistant
- **For educational purposes only**
- **Not a substitute for professional medical advice**
- Always consult qualified healthcare providers
- Do not use for actual patient care

## 🛠️ Project Structure

```
Langchain-Assignment/
├── contract_review/
│   ├── contract_review.py
│   ├── test_contract_review.py
│   ├── README.md
│   ├── QUICKSTART.md
│   └── .env.example
├── clinical_assistant/
│   ├── clinical_assistant.py
│   ├── test_clinical.py
│   ├── README.md
│   ├── QUICKSTART.md
│   └── .env.example
├── requirements.txt
├── install_requirements.bat
├── install_requirements.ps1
├── INSTALLATION_GUIDE.md
└── README.md
```

## 🔄 Updates and Maintenance

- Regular updates to LangChain dependencies
- Improvements based on user feedback
- Bug fixes and performance enhancements
- New features and capabilities

## 📝 License

MIT License

## 👤 Author

Neeraj - [GitHub Profile](https://github.com/neeraj3624)

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

## 📧 Contact

For questions or support, please open an issue on GitHub.

## 🙏 Acknowledgments

- LangChain team for the excellent framework
- OpenAI for the powerful language models
- Python community for amazing libraries

## 📊 Version History

- **v1.0.0** - Initial release
  - Contract Review application
  - Clinical Assistant application
  - Complete documentation
  - Test suites

## 🔮 Future Enhancements

- [ ] Web interface for both applications
- [ ] Additional document formats support
- [ ] Batch processing capabilities
- [ ] Integration with external APIs
- [ ] Multi-language support
- [ ] Advanced analytics and reporting
- [ ] Mobile application versions

---

**Made with ❤️ using LangChain and OpenAI**
