def generate_prompt_for_llm(new_text: str, similar_texts: list, source_doc_names: list) -> str:
    """
    Generates the prompt that will be sent to the LLM via API once available.
    For MVP, we just format what the Prompt would look like.
    """
    
    prompt = f"""
Ты — профессиональный юрист-аналитик. Твоя задача проверить проект новой статьи закона на противоречия, дублирования или пробелы с уже существующим законодательством. 

[НА АНАЛИЗ (НОВЫЙ ТЕКСТ)]:
"{new_text}"

[СУЩЕСТВУЮЩИЕ ЗАКОНЫ ИЗ БАЗЫ (ДЛЯ СРАВНЕНИЯ)]:
"""
    for i, (text, doc_info) in enumerate(zip(similar_texts, source_doc_names)):
        prompt += f"--- Фрагмент {i+1} ({doc_info}) ---\n"
        prompt += f"{text}\n"

    prompt += """
---
ЗАДАЧА:
Сравни [НОВЫЙ ТЕКСТ] с каждым из существующих фрагментов и проанализируй их.
Ответь строго в формате JSON:
{
  "status": "contradiction" | "duplication" | "ok",
  "explanation": "Подробное объяснение ПОЧЕМУ (с правовой точки зрения) ты так решил, со ссылками на текст фрагментов.",
  "corruption_risk": true | false
}
"""
    return prompt
