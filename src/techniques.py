from src.prompt_builder import (
    montar_prompt,
    adicionar_exemplos,
    adicionar_cot
)


def zero_shot(tarefa, entrada):

    return montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )


def few_shot(tarefa, entrada):

    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return adicionar_exemplos(
        prompt,
        tarefa["exemplos_fewshot"]
    )


def chain_of_thought(tarefa, entrada):

    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return adicionar_cot(
        prompt,
        tarefa["passos_cot"]
    )


def role_prompting(tarefa, entrada, persona):

    prompt = montar_prompt(
        tarefa["instrucao"],
        "",
        entrada,
        tarefa["formato_output"]
    )

    return {
        "system": persona,
        "prompt": prompt
    }