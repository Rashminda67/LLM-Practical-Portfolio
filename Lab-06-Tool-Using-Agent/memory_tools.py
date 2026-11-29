import sqlite3
import re
from pathlib import Path
from langchain_core.tools import tool
DB = Path(__file__).resolve().parent / 'student_memory.db'

def connect():
    con = sqlite3.connect(DB)
    con.execute('CREATE TABLE IF NOT EXISTS memories (key TEXT PRIMARY KEY, value TEXT NOT NULL)')
    return con

def save_explicit_memory(text):
    # Save only explicitly stated sample profile facts, not arbitrary messages.
    patterns = {'name': r'^my name is (.+?)[.!]?$', 'degree': r'^i am studying (.+?)[.!]?$', 'preference': r'^my favourite subject is (.+?)[.!]?$'}
    for key, pattern in patterns.items():
        match = re.fullmatch(pattern, text.strip(), re.I)
        if match:
            value = match.group(1).strip()
            if input(f'Save {key}: {value!r} to SQLite? [y/N]: ').strip().lower() == 'y':
                with connect() as con:
                    con.execute('INSERT INTO memories(key,value) VALUES(?,?) ON CONFLICT(key) DO UPDATE SET value=excluded.value', (key, value))
                print('[MEMORY SAVED]', key)
            break

@tool
def search_student_memory(query: str) -> str:
    """Retrieve stored student profile facts such as name, degree or favourite subject."""
    with connect() as con:
        rows = con.execute('SELECT key,value FROM memories ORDER BY key').fetchall()
    terms = query.lower()
    matched = [(k,v) for k,v in rows if k in terms or v.lower() in terms or (k == 'degree' and 'stud' in terms) or (k == 'preference' and 'subject' in terms)]
    return '\n'.join(f'{k}: {v}' for k,v in (matched or rows)) or 'No stored student information.'
