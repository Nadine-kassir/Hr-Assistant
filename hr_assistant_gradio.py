import os
from dotenv import load_dotenv
import gradio as gr 
from langchain_groq import ChatGroq 
from langchain_core.tools import tool
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Mock databases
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
    "E11111": {
        "name": "Alex Johnson",
        "department": "Data Science",
        "role": "Data Scientist",
        "email": "alex@company.com"
    }
}

LEAVE_BALANCES = {
    "E12345": {"total_days": 20, "used_days": 8, "remaining_days": 12},
    "E67890": {"total_days": 20, "used_days": 15, "remaining_days": 5},
    "E11111": {"total_days": 25, "used_days": 10, "remaining_days": 15}
}

# Tool functions
@tool
def get_employee_details(employee_id: str) -> dict:
    """
    Retrieves employee details from the database.
    Use this when the user asks about employee information, details, or profile.
    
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
    Use this when the user asks about leave, vacation days, or time off.
    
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
    Use this when the user asks for interview questions for hiring.
    
    Args:
        job_role: The job title (e.g., "Data Scientist", "Software Engineer")
    
    Returns:
        Dictionary with list of interview questions
    """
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
        "Senior Software Engineer": [
            "What is Object-Oriented Programming?",
            "Explain the difference between REST and GraphQL.",
            "How do you optimize database queries?",
            "Describe your experience with system design."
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
    Creates an HR assistant agent with tool-calling capabilities using Groq.
    """
    # Initialize Groq LLM
    llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    groq_api_key=os.getenv("GROQ_API_KEY")
   )
    
    # List of tools
    tools = [
        get_employee_details,
        check_leave_balance,
        generate_interview_questions
    ]
    
    # Create prompt template for ReAct agent
    
    template = """You are a helpful HR assistant for a company. 
You help employees with their HR-related questions.

Important guidelines:
- If a user asks about THEIR information (leave balance, details), assume they are employee E12345 unless they specify otherwise.
- Be friendly and professional.
- Use the available tools ONLY when you need to fetch data from the database (employee details, leave balances, interview questions).
- For general questions, explanations, or questions that start with "Can you", "Could you", "Would you", simply answer directly WITHOUT using tools.
- If the user asks "Can you explain X?" treat it the same as "Explain X" and answer directly.
- If you don't have access to certain information in the database, politely let the user know.

Available employees in the system:
- E12345: John Doe (Senior Software Engineer)
- E67890: Jane Smith (Marketing Manager)  
- E11111: Alex Johnson (Data Scientist)

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

IMPORTANT: If the question doesn't require a tool (like general explanations, greetings, or capability questions), skip the Action/Observation steps and go directly to the Final Answer.

Begin!

Question: {input}
Thought: {agent_scratchpad}"""

    prompt = PromptTemplate.from_template(template)
    
    # Create the ReAct agent
    agent = create_react_agent(llm, tools, prompt)
    
    # Create agent executor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        handle_parsing_errors=True,
        max_iterations=5
    )
    
    return agent_executor

# Create the agent once at startup
print("🤖 Initializing HR Assistant Agent...")
agent = create_hr_agent()
print("✅ Agent ready!")

def chat_with_agent(message, history):
    """
    Chat function for Gradio interface.
    
    Args:
        message: The user's message
        history: List of [user_msg, bot_msg] pairs
    
    Returns:
        Updated history with new message pair
    """
    try:
        # Invoke the agent
        response = agent.invoke({"input": message})
        bot_message = response['output']
        
        # Append the new conversation to history
        history.append([message, bot_message])
        return history
    
    except Exception as e:
        error_msg = f"❌ Sorry, I encountered an error: {str(e)}"
        history.append([message, error_msg])
        return history

# Create Gradio Interface
with gr.Blocks(title="HR Assistant", theme=gr.themes.Soft()) as demo:
    gr.Markdown(
        """
        # 🤖 AI-Powered HR Assistant
        
        Welcome! I can help you with:
        - 📋 Check leave balances
        - 👤 Retrieve employee details
        - 💼 Generate interview questions
        
        **Available Employees:** E12345 (John Doe), E67890 (Jane Smith), E11111 (Alex Johnson)
        """
    )
    
    chatbot = gr.Chatbot(
        height=500,
        placeholder="<strong>HR Assistant</strong><br>Ask me anything about HR!",
        show_label=False
    )
    
    with gr.Row():
        msg = gr.Textbox(
            placeholder="Type your question here... (e.g., 'What is my leave balance?')",
            show_label=False,
            scale=4
        )
        submit = gr.Button("Send", variant="primary", scale=1)
    
    with gr.Row():
        clear = gr.Button("🗑️ Clear Chat")
    
    gr.Examples(
        examples=[
            "What is my leave balance?",
            "Can you get details for employee E67890?",
            "Generate interview questions for a Data Scientist",
            "What are Jane Smith's contact details?",
        ],
        inputs=msg,
        label="💡 Try these examples:"
    )
    
    # Helper function to handle message submission
    def submit_message(message, history):
        """Clears input and updates chat"""
        if not message.strip():
            return "", history
        return "", chat_with_agent(message, history)
    
    # Event handlers
    msg.submit(submit_message, [msg, chatbot], [msg, chatbot])
    submit.click(submit_message, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: [], None, chatbot, queue=False)
    
    gr.Markdown(
        """
        ---
        **Note:** This is a demo HR assistant. Employee data is mocked for demonstration purposes.
        """
    )

if __name__ == "__main__":
    print("\n" + "="*60)
    print("🚀 Starting HR Assistant Chat Interface...")
    print("="*60)
    demo.launch(
        server_name="0.0.0.0",
        server_port=7861,
        share=False
    )