from agent_core import StudentAgent, chat
from desktop_tools import open_calculator
from memory_tools import search_student_memory, save_explicit_memory

if __name__ == '__main__':
    chat(StudentAgent([open_calculator, search_student_memory], memory=True, instructions='Use memory search for questions about stored personal details.'), save_explicit_memory)
