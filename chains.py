import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts import COT_PROMPT, VERIFICATION_PROMPT, KNOWLEDGE_PROMPT

# Загрузка переменных окружения
load_dotenv()

# Инициализация модели
# Используем gpt-4o-mini (она очень быстрая и дешевая)
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

# Создание цепочек современным способом (LCEL)
# prompt | llm | output_parser
cot_chain = PromptTemplate.from_template(COT_PROMPT) | llm | StrOutputParser()
verification_chain = PromptTemplate.from_template(VERIFICATION_PROMPT) | llm | StrOutputParser()
knowledge_chain = PromptTemplate.from_template(KNOWLEDGE_PROMPT) | llm | StrOutputParser()

def generate_joke(user_text: str, chain_type: str = "CoT") -> str:
    """
    Генерация шутки через выбранную цепочку.
    """
    inputs = {"user_input": user_text}
    try:
        if chain_type == "CoT":
            return cot_chain.invoke(inputs)
        elif chain_type == "Verification":
            return verification_chain.invoke(inputs)
        elif chain_type == "Knowledge":
            return knowledge_chain.invoke(inputs)
        else:
            return "Ошибка: неизвестный тип цепочки."
    except Exception as e:
        return f"Ошибка при генерации: {e}"


