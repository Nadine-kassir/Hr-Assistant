##import os
#from dotenv import load_dotenv
#from langchain.agents import create_agent 
#from langchain.tools import tool
#from langchain.agents import create_tool_calling_agent, AgentExecutor
#from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain.agents import AgentExecutor
from langchain import hub



# Load environment variables
load_dotenv()

# Mock database for employees
EMPLOYEE_DATABASE = {
    "E12345": {
        "name": "John Doe",
        "department": "Engineering",
        "role": "Senior Software Engineer",
        "email": "john.doe@company.com"
    },
    "E67890": {
        "name": "Jane Smith",
        "department": "Marketing",
        "role": "Marketing Manager",
        "email": "jane.smith@company.com"
    },
    "E11111": {  # Add your new employee here
        "name": "Alex Johnson",
        "department": "Data Science",
        "role": "Data Scientist",
        "email": "alex@company.com"
    }
}

# Mock leave balance data
LEAVE_BALANCES = {
    "E12345": {"total_days": 20, "used_days": 8, "remaining_days": 12},
    "E67890": {"total_days": 20, "used_days": 15, "remaining_days": 5},
    "E11111": {"total_days": 25, "used_days": 10, "remaining_days": 15}  # New employee leave balance
}

@tool
def get_employee_details(employee_id: str) -> dict:
    """
    Retrieves employee details from the database.
    
    Args:
        employee_id: The unique employee ID (e.g., "E12345")
    
    Returns:
        Dictionary with employee information or error message
    """
    employee = EMPLOYEE_DATABASE.get(employee_id)
    
    if employee:
        return {
            "success": True,
            "employee_id": employee_id,
            "data": employee
        }
    else:
        return {
            "success": False,
            "error": f"Employee {employee_id} not found in database"
        }
@tool
def check_leave_balance(employee_id: str) -> dict:
    """
    Checks the leave balance for an employee.
    
    Args:
        employee_id: The unique employee ID
    
    Returns:
        Dictionary with leave balance information
    """
    balance = LEAVE_BALANCES.get(employee_id)
    
    if balance:
        return {
            "success": True,
            "employee_id": employee_id,
            "data": balance
        }
    else:
        return {
            "success": False,
            "error": f"Leave balance not found for employee {employee_id}"
        }

@tool
def generate_interview_questions(job_role: str) -> dict:
    """
    Generates interview questions for a specific job role.
    
    Args:
        job_role: The job title (e.g., "Data Scientist")
    
    Returns:
        Dictionary with list of interview questions
    """
    # Mock interview questions database
    questions_db = {
        "Data Scientist": [
            "Explain the difference between supervised and unsupervised learning.",
            "What is overfitting and how do you prevent it?",
            "Describe a project where you used machine learning."
        ],
        "Software Engineer": [
            "What is Object-Oriented Programming?",
            "Explain the difference between REST and GraphQL.",
            "How do you optimize database queries?"
        ],
        "Marketing Manager": [
            "How do you measure the success of a marketing campaign?",
            "What's your experience with digital marketing tools?",
            "Describe a successful campaign you've managed."
        ]
    }
    
    questions = questions_db.get(job_role)
    
    if questions:
        return {
            "success": True,
            "job_role": job_role,
            "data": {"questions": questions}
        }
    else:
        return {
            "success": False,
            "error": f"No interview questions available for role: {job_role}"
        }
    
def create_hr_agent():
    """
    Creates an HR assistant with tool-calling capabilities.
    """
    from langchain.agents import create_structured_chat_agent, AgentExecutor
    from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
    
    # Initialize Gemini LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-pro",
        temperature=0,
        google_api_key=os.getenv("GOOGLE_API_KEY")
    )
    
    # Tools list
    tools = [
        get_employee_details,
        check_leave_balance,
        generate_interview_questions
    ]
    
    # Create prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are a helpful HR assistant. 
        If a user asks about THEIR information, assume they are employee E12345.
        Use the tools to fetch accurate information."""),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])
    
    # Create agent
    agent = create_structured_chat_agent(llm, tools, prompt)
    
    # Create executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors=True
    )
    
    return agent_executor




 ## Test cases   
if __name__ == "__main__":
    print("🤖 Creating HR Assistant Agent...")
    agent = create_hr_agent()
    
    print("\n" + "="*60)
    print("HR ASSISTANT IS READY!")
    print("="*60)
    
    # Test conversations
    test_queries = [
        "What is my leave balance?",
        "Can you get details for employee E67890?",
        "Generate interview questions for a Data Scientist",
        "What is the company policy on remote work?"
    ]
    
    for query in test_queries:
        print(f"\n👤 User: {query}")
        print("-" * 60)
        
        try:
            response = agent.invoke({"input": query})
            print(f"🤖 Assistant: {response['output']}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("=" * 60)