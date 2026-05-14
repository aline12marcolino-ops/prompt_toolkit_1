import json

from src.tasks import tarefas

from src.techniques import (
    zero_shot,
    few_shot,
    chain_of_thought,
    role_prompting
)

from src.llm_client import LLMClient
from src.evaluator import medir_acuracia
from src.report import gerar_tabela


client = LLMClient()

with open("data/inputs.json", "r", encoding="utf-8") as f:
    inputs = json.load(f)

resultados = []


for tarefa in tarefas:

    nome = tarefa["nome"]

    dados = inputs[nome]

    for item in dados:

        entrada = item["input"]
        esperado = item["esperado"]

        tecnicas = {

            "zero_shot": zero_shot(tarefa, entrada),

            "few_shot": few_shot(tarefa, entrada),

            "chain_of_thought": chain_of_thought(tarefa, entrada)
        }

        role = role_prompting(
            tarefa,
            entrada,
            tarefa["persona"]
        )

        tecnicas["role_prompting"] = role["prompt"]

        for tecnica, prompt in tecnicas.items():

            if tecnica == "role_prompting":

                resposta = client.chat(
                    prompt,
                    system=tarefa["persona"]
                )

            else:

                resposta = client.chat(prompt)

            acuracia = medir_acuracia(
                resposta["resposta"],
                esperado
            )

            resultados.append({

                "tarefa": nome,
                "tecnica": tecnica,
                "entrada": entrada,
                "resposta": resposta["resposta"],
                "esperado": esperado,
                "acuracia": acuracia
            })


gerar_tabela(resultados)