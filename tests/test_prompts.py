"""
Testes automatizados para validação de prompts.
"""
import pytest
import yaml
import sys
from pathlib import Path

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils import validate_prompt_structure

def load_prompts(file_path: str):
    """Carrega prompts do arquivo YAML."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

class TestPrompts:
    def test_prompt_has_system_prompt(self):
        """Verifica se o campo 'system_prompt' existe e não está vazio."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        assert "system_prompt" in prompts[key]
        assert prompts[key]["system_prompt"].strip() != ""

    def test_prompt_has_role_definition(self):
        """Verifica se o prompt define uma persona (ex: "Você é um Product Manager")."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        sys_prompt = prompts[key]["system_prompt"].lower()
        assert any(p in sys_prompt for p in ["você é", "você atua como", "você representa", "you are", "persona:"])

    def test_prompt_mentions_format(self):
        """Verifica se o prompt exige formato Markdown ou User Story padrão."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        sys_prompt = prompts[key]["system_prompt"].lower()
        assert "markdown" in sys_prompt or "user story" in sys_prompt

    def test_prompt_has_few_shot_examples(self):
        """Verifica se o prompt contém exemplos de entrada/saída (técnica Few-shot)."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        sys_prompt = prompts[key]["system_prompt"].lower()
        assert "exemplo" in sys_prompt or "example" in sys_prompt or "entrada:" in sys_prompt

    def test_prompt_no_todos(self):
        """Garante que você não esqueceu nenhum `[TODO]` no texto."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        sys_prompt = prompts[key]["system_prompt"]
        assert "[TODO]" not in sys_prompt
        assert "TODO" not in sys_prompt

    def test_minimum_techniques(self):
        """Verifica (através dos metadados do yaml) se pelo menos 2 técnicas foram listadas."""
        prompts = load_prompts("prompts/bug_to_user_story_v2.yml")
        key = list(prompts.keys())[0]
        techniques = prompts[key].get("techniques_applied", [])
        assert len(techniques) >= 2

if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])