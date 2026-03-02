# Clinical Assistant - Quick Start Guide

## ⚠️ IMPORTANT
**This is for educational purposes only. Not for actual patient care.**

## 🚀 Get Started in 3 Steps

### Step 1: Set Up Environment

```bash
# Navigate to clinical_assistant directory
cd Langchain_Assignment/clinical_assistant

# Create .env file
copy .env.example .env

# Edit .env and add your OpenAI API key
# OPENAI_API_KEY=sk-your-key-here
```

### Step 2: Test the Application

```bash
# Run test suite
python test_clinical.py
```

### Step 3: Run the Application

```bash
# Start the clinical assistant
python clinical_assistant.py
```

## 📋 Menu Options

1. **Generate Clinical Note** - Create structured documentation
2. **Differential Diagnosis** - Get possible diagnoses
3. **Treatment Plan** - Generate treatment recommendations
4. **Explain Medical Term** - Understand medical terminology
5. **Analyze Lab Results** - Interpret lab values
6. **Patient Education** - Create educational materials
7. **Medication Interaction Check** - Check drug interactions
8. **Exit** - Close the application

## 💡 Example Workflows

### Workflow 1: Document a Patient Visit

```
1. Select option 1 (Generate Clinical Note)
2. Enter patient information:
   - Patient ID: P001
   - Chief Complaint: Chest pain
   - Symptoms: chest pain, shortness of breath
   - Duration: 2 hours
   - Vital Signs: BP 140/90, HR 95
3. Review generated clinical note
```

### Workflow 2: Investigate Symptoms

```
1. Select option 2 (Differential Diagnosis)
2. Enter symptoms: fever, cough, fatigue
3. Enter patient history (optional)
4. Review possible diagnoses
5. Select option 3 (Treatment Plan) for chosen diagnosis
```

### Workflow 3: Patient Education

```
1. Select option 6 (Patient Education)
2. Enter condition: diabetes
3. Choose reading level: 8th grade
4. Review and share with patient
```

## 🎯 Tips for Best Results

### For Clinical Notes
- Be specific with symptoms
- Include duration and severity
- Provide complete vital signs
- Use standard medical terminology

### For Differential Diagnosis
- List all relevant symptoms
- Include patient history
- Mention onset and progression
- Note any red flags

### For Treatment Plans
- Specify exact diagnosis
- Include patient age
- List all allergies
- Mention current medications

### For Lab Analysis
- Use standard test names
- Include reference ranges
- Note if values are high/low
- Provide units of measurement

## 🔑 Getting an OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Sign in or create account
3. Click "Create new secret key"
4. Copy the key
5. Add to `.env` file

## 📊 Sample Test Cases

### Test Case 1: Headache
```
Symptoms: headache, nausea, light sensitivity
Duration: 3 days
Expected: Migraine, tension headache, cluster headache
```

### Test Case 2: Fever and Cough
```
Symptoms: fever, cough, fatigue, body aches
Duration: 5 days
Expected: Influenza, COVID-19, pneumonia
```

### Test Case 3: Chest Pain
```
Symptoms: chest pain, shortness of breath, sweating
Duration: 1 hour
Expected: Acute coronary syndrome, pulmonary embolism
```

## ⚡ Quick Commands

### Windows PowerShell
```powershell
cd "C:\Users\Asus\OneDrive\Documents\Iauro Certification2\Langchain_Assignment\clinical_assistant"
python clinical_assistant.py
```

### Run Specific Test
```bash
python -c "from test_clinical import test_clinical_note; test_clinical_note()"
```

## 🛡️ Safety Reminders

- ✅ Use for education and training
- ✅ Review all AI-generated content
- ✅ Consult healthcare professionals
- ❌ Do not use for actual patient care
- ❌ Do not enter real patient data
- ❌ Do not rely solely on AI suggestions

## 📞 Common Issues

**Issue**: "OPENAI_API_KEY not found"
**Fix**: Create `.env` file with your API key

**Issue**: "Module not found"
**Fix**: Install requirements:
```bash
cd ..
pip install -r requirements.txt
cd clinical_assistant
```

**Issue**: Slow responses
**Fix**: Normal for complex medical queries (30-60 seconds)

**Issue**: Inaccurate information
**Fix**: 
- Provide more detailed input
- Try GPT-4 for better accuracy
- Always verify with medical references

## 📚 Learning Resources

- Medical terminology guides
- Clinical documentation standards
- Differential diagnosis frameworks
- Treatment guidelines
- Patient education best practices

## 🎓 Educational Use Cases

### For Medical Students
- Practice clinical documentation
- Learn differential diagnosis
- Understand treatment planning
- Study medical terminology

### For Healthcare Providers
- Quick reference tool
- Patient education material
- Documentation templates
- Continuing education

### For Patients (with guidance)
- Understand medical terms
- Learn about conditions
- Prepare for appointments
- Health literacy improvement

## ⏱️ Expected Response Times

- Clinical Note: 20-30 seconds
- Differential Diagnosis: 30-45 seconds
- Treatment Plan: 30-45 seconds
- Medical Term: 15-20 seconds
- Lab Analysis: 20-30 seconds
- Patient Education: 30-45 seconds
- Medication Check: 20-30 seconds

## 💰 Cost Estimate

- Per query: $0.01 - $0.05
- 100 queries: $1 - $5
- Daily use (20 queries): $0.20 - $1.00

## 🔄 Updates and Improvements

Check README.md for:
- New features
- Bug fixes
- Best practices
- Additional examples

---

**Remember: This is an educational tool. Always consult qualified healthcare professionals for medical advice.**
