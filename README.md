# ResearchMind 🔬
### An Advanced Multi-Agent AI Research System

ResearchMind is an automated, multi-agent AI research assistant that orchestrates a pipeline of specialized agents and chains to research, read, write, and critique comprehensive reports on any given topic. Powered by **LangChain**, **Groq (Llama 3.1)**, and **Tavily**, the system features a premium, responsive **Streamlit** user interface and an interactive command-line interface.

---

## 🏗️ Architecture & Workflow

The system is structured as a pipeline where each agent/chain performs a specific task and feeds its output into the next stage:

```mermaid
graph TD
    Topic[User Research Topic] --> SearchAgent[1. Search Agent]
    SearchAgent -->|Tavily Web Search| SearchResults[Search Snippets & URLs]
    SearchResults --> ReaderAgent[2. Reader Agent]
    ReaderAgent -->|Scrapes Top URL| DeepContent[Cleaned Web Page Content]
    SearchResults & DeepContent --> WriterChain[3. Writer Chain]
    WriterChain -->|Llama-3.1-8b-instant| DraftReport[Structured Research Report]
    DraftReport --> CriticChain[4. Critic Chain]
    CriticChain -->|Evaluation & Grading| ScoreFeedback[Score & Critic Feedback]
    DraftReport & ScoreFeedback --> UI[Interactive Dashboard / Terminal Output]
```

---

## 🌟 Key Features

- **Collaborative Agentic Design**: Combines LangChain-based tools-enabled agents with custom LLM chains to emulate a real-world research team workflow.
- **Deep Web Harvesting**: Integrates **Tavily API** for initial search query execution and **BeautifulSoup** for precise, tag-cleaned, deep webpage extraction.
- **Automated Report Generation**: Synthesizes structured markdown reports containing an introduction, key findings, conclusions, and a reference list of cited sources.
- **Rigorous Evaluation**: Employs a dedicated Critic Chain that scores the report out of 10 and provides specific strengths, weaknesses, and a final verdict.
- **Premium Web Dashboard**: A bespoke Streamlit UI featuring glassmorphism elements, custom typography (`Syne` and `DM Sans`), real-time agent status indicators, and downloadable reports.
- **CLI Mode**: A direct terminal-based pipeline entry point for quick execution and console-based output tracking.

---

## 📂 Project Structure

```
├── .env                  # Environment secrets (API Keys)
├── .gitignore            # Git exclusion file
├── README.md             # Project documentation (this file)
├── requirements.txt      # Python dependencies
├── pyproject.toml        # UV-specific packaging configuration
├── agents.py             # Agent definitions, prompts, and LangChain setup
├── tools.py              # Web search and scraping tools
├── pipeline.py           # CLI-based execution orchestrator
└── app.py                # Streamlit UI dashboard
```

- **`agents.py`**: Initializes the Groq Llama 3.1 LLM, defines the web search and reader agents, and builds the writer and critic chains.
- **`tools.py`**: Implements `@tool` helper functions: `web_search` (Tavily search client) and `scrape_url` (requests + BeautifulSoup cleaner).
- **`pipeline.py`**: Orchestrates sequential step execution for command-line users.
- **`app.py`**: Hosts the interactive UI with state-based step execution and a custom dark theme.

---

## 🛠️ Prerequisites & Setup

### 1. Requirements
* Python **3.10+** (or modern versions supported by UV)
* A Groq API Key (get one from [Groq Console](https://console.groq.com/))
* A Tavily API Key (get one from [Tavily AI](https://tavily.com/))

### 2. Installation
Clone the repository and navigate to the project folder. Install the dependencies using `pip` or your favorite package manager:

```bash
# Using standard pip
pip install -r requirements.txt

# Or using uv (recommended for speed)
uv pip install -r requirements.txt
```

### 3. Environment Configuration
Create a `.env` file in the root directory:

```env
GROQ_API_KEY="your-groq-api-key-here"
TAVILY_API_KEY="your-tavily-api-key-here"
```

---

## 🚀 Running the Application

### Option A: Streamlit UI Dashboard (Recommended)
Launch the premium web application using:

```bash
streamlit run app.py
```
*Once running, navigate to the local URL (usually `http://localhost:8501`). Enter a topic (e.g., "Quantum Computing Breakthroughs in 2026") and watch the agents execute the pipeline live!*

### Option B: Command Line Interface (CLI)
Run the pipeline directly in your terminal:

```bash
python pipeline.py
```
*You will be prompted to enter a topic. The pipeline will output the step-by-step progress and print the final report and critic evaluation directly to your console.*

---

## 🔍 Deep Dive: The Multi-Agent Pipeline

### 🤖 1. Search Agent
* **Role**: Information Gatherer
* **Tool**: `web_search` (Tavily)
* **Goal**: Queries the web for recent and highly relevant snippets on the research topic, returning Title, URL, and a text snippet.

### 📄 2. Reader Agent
* **Role**: Deep Analyst
* **Tool**: `scrape_url` (Requests + BeautifulSoup)
* **Goal**: Analyzes the search results, determines which URL holds the most promising data, fetches the raw HTML, strips boilerplate elements (scripts, styles, navigation, footers), and returns the core text.

### ✍️ 3. Writer Chain
* **Role**: Technical Report Drafter
* **Goal**: Consolidates raw search results and deep-scraped content into a publication-grade markdown document structured with an Introduction, Key Findings (min. 3 points), Conclusion, and Sources.

### 🧐 4. Critic Chain
* **Role**: Quality Assurance & Editor
* **Goal**: Analyzes the generated report against rigorous research standards, returning:
  * A numeric rating (e.g., `8/10`)
  * Identified strengths
  * Areas for improvement
  * A concise, one-line verdict
