"""
Script para fazer pull de prompts do LangSmith Prompt Hub.

Este script:
1. Conecta ao LangSmith usando credenciais do .env
2. Faz pull dos prompts do Hub
3. Salva localmente em prompts/bug_to_user_story_v1.yml

SIMPLIFICADO: Usa serialização nativa do LangChain para extrair prompts.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from langchain import hub
from utils import save_yaml, check_env_vars, print_section_header

load_dotenv()


def pull_prompts_from_langsmith():
    try:
        print_section_header("Pull do LangSmith")
        
        if not check_env_vars(["LANGCHAIN_API_KEY"]):
            return False

        prompt_name = "leonanluppi/bug_to_user_story_v1"
        print(f"Fazendo pull do prompt: {prompt_name}...")
        
        prompt = hub.pull(prompt_name)
        
        try:
            sys_prompt = prompt.messages[0].prompt.template
            user_prompt = prompt.messages[1].prompt.template
        except Exception:
            sys_prompt = str(prompt)
            user_prompt = ""

        prompt_data = {
            "bug_to_user_story_v1": {
                "description": "Prompt para converter relatos de bugs em User Stories",
                "system_prompt": sys_prompt,
                "user_prompt": user_prompt,
                "version": "v1",
                "created_at": "2025-01-15",
                "tags": ["bug-analysis", "user-story", "product-management"]
            }
        }
        
        output_file = "prompts/bug_to_user_story_v1.yml"
        save_yaml(prompt_data, output_file)
        print(f"✅ Prompt salvo com sucesso em {output_file}")
        return True
    except Exception as e:
        print(f"❌ Erro ao fazer pull do prompt: {e}")
        return False


def main():
    """Função principal"""
    pull_prompts_from_langsmith()


if __name__ == "__main__":
    sys.exit(main())
