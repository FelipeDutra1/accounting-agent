"""Primeira chamada a um LLM dentro do projeto ."""

import sys

from langchain_core.prompts import ChatPromptTemplate

from accounting_agent.llm.client import get_llm

prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um contador."),
    ("human", "Classifique: {descricao}"),
])

llm = get_llm()
chain = prompt | llm

descricao = sys.argv[1] if len(sys.argv) > 1 else "papel e toner, R$ 480"

resposta = chain.invoke({"descricao": descricao})
print(f"Entrada: {descricao}\n")
print(resposta.text)