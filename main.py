import vector_db
import analyzer

def main():
    print("============= Инициализация: AI для Законодательства =============\n")
    
    # 1. Загрузка данных в векторную базу
    db_path = "laws_mock_data.json"
    vector_db.build_database(db_path)
    
    # 2. Имитация - Юрист вводит новый текст
    print("\n[Действие пользователя]: Загружен проект нового закона о технологиях:")
    new_law_text = "Компании, разрабатывающие ПО, платят налог в размере 2% на развитие стартап-хабов, при этом обязательная безвозмездная передача офисов из гос. собственности разрешена для инновационных инкубаторов."
    print(f'➜ Текст: "{new_law_text}"')
    
    # 3. Поиск по VectorDB
    print("\n[Vector DB]: Поиск статей со схожим семантическим смыслом...")
    search_results = vector_db.query_database(new_law_text, n_results=3)
    
    documents = search_results['documents'][0]
    metadatas = search_results['metadatas'][0]
    
    print(f"➜ Найдено {len(documents)} близких по смыслу НПА:")
    for i, doc in enumerate(documents):
        doc_info = f"{metadatas[i]['document']}, Ст. {metadatas[i]['article']}"
        preview = doc[:60] + "..." if len(doc) > 60 else doc
        print(f"  - {doc_info}: {preview}")
    
    # 4. Анализ
    doc_names = [f"{md['document']}, ст. {md['article']}" for md in metadatas]
    prompt = analyzer.generate_prompt_for_llm(new_law_text, documents, doc_names)
    
    print("\n\n=============== ЗАПРОС К LLM API (MOCK) ===============")
    print(prompt)
    print("=========================================================")
    
    print("\n[Эмуляция ответа от LLM]:")
    print("""
{
  "status": "contradiction",
  "explanation": "Выявлено 2 противоречия. Во-первых, новый текст устанавливает налог в 2%, что противоречит Налоговому кодексу (Ст. 15), освобождающему ИТ-компании от подоходного налога (ставка 0%). Во-вторых, разрешение на 'безвозмездную передачу офисов' прямо противоречит Закону о недвижимости (Ст. 102), который строго запрещает такую передачу любым юрлицам.",
  "corruption_risk": true
}
""")

if __name__ == "__main__":
    main()
