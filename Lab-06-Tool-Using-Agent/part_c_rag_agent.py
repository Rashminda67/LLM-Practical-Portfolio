from agent_core import StudentAgent, chat
from desktop_tools import open_calculator
from memory_tools import search_student_memory, save_explicit_memory
from rag_tools import search_university_knowledge

if __name__ == '__main__':
    chat(StudentAgent([open_calculator, search_student_memory, search_university_knowledge], memory=True, instructions='For university questions call search_university_knowledge; cite its source labels and PDF pages. If evidence is missing, say so.'), save_explicit_memory)
