import os
from typing import TypedDict, List, Optional, Annotated
import operator
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END

# ========== 1. SETUP ==========
os.environ["OPENAI_API_KEY"] = "your-api-key-here"
llm = ChatOpenAI(model="gpt-4", temperature=0.5)

# ========== 2. DEFINE STATE ==========
class ClinicalState(TypedDict):
    symptoms: Annotated[List[str], operator.add]   # accumulate symptoms
    questions_asked: List[str]                      # track questions
    knowledge_result: Optional[str]                 # result from API
    advice: Optional[str]
    next_node: str

# ========== 3. NODE FUNCTIONS ==========
def symptom_collector(state: ClinicalState) -> ClinicalState:
    # If we have no symptoms yet, ask initial question
    if not state["symptoms"]:
        question = "What symptoms are you experiencing? Please describe them."
    else:
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a medical assistant. Based on the symptoms reported so far: {symptoms}. "
                       "Ask a relevant follow-up question to gather more details (e.g., duration, severity, location). "
                       "If you have enough information, respond with 'ENOUGH_INFO'."),
            ("human", "Generate a question.")
        ])
        chain = prompt | llm
        question = chain.invoke({"symptoms": ", ".join(state["symptoms"])}).content
    
    # Simulate user response – in a real app you'd capture input from the user.
    # For demo we append a new symptom each time.
    simulated_response = "I have a headache and fever."   # simple simulation
    state["symptoms"].append(simulated_response)
    state["questions_asked"].append(question)
    
    # Decision: after two symptoms, go to knowledge API
    if len(state["symptoms"]) >= 2:
        state["next_node"] = "call_knowledge_api"
    else:
        state["next_node"] = "symptom_collector"
    return state

def call_knowledge_api(state: ClinicalState) -> ClinicalState:
    symptoms = " ".join(state["symptoms"]).lower()
    # Simulate calling a real medical knowledge API
    if "headache" in symptoms:
        result = "Possible causes: tension headache, migraine, dehydration. Recommend rest and hydration."
    elif "fever" in symptoms:
        result = "Fever may indicate infection. Monitor temperature; if above 103°F or persists, seek medical attention."
    else:
        result = "Consult a healthcare provider for proper diagnosis."
    state["knowledge_result"] = result
    state["next_node"] = "generate_advice"
    return state

def generate_advice(state: ClinicalState) -> ClinicalState:
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Based on the symptoms: {symptoms} and the following medical knowledge: {knowledge}, "
                   "provide clear, empathetic advice to the patient. Include when to see a doctor."),
        ("human", "Generate advice.")
    ])
    chain = prompt | llm
    advice = chain.invoke({
        "symptoms": ", ".join(state["symptoms"]),
        "knowledge": state["knowledge_result"]
    }).content
    state["advice"] = advice
    state["next_node"] = "end"
    return state

# ========== 4. BUILD GRAPH ==========
graph = StateGraph(ClinicalState)

graph.add_node("symptom_collector", symptom_collector)
graph.add_node("call_knowledge_api", call_knowledge_api)
graph.add_node("generate_advice", generate_advice)

graph.set_entry_point("symptom_collector")

graph.add_conditional_edges(
    "symptom_collector",
    lambda state: state["next_node"],
    {
        "symptom_collector": "symptom_collector",
        "call_knowledge_api": "call_knowledge_api"
    }
)

graph.add_edge("call_knowledge_api", "generate_advice")
graph.add_edge("generate_advice", END)

app = graph.compile()

# ========== 5. RUN THE WORKFLOW ==========
def run_clinical_assistant():
    initial_state = {
        "symptoms": [],
        "questions_asked": [],
        "knowledge_result": None,
        "advice": None,
        "next_node": "symptom_collector"
    }
    result = app.invoke(initial_state)
    print("\n" + "="*50)
    print("CLINICAL ASSISTANT OUTPUT")
    print("="*50)
    print("Symptoms collected:", result["symptoms"])
    print("Questions asked:", result["questions_asked"])
    print("Knowledge API result:", result["knowledge_result"])
    print("\nAdvice:\n", result["advice"])
    print("="*50)

if __name__ == "__main__":
    run_clinical_assistant()