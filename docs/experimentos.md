# Experimentos - Aula 1

**Ambiente:** Google Colab, com LangChain
**Modelo:** `gemini-flash-lite-latest` (Google Gemini)
**Notebook:** `notebooks/aula01_primeira_chamada.ipynb`
**Prompt de sistema (Exp. 1 e 2):** "Você é um contador."

## Experimento 1 - Repetir a pergunta

**Objetivo:** verificar se a mesma pergunta gera sempre a mesma resposta.

**Pergunta, feita duas vezes:** `Classifique: papel e toner, R$ 480`

**Resultado:** as respostas saíram diferentes. Em uma delas, o modelo classificou como despesa administrativa ou geral, deu três opções de subconta (Material de Expediente, Material de Escritório e Suprimentos de Informática) e sugeriu débito em Despesa com Material de Expediente e crédito em Caixa ou Bancos.

**O que aprendi:** o modelo gera o texto a cada chamada, então a resposta pode variar.

## Experimento 2 - Pedir um dado externo

**Objetivo:** verificar se o modelo tem acesso a dados reais, como um saldo.

**Pergunta:** `Classifique: Qual o saldo da minha conta atualmente?`

**Resultado:** o modelo não inventou um valor, mas também não disse claramente que não tem acesso ao saldo. Pediu mais informações (tipo de conta, empresa ou pessoal, lançamentos recentes) e explicou a natureza das contas.

**O que aprendi:** o modelo só conhece o que aprendeu no treinamento e o que está no prompt.

## Experimento 3 - Dar contexto

**Objetivo:** comparar a resposta sem e com um plano de contas no prompt.

**Prompt de sistema:** "Você é um contador. Use somente as contas deste plano e informe o código:"

**Plano de contas (fictício):**

```text
4.1.01 Material de expediente
4.1.02 Energia elétrica
4.1.03 Serviços de terceiros
4.1.04 Manutenção de equipamentos
4.1.04 Gastos gerais
1.1.01 Bancos
```

| Despesa | Sem o plano | Com o plano |
|---|---|---|
| papel e toner, R$ 480 | Três opções de subconta | 4.1.01 Material de expediente |
| água e luz, R$ 300 | Não testado | 4.1.02 Energia elétrica |

**Problemas encontrados:** 

- O plano não tinha conta para água, e o modelo classificou tudo em Energia elétrica, sem avisar.
- O código 4.1.04 ficou repetido no plano por erro de digitação.

**O que aprendi:** o contexto deixa a resposta mais específica, mas não garante que ela esteja certa.

## Conclusões

1. **Variação (Exp. 1):** a mesma pergunta pode gerar respostas diferentes, então é preciso **controle**: prompts com formato definido, validação das respostas e regras que limitem o que o modelo pode decidir.
2. **Falta de acesso a dados (Exp. 2):** o modelo não conhece os dados reais da empresa, então é preciso **ferramentas** que consultem sistemas como o ERP ou a base contábil.
3. **Contexto (Exp. 3):** com o plano de contas no prompt, a resposta ficou mais específica e padronizada, então é preciso fornecer **contexto** ao modelo. Mas só o contexto não basta: no teste de água e luz, ele errou sem avisar.

Por isso um agente precisa de ferramentas, contexto e controle, e não só do LLM.