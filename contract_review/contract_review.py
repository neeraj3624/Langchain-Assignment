import os
from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List, Optional
import json

# ========== 1. SETUP ==========
# Replace with your actual OpenAI API key
os.environ["OPENAI_API_KEY"] = "your-api-key-here"
llm = ChatOpenAI(model="gpt-4", temperature=0)

# ========== 2. EXTRACTION SCHEMA ==========
class Obligation(BaseModel):
    party: str = Field(description="The party responsible (e.g., 'Vendor', 'Client')")
    action: str = Field(description="What must be done")
    deadline: Optional[str] = Field(description="Due date if specified, else null")
    condition: Optional[str] = Field(description="Any conditions triggering this obligation")

class Date(BaseModel):
    date_type: str = Field(description="Type of date (e.g., 'Effective Date', 'Termination Date')")
    value: str = Field(description="The actual date as text")

class Risk(BaseModel):
    risk_type: str = Field(description="e.g., 'Liability', 'Confidentiality', 'Termination'")
    description: str = Field(description="Details of the risk")
    severity: Optional[str] = Field(description="'High', 'Medium', 'Low' if discernible")

class ContractReview(BaseModel):
    obligations: List[Obligation] = Field(description="List of obligations found")
    dates: List[Date] = Field(description="Key dates mentioned")
    risks: List[Risk] = Field(description="Potential risks identified")

# ========== 3. DOCUMENT LOADING ==========
def load_document(file_path):
    if file_path.endswith('.pdf'):
        loader = PyPDFLoader(file_path)
    else:
        loader = TextLoader(file_path, encoding='utf-8')
    documents = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )
    docs = text_splitter.split_documents(documents)
    return "\n\n".join([doc.page_content for doc in docs])

# ========== 4. EXTRACTION CHAIN ==========
structured_llm = llm.with_structured_output(ContractReview)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert legal contract reviewer. Extract obligations, dates, and risks from the following contract text. "
               "Obligations are specific duties one party must perform. Dates include effective dates, termination dates, deadlines. "
               "Risks are clauses that could lead to liability, breach, or unfavorable terms. Provide output in the specified JSON format."),
    ("human", "{contract_text}")
])

chain = prompt | structured_llm

# ========== 5. MAIN FUNCTION ==========
def review_contract(file_path):
    contract_text = load_document(file_path)
    result = chain.invoke({"contract_text": contract_text})
    return result

if __name__ == "__main__":
    # Place a sample contract file (PDF or TXT) in the same folder, e.g., "sample_contract.pdf"
    # For testing, you can create a simple text file with dummy content.
    sample_path = "sample_contract.txt"   # change to your actual file
    if not os.path.exists(sample_path):
        # Create a dummy file if none exists
        with open(sample_path, "w") as f:
            f.write("This Agreement is made on January 1, 2025 between Vendor and Client. "
                    "Vendor shall deliver the product by March 1, 2025. Client shall pay $1000 upon delivery. "
                    "Either party may terminate with 30 days notice. Vendor is liable for any damages.")
        print(f"Created dummy file: {sample_path}")
    
    result = review_contract(sample_path)
    print(json.dumps(result.dict(), indent=2))