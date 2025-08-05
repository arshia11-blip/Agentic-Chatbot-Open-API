# LangGraph AI Agent Chatbot

LangGraph AI Agent is a full-stack chatbot application that allows users to interact with advanced language models (LLMs) from Groq and OpenAI, with optional web search capabilities powered by Tavily. The project features a FastAPI backend and a Streamlit frontend for a seamless chat experience.

## Features

- **Multi-provider LLM support:** Choose between Groq and OpenAI models.
- **Web search integration:** Enhance responses with real-time web search using Tavily.
- **Customizable system prompt:** Define the chatbot's persona and behavior.
- **Modern UI:** Built with Streamlit for easy interaction.

## Tech Stack & Libraries

- [FastAPI](https://fastapi.tiangolo.com/) – Backend API framework
- [Streamlit](https://streamlit.io/) – Frontend UI
- [langchain-groq](https://pypi.org/project/langchain-groq/) – Groq LLM integration
- [langchain-openai](https://pypi.org/project/langchain-openai/) – OpenAI LLM integration
- [langchain-tavily](https://pypi.org/project/langchain-tavily/) – Tavily web search tool
- [langchain-community](https://pypi.org/project/langchain-community/) – Community tools for LangChain
- [langgraph](https://pypi.org/project/langgraph/) – Agent orchestration
- [pydantic](https://docs.pydantic.dev/) – Data validation
- [uvicorn](https://www.uvicorn.org/) – ASGI server
- [python-dotenv](https://pypi.org/project/python-dotenv/) – Environment variable management

## Project Structure

```
.
├── aiagent.py         # AI agent logic and LLM integration
├── backend.py         # FastAPI backend server
├── frontend.py        # Streamlit frontend app
├── .env               # API keys (not to be shared publicly)
├── Pipfile            # Python dependencies
├── Pipfile.lock
└── __pycache__/
```

## Setup Instructions

### 1. Clone the Repository

```sh
git clone <your-repo-url>
cd agentic_chatbot_open_api
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root with your API keys:

```
GROQ_API_KEY=your-groq-api-key
TAVILY_API_KEY=your-tavily-api-key
OPENAI_API_KEY=your-openai-api-key
```

### 3. Install Dependencies

It's recommended to use [pipenv](https://pipenv.pypa.io/en/latest/):

```sh
pip install pipenv
pipenv install
```

Or, using pip:

```sh
pip install -r requirements.txt
```

### 4. Run the Backend Server

```sh
pipenv run python backend.py
```

The FastAPI server will start at `http://127.0.0.1:9999`.

### 5. Run the Frontend

In a new terminal:

```sh
pipenv run streamlit run frontend.py
```

The Streamlit app will open in your browser.

## Usage

- Define your AI agent's persona in the "Define your AI Agent" box.
- Select the model provider and model.
- Optionally enable web search.
- Enter your query and click "Ask Agent!" to get a response.

## Notes

- Ensure your API keys are valid and have sufficient quota.
- The backend and frontend must be running simultaneously.
- Only the models listed in `ALLOWED_MODELS_NAMES` in [backend.py](backend.py) are supported.

## License

This project is for educational and research purposes.

---

**Developed using FastAPI,