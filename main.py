import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_groq import ChatGroq

# Import your tools array directly
from tools import all_tools

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES (.env)
# ==========================================
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    raise ValueError("CRITICAL ERROR: GROQ_API_KEY not found. Please check your .env configuration.")

# ==========================================
# 2. INITIALIZE MODEL & BIND TOOLS
# ==========================================
llm = ChatGroq(
    model="llama-3.1-8b-instant", 
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# Explicitly bind the tool specifications to the model instance
llm_with_tools = llm.bind_tools(all_tools)

# Map tools by name for easy programmatic calling
tools_by_name = {tool.name: tool for tool in all_tools}

# ==========================================
# 3. DEFINE MODERN EXECUTION LOOP (Simulating Verbose Agent)
# ==========================================
def run_agent(user_input: str):
    """
    Simulates the AgentExecutor tool execution loop natively.
    Maintains verbose logging to meet assignment requirements.
    """
    messages = [
        ("system", (
            "You are an intelligent College Assistant AI. Your job is to answer student queries "
            "accurately by executing the relevant tools. When a query contains multiple requests, "
            "call all appropriate tools sequentially and provide a clean, consolidated summary response. "
            "Always state monetary values clearly with currency markers."
        )),
        ("human", user_input)
    ]
    
    print("\x1b[1;34m> Entering new AgentExecutor chain...\x1b[0m")
    
    # First turn: Send input to model to see if it wants to call tools
    ai_msg = llm_with_tools.invoke(messages)
    messages.append(ai_msg)
    
    # Loop as long as the model wants to call tools (handles single and multi-tool scenarios)
    while ai_msg.tool_calls:
        for tool_call in ai_msg.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            
            print(f"\x1b[1;32m[Agent Decision]\x1b[0m: Model invoked tool \x1b[1;36m'{tool_name}'\x1b[0m with arguments: {tool_args}")
            
            # Execute the specified tool matching the signature name
            tool_instance = tools_by_name[tool_name]
            tool_output = tool_instance.invoke(tool_args)
            
            print(f"\x1b[1;33m[Tool Output]\x1b[0m: {tool_output}")
            
            # Feed the output back into the message history context
            messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))
        
        # Ask model again with the new tool results injected
        ai_msg = llm_with_tools.invoke(messages)
        messages.append(ai_msg)
        
    print("\x1b[1;34m> Finished chain.\x1b[0m")
    return ai_msg.content


# ==========================================
# 4. AUTOMATED TEST SUITE EXECUTION
# ==========================================
if __name__ == "__main__":
    test_queries = [
        "I attended 72 classes out of 90. Am I eligible for exams?",
        "My marks are 95, 90, 88, 91 and 87. What is my grade?",
        "My course fee is 50000 and I have paid 35000. How much fee is pending?",
        "I returned a library book 8 days late. What is the fine amount?",
        "Hostel fee is 6000 per month and I stayed for 5 months. Calculate my hostel fee.",
        ("I attended 80 classes out of 100. My marks are 90, 85, 88, 92 and 95. "
         "My course fee is 60000 and I paid 45000. Provide: 1. Attendance Status, "
         "2. Grade, 3. Pending Fee."),
        "Can you look up the details for student ID 23BCE1468?"
    ]

    print("\n--- STARTING COLLEGE ASSISTANT AGENT TESTING (VIA GROQ) ---\n")
    
    for idx, query in enumerate(test_queries, 1):
        print(f"\n" + "="*50)
        print(f"RUNNING TEST CASE {idx}")
        print(f"User Request: {query}")
        print("="*50 + "\n")
        
        try:
            final_answer = run_agent(query)
            print(f"\n[Final Agent Answer]:\n{final_answer}\n")
        except Exception as e:
            print(f"\nAn execution exception occurred: {e}\n")