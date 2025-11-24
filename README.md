# 🤖 AI-Powered HR Assistant

An intelligent HR chatbot built with LangChain and Groq AI that helps employees with HR queries through natural language conversations.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-0.3+-green.svg)


## ✨ Features

- 💬 Natural language chat interface
- 📊 Check employee leave balances
- 👤 Retrieve employee information
- 💼 Generate role-specific interview questions
- ⚡ Powered by Groq's fast LLM inference

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API key (free at [console.groq.com](https://console.groq.com))

### Installation

```bash
# Clone the repository
git clone https://github.com/Nadine-kassir/hr-assistant.git
cd hr-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file with your Groq API key
echo "GROQ_API_KEY=your_groq_api_key_here" > .env
```

### Run the Application

```bash
python hr_assistant_gradio.py
```

Open your browser to: `http://127.0.0.1:7861`

## 📁 Project Structure

```
├── hr_assistant_gradio.py    # Main application (Groq + Gradio UI) ✅ USE THIS
├── archive/
│   ├── hr_assistant.py       # Deprecated (Google Gemini version)
│   └── test_api.py           # Model testing script (used during development)
├── requirements.txt          # Python dependencies
├── .env                      # API keys (not in repo)
└── README.md                 # This file
```

## ℹ️ About the Archive

The `/archive` folder contains files from the development process, kept for reference and learning purposes.

### 📦 Archived Files:

**1. `hr_assistant.py` - Google Gemini Implementation**
- Earlier version using Google Generative AI (Gemini)
- Encountered API compatibility issues with LangChain
- Package version conflicts and model availability problems
- Kept to document the problem-solving process

**2. `test_api.py` - Model Testing Script**
- Used during development to test different LLM models
- Helped identify compatibility issues with various providers
- Tested models: gemini-pro, gemini-1.5-flash, llama variations
- Useful for understanding the debugging process

### Why We Keep These Files:

- 📚 **Documents the development journey** - Shows real problem-solving
- 🎓 **Educational value** - Helps others facing similar challenges  
- 🔍 **Debugging reference** - Shows what didn't work and why
- 💡 **Learning tool** - Demonstrates trying multiple approaches

### Lesson Learned:

Not all LLM APIs integrate seamlessly with all frameworks. Testing compatibility early, having backup options, and documenting failures is crucial for successful development.

## 💡 Usage Examples

```
"What is my leave balance?"
"Can you get details for employee E67890?"
"Generate interview questions for a Data Scientist"
```

## 🛠️ Technologies

### Main Application
- **LangChain** - LLM framework & agent orchestration
- **Groq AI** - Fast LLM inference (Llama 3.3-70B)
- **Gradio** - Modern web UI for chat interface
- **ReAct Pattern** - Reasoning + Acting agent architecture

### Testing Version
- **Google Generative AI** - Gemini model
- **LangChain** - Agent framework
- **ChatPromptTemplate** - Message-based prompting

## 🔧 Configuration

**Change port:**
```python
server_port=7861  # In hr_assistant_gradio.py
```

**Enable public sharing:**
```python
share=True  # Creates public gradio.app link
```

**Switch LLM model:**
```python
model="llama-3.3-70b-versatile"  # Other options: llama-3.1-8b-instant, mixtral-8x7b-32768
```

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port already in use | Change `server_port` in code |
| API key not found | Check `.env` file exists with `GROQ_API_KEY` |
| Module not found | Run `pip install -r requirements.txt` |
| Agent timeout | Increase `max_iterations` in code |

> 💡 **Note:** If you're looking at the archived Gemini version, please use `hr_assistant_gradio.py` instead. The archived version has known compatibility issues.

## 🚀 Future Enhancements

- [ ] User authentication
- [ ] Real database integration
- [ ] Chat history persistence
- [ ] Mobile app
- [ ] Deployment to cloud
