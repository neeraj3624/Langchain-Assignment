"""
Test script for contract review application
"""

import os
from contract_review import extract_text_from_pdf, review_contract

def test_with_sample_text():
    """
    Test the review function with sample contract text.
    """
    print("\n" + "="*60)
    print("🧪 TESTING CONTRACT REVIEW")
    print("="*60)
    
    # Sample contract text
    sample_contract = """
    SOFTWARE DEVELOPMENT AGREEMENT
    
    This Agreement is entered into as of January 1, 2024, between:
    
    Client: TechCorp Inc.
    Developer: DevSolutions LLC
    
    1. SCOPE OF WORK
    The Developer agrees to design, develop, and deliver a custom web application
    as specified in Exhibit A.
    
    2. PAYMENT TERMS
    Total project cost: $50,000
    Payment schedule:
    - 30% upon signing ($15,000)
    - 40% upon completion of development ($20,000)
    - 30% upon final delivery ($15,000)
    All payments due within 15 days of invoice.
    
    3. TIMELINE
    Project completion: 12 weeks from start date
    Weekly progress reports required
    
    4. INTELLECTUAL PROPERTY
    Upon full payment, all IP rights transfer to Client.
    Developer retains rights to pre-existing code.
    
    5. WARRANTIES
    Software will be free from defects for 90 days after delivery.
    6 months of technical support included.
    
    6. TERMINATION
    Either party may terminate with 30 days written notice.
    Client pays for all work completed to date upon termination.
    """
    
    print("\n📄 Sample Contract:")
    print("-" * 60)
    print(sample_contract[:200] + "...")
    print("-" * 60)
    
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("\n⚠️  OPENAI_API_KEY not found!")
        print("Set it in .env file or environment variable")
        print("\nSkipping API test...")
        return
    
    # Test general review
    print("\n🔍 Testing General Review...")
    try:
        result = review_contract(sample_contract, "general")
        print("\n✅ General Review Result:")
        print("-" * 60)
        print(result[:500] + "..." if len(result) > 500 else result)
        print("-" * 60)
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "="*60)
    print("✅ Test complete!")
    print("="*60)


if __name__ == "__main__":
    test_with_sample_text()
