import ast
import operator
import platform
import subprocess
import time
from datetime import datetime
from pathlib import Path
import psutil
from langchain_core.tools import tool

BASE = Path(__file__).resolve().parent
WORKSPACE = BASE / 'workspace'
WORKSPACE.mkdir(exist_ok=True)
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}

def evaluate_expression(expression):
    expression = expression.replace('×', '*').replace('÷', '/')
    if len(expression) > 100 or not expression.strip() or any(c not in '0123456789+-*/(). ' for c in expression):
        raise ValueError('Use a short arithmetic expression only.')
    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand)
            return -value if isinstance(node.op, ast.USub) else value
        raise ValueError('Unsupported arithmetic operation.')
    return visit(ast.parse(expression.strip(), mode='eval').body)

@tool
def open_calculator(expression: str) -> str:
    """Calculate a mathematical expression and demonstrate it in Windows Calculator."""
    import pyautogui
    import pygetwindow as gw
    expression = expression.replace('×', '*').replace('÷', '/').strip()
    answer = evaluate_expression(expression)
    subprocess.Popen(['calc.exe'])
    for _ in range(20):
        windows = gw.getWindowsWithTitle('Calculator')
        if windows:
            break
        time.sleep(0.5)
    else:
        return f'Computed result: {answer}. Calculator window not found.'
    try:
        window = windows[0]
        window.restore()
        window.activate()
        time.sleep(1)
        # Standard mode supports simple arithmetic; Python handles precedence.
        pyautogui.press('esc')
        pyautogui.write(expression, interval=0.15)
        pyautogui.press('enter')
        return f'Computed result: {answer}. Expression entered into Calculator; GUI display not read back.'
    except Exception as e:
        return f'Computed result: {answer}. GUI automation failed: {e}'

@tool
def get_date_time() -> str:
    """Return the current computer date, time and timezone offset."""
    return datetime.now().astimezone().isoformat(timespec='seconds')

@tool
def open_notepad(text: str) -> str:
    """Open Notepad with the user-provided text after local confirmation."""
    if input(f'Open Notepad with this text? {text!r} [y/N]: ').strip().lower() != 'y':
        return 'Cancelled by user.'
    import tempfile
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', encoding='utf-8', delete=False, dir=WORKSPACE) as f:
        f.write(text)
        name = f.name
    subprocess.Popen(['notepad.exe', name])
    return 'Notepad launched with the text in a workspace file.'

@tool
def search_files(directory: str, pattern: str) -> str:
    """Find filenames matching a pattern such as *.pdf in an explicitly approved directory."""
    path = Path(directory).expanduser().resolve()
    if not path.is_dir():
        return 'Directory not found.'
    if '/' in pattern or '\\' in pattern or '..' in pattern:
        return 'Use a filename or extension pattern only.'
    if input(f'Search {path} for {pattern}? [y/N]: ').strip().lower() != 'y':
        return 'Cancelled by user.'
    from itertools import islice
    matches = list(islice((p for p in path.rglob(pattern) if p.is_file()), 51))
    return '\n'.join(map(str, matches[:50])) + ('\nMore matches omitted.' if len(matches)>50 else '') if matches else 'No matching files.'

@tool
def create_text_file(directory: str, filename: str, content: str) -> str:
    """Create a new .txt file in a user-approved existing directory without overwriting files."""
    path = Path(directory).expanduser().resolve()
    if not path.is_dir() or Path(filename).name != filename or Path(filename).suffix.lower() != '.txt' or ':' in filename or '/' in filename or '\\' in filename:
        return 'Use an existing directory and a simple .txt filename.'
    target = path / filename
    if input(f'Create {target} with content {content!r}? [y/N]: ').strip().lower() != 'y':
        return 'Cancelled by user.'
    try:
        with target.open('x', encoding='utf-8') as f:
            f.write(content)
    except FileExistsError:
        return 'File already exists; not overwritten.'
    return f'Created {target}'

@tool
def system_information() -> str:
    """Return operating system, processor, CPU count and RAM information."""
    return f'OS: {platform.system()} {platform.release()}\nProcessor: {platform.processor() or platform.machine()}\nLogical CPUs: {psutil.cpu_count()}\nRAM: {psutil.virtual_memory().total / 1024**3:.2f} GiB'

DESKTOP_TOOLS = [open_calculator, get_date_time, open_notepad, search_files, create_text_file, system_information]
