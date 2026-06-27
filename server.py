from mcp.server.fastmcp import FastMCP
from db import init_db, get_connection
from dotenv import load_dotenv
import sqlite3
import httpx
import os

load_dotenv()

init_db()

mcp = FastMCP("Mental Health Journal")

@mcp.tool()
def log_journal_entry(date: str, text: str, mood_score: int) -> str:
    """Log a journal entry with date, text and mood score (1-10)"""
    
    if not 1 <= mood_score <= 10:
        return "Mood score must be between 1 and 10"
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO journal_entries (date, text, mood_score)
        VALUES (?, ?, ?)
    """, (date, text, mood_score))
    
    conn.commit()
    conn.close()
    
    return f"Journal entry logged for {date} with mood score {mood_score}/10"

@mcp.tool()
def detect_cognitive_distortions(entry_text: str) -> str:
    """Analyze journal entry text and detect cognitive distortions using AI"""
    
    api_key = os.getenv("NVIDIA_API_KEY")
    
    prompt = f"""You are a cognitive behavioral therapy expert. Analyze this journal entry and detect any cognitive distortions present.
    Journal entry: {entry_text}
    
    List the cognitive distortions found (e.g. catastrophizing, all-or-nothing thinking, mind reading, overgeneralization etc.) and briefly explain why. Be concise and empathetic."""

    response = httpx.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "meta/llama-4-maverick-17b-128e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 300
        }
    )
    
    result = response.json()["choices"][0]["message"]["content"]
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE journal_entries SET distortions = ?
        WHERE id = (SELECT MAX(id) FROM journal_entries)
    """, (result,))
    conn.commit()
    conn.close()
    
    return result

@mcp.tool()
def analyze_mood_trends(start_date: str, end_date: str) -> str:
    """Analyze mood trends between two dates (YYYY-MM-DD format)"""
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT date, mood_score, text
        FROM journal_entries
        WHERE date BETWEEN ? AND ?
        ORDER BY date ASC
    """, (start_date, end_date))
    
    entries = cursor.fetchall()
    conn.close()
    
    if not entries:
        return f"No entries found between {start_date} and {end_date}"
    
    scores = [e["mood_score"] for e in entries]
    avg_mood = sum(scores) / len(scores)
    highest = max(scores)
    lowest = min(scores)
    
    summary = f"Mood Analysis ({start_date} to {end_date}):\n"
    summary += f"- Total entries: {len(entries)}\n"
    summary += f"- Average mood: {avg_mood:.1f}/10\n"
    summary += f"- Highest mood: {highest}/10\n"
    summary += f"- Lowest mood: {lowest}/10\n\n"
    summary += "Daily breakdown:\n"
    
    for e in entries:
        summary += f"  {e['date']}: {e['mood_score']}/10\n"
    
    return summary

@mcp.tool()
def get_stress_triggers(start_date: str, end_date: str) -> str:
    """Identify stress triggers from low mood journal entries between two dates"""
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT date, text, mood_score
        FROM journal_entries
        WHERE date BETWEEN ? AND ?
        AND mood_score <= 4
        ORDER BY mood_score ASC
    """, (start_date, end_date))
    
    entries = cursor.fetchall()
    conn.close()
    
    if not entries:
        return f"No low mood entries found between {start_date} and {end_date}"
    
    combined_text = "\n".join([f"Date: {e['date']} (mood {e['mood_score']}/10): {e['text']}" for e in entries])
    
    api_key = os.getenv("NVIDIA_API_KEY")
    
    prompt = f"""You are a mental health expert. Based on these low mood journal entries, identify the common stress triggers and patterns.
    
    Entries:
    {combined_text}
    
    List the key stress triggers you notice and any patterns. Be concise and empathetic."""

    response = httpx.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "meta/llama-4-maverick-17b-128e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 300
        }
    )
    
    result = response.json()["choices"][0]["message"]["content"]
    return result

@mcp.tool()
def suggest_coping_strategy(entry_text: str) -> str:
    """Suggest personalized coping strategies based on journal entry"""
    
    api_key = os.getenv("NVIDIA_API_KEY")
    
    prompt = f"""You are a compassionate mental health coach. Based on this journal entry, suggest 3 practical and personalized coping strategies.
    
    Journal entry: {entry_text}
    
    Give 3 specific, actionable coping strategies. Be warm, concise and practical."""

    response = httpx.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "meta/llama-4-maverick-17b-128e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 300
        }
    )
    
    result = response.json()["choices"][0]["message"]["content"]
    return result

@mcp.tool()
def generate_weekly_report(week_start_date: str) -> str:
    """Generate a comprehensive weekly mental health report starting from a given date"""
    
    from datetime import datetime, timedelta
    week_end_date = (datetime.strptime(week_start_date, "%Y-%m-%d") + timedelta(days=6)).strftime("%Y-%m-%d")
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT date, text, mood_score, distortions
        FROM journal_entries
        WHERE date BETWEEN ? AND ?
        ORDER BY date ASC
    """, (week_start_date, week_end_date))
    
    entries = cursor.fetchall()
    conn.close()
    
    if not entries:
        return f"No entries found for week starting {week_start_date}"
    
    scores = [e["mood_score"] for e in entries]
    avg_mood = sum(scores) / len(scores)
    
    combined_text = "\n".join([f"Date: {e['date']} (mood {e['mood_score']}/10): {e['text']}" for e in entries])
    
    api_key = os.getenv("NVIDIA_API_KEY")
    
    prompt = f"""You are a mental health coach. Generate a warm, insightful weekly mental health report based on these journal entries.
    
    Entries:
    {combined_text}
    
    Average mood this week: {avg_mood:.1f}/10
    
    Include:
    1. Overall week summary
    2. Key emotional patterns noticed
    3. Progress and wins
    4. Areas to work on
    5. Encouragement for next week
    
    Be warm, concise and supportive."""

    response = httpx.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "meta/llama-4-maverick-17b-128e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 500
        }
    )
    
    result = response.json()["choices"][0]["message"]["content"]
    return result

@mcp.tool()
def set_intention(date: str, intention: str) -> str:
    """Set a daily intention for a given date"""
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO intentions (date, intention)
        VALUES (?, ?)
    """, (date, intention))
    
    conn.commit()
    conn.close()
    
    return f"Intention set for {date}: {intention}"

@mcp.tool()
def check_intention_reflection(date: str, reflection: str) -> str:
    """Reflect on how well you followed through on your intention for a given date"""
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT intention FROM intentions
        WHERE date = ?
        ORDER BY id DESC LIMIT 1
    """, (date,))
    
    row = cursor.fetchone()
    
    if not row:
        return f"No intention found for {date}"
    
    intention = row["intention"]
    
    cursor.execute("""
        UPDATE intentions SET reflection = ?
        WHERE date = ? AND id = (SELECT MAX(id) FROM intentions WHERE date = ?)
    """, (reflection, date, date))
    
    conn.commit()
    conn.close()
    
    api_key = os.getenv("NVIDIA_API_KEY")
    
    prompt = f"""You are a supportive life coach. A person set this intention: "{intention}"
    At the end of the day they reflected: "{reflection}"
    
    Give brief, warm feedback on their follow through and encourage them for tomorrow. Be concise."""

    response = httpx.post(
        "https://integrate.api.nvidia.com/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "meta/llama-4-maverick-17b-128e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "max_tokens": 200
        }
    )
    
    result = response.json()["choices"][0]["message"]["content"]
    return result

if __name__ == "__main__":
    mcp.run()

