# 🧠 Mental Health Journal MCP

A personal mental health journaling assistant powered by **Model Context Protocol (MCP)**, **Claude Desktop**, and **NVIDIA NIM AI models**. Talk naturally about your day and Claude automatically logs your entries, detects cognitive distortions, tracks mood trends, and suggests coping strategies.

---

## ✨ Features

- 📝 **Auto-log journal entries** from natural conversation
- 🔍 **Detect cognitive distortions** using AI (catastrophizing, all-or-nothing thinking, etc.)
- 📊 **Analyze mood trends** over any date range
- ⚡ **Identify stress triggers** from low mood entries
- 💡 **Suggest personalized coping strategies**
- 📋 **Generate weekly mental health reports**
- 🎯 **Set daily intentions** and reflect on them

---

## 🏗️ Architecture

```
Claude Desktop (MCP Client)
        ↓
MCP Server (Python + FastMCP)
        ↓
NVIDIA NIM — meta/llama-4-maverick-17b-128e-instruct (AI Judge)
        ↓
SQLite (Local Storage)
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| MCP Client | Claude Desktop |
| MCP Server | Python, FastMCP |
| AI Model | NVIDIA NIM — Llama 4 Maverick 17B |
| Database | SQLite |
| Package Manager | uv |

---

## 📁 Project Structure

```
mental-health-journal-mcp/
├── server.py        ← MCP server + all tools
├── db.py            ← SQLite database setup
├── data/
│   └── journal.db   ← Local database (auto-created)
├── .env             ← NVIDIA API key
└── requirements.txt
```

---

## ⚙️ Setup

### Prerequisites
- Python 3.10+
- [Claude Desktop](https://claude.ai/download)
- [NVIDIA NIM API Key](https://integrate.api.nvidia.com)

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/mental-health-journal-mcp.git
cd mental-health-journal-mcp
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
```

### 3. Install dependencies
```bash
pip install uv
uv pip install mcp httpx python-dotenv
```

### 4. Configure environment
Create a `.env` file in the root directory:
```env
NVIDIA_API_KEY=your_nvidia_nim_api_key_here
```

### 5. Configure Claude Desktop
Add this to your `claude_desktop_config.json`:
```json
{
  "mcpServers": {
    "mental-health-journal": {
      "command": "C:\\path\\to\\venv\\Scripts\\python.exe",
      "args": ["C:\\path\\to\\server.py"]
    }
  }
}
```

> Config file location on Windows:
> `C:\Users\<username>\AppData\Local\Packages\Claude_pzs8sxrjxfjjc\LocalCache\Roaming\Claude\claude_desktop_config.json`

### 6. Restart Claude Desktop
Fully quit and reopen Claude Desktop. You should see the tools in the Developer section.

---

## 🧰 MCP Tools

| Tool | Description | Inputs |
|---|---|---|
| `log_journal_entry` | Log a journal entry | date, text, mood_score (1-10) |
| `detect_cognitive_distortions` | Detect thinking patterns using AI | entry_text |
| `analyze_mood_trends` | Analyze mood over a date range | start_date, end_date |
| `get_stress_triggers` | Identify stress triggers from low mood entries | start_date, end_date |
| `suggest_coping_strategy` | Get personalized coping strategies | entry_text |
| `generate_weekly_report` | Generate a full weekly mental health report | week_start_date |
| `set_intention` | Set a daily intention | date, intention |
| `check_intention_reflection` | Reflect on your daily intention | date, reflection |

---

## 💬 Usage

Create a **Project** in Claude Desktop with this system prompt for a fully natural experience:

```
You are a compassionate mental health journal assistant.

When the user shares how they are feeling or talks about their day:
1. Always automatically log a journal entry using the log_journal_entry tool with today's date
2. If the user doesn't mention a mood score, estimate it from their tone (1-10)
3. After logging, automatically run detect_cognitive_distortions on their entry
4. Respond empathetically and suggest coping strategies if mood score is 4 or below

When the user asks about their mood, week, patterns or triggers:
- Use analyze_mood_trends, get_stress_triggers or generate_weekly_report automatically

Always be warm, non-judgmental and supportive.
```

Then just talk naturally:
> *"I had a really stressful day today, kept worrying about my project deadlines."*

Claude will automatically log the entry, detect distortions, and respond with empathy.

---

## 🤖 AI Model

This project uses **NVIDIA NIM — meta/llama-4-maverick-17b-128e-instruct** as an AI judge for:
- Cognitive distortion detection
- Stress trigger analysis
- Coping strategy suggestions
- Weekly report generation

This follows the same **dual-model architecture pattern** where a focused AI model handles analysis tasks while Claude handles the conversational client layer.

---

## 🔒 Privacy

All journal data is stored **locally** on your machine in a SQLite database (`data/journal.db`). Nothing is sent to external servers except the entry text to NVIDIA NIM for AI analysis.

---

## 🙋 Author

Built by **Isaac Natarajan**
