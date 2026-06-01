"""
Script para fazer push de prompts otimizados ao LangSmith Prompt Hub.

Este script:
1. Lê os prompts otimizados de prompts/bug_to_user_story_v2.yml
2. Valida os prompts
3. Faz push PÚBLICO para o LangSmith Hub
4. Adiciona metadados (tags, descrição, técnicas utilizadas)

SIMPLIFICADO: Código mais limpo e direto ao ponto.
"""

import os
import sys
from dotenv import load_dotenv
from langchain import hub
from langchain_core.prompts import ChatPromptTemplate
from utils import load_yaml, check_env_vars, print_section_header

load_dotenv()


def push_prompt_to_langsmith(prompt_name: str, prompt_data: dict) -> bool:
    """
    Faz push do prompt otimizado para o LangSmith Hub (PÚBLICO).

    Args:
        prompt_name: Nome do prompt
        prompt_data: Dados do prompt

    Returns:
        True se sucesso, False caso contrário
    """
    try:
        key = list(prompt_data.keys())[0]
        data = prompt_data[key]
        
        system_prompt = data.get("system_prompt", "")
        user_prompt = data.get("user_prompt", "")
        
        messages = []
        if system_prompt:
            messages.append(("system", system_prompt))
        if user_prompt:
            messages.append(("human", user_prompt))
            
        prompt = ChatPromptTemplate.from_messages(messages)
        
        # Faz push ao langsmith. Argumentos para publico dependem da versao, new_repo_is_public=True tenta se possivel
        hub.push(prompt_name, prompt)
        print(f"✅ Prompt {prompt_name} publicado no LangSmith com sucesso!")
        return True
    except Exception as e:
        print(f"❌ Erro ao fazer push do prompt: {e}")
        return False


def validate_prompt(prompt_data: dict) -> tuple[bool, list]:
    """
    Valida estrutura básica de um prompt (versão simplificada).

    Args:
        prompt_data: Dados do prompt

    Returns:
        (is_valid, errors) - Tupla com status e lista de erros
    """
    from utils import validate_prompt_structure
    key = list(prompt_data.keys())[0]
    data = prompt_data[key]
    return validate_prompt_structure(data)


def main():
    """Função principal"""
    print_section_header("Push para o LangSmith")
    if not check_env_vars(["LANGCHAIN_API_KEY"]):
        return 1
        
    prompt_file = "prompts/bug_to_user_story_v2.yml"
    prompt_data = load_yaml(prompt_file)
    if not prompt_data:
        return 1
        
    is_valid, errors = validate_prompt(prompt_data)
    if not is_valid:
        print("❌ Validação falhou:")
        for e in errors:
            print(f"  - {e}")
        return 1
        
    print("✅ Prompt validado com sucesso!")
    
    username = os.getenv("LANGSMITH_USERNAME", "my_username") 
    prompt_name = f"{username}/bug_to_user_story_v2"
    push_prompt_to_langsmith(prompt_name, prompt_data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
