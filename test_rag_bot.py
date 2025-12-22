import os
import json
from pathlib import Path
from datetime import datetime
from rag_bot import RAGBot


def run_test_queries():
    """Запуск тестовых запросов"""

    # Инициализация бота
    print("Инициализация RAG-бота для тестирования...")
    bot = RAGBot()

    # Тестовые запросы
    test_queries = [
        # Успешные запросы (информация есть в базе)
        "Кто такой Железный Человек и что он создал?",
        "Что такое Зериум и где его добывают?",
        "Расскажи про коалицию. Кто в ней состоял?",
        "Какие способности у Стрелка Паутиной?",
        "Что за реактор был у Виктора?",

        # Запросы, на которые бот должен ответить "Я не знаю"
        "Сколько стоит акция компании Stark Industries?",
        "Когда родился Виктор?",
        "С кем дружил Танос в детстве?"
    ]

    results = []

    print("\n" + "="*70)
    print("ТЕСТИРОВАНИЕ RAG-БОТА")
    print("="*70)

    for i, query in enumerate(test_queries, 1):
        print(f"\n{'='*70}")
        print(f"ТЕСТ {i}/{len(test_queries)}")
        print(f"{'='*70}")
        print(f"Вопрос: {query}")
        print("-"*70)

        try:
            result = bot.ask(query)

            # Вывод результата
            if result['reasoning']:
                print("\n🤔 Рассуждение:")
                print(result['reasoning'])

            print("\n💡 Ответ:")
            print(result['answer'])

            print("\n📚 Источники:")
            for ctx in result['context']:
                print(f"  - {ctx['title']} ({ctx['source']})")

            # Сохранение результата
            results.append({
                "query": query,
                "answer": result['answer'],
                "reasoning": result['reasoning'],
                "sources": [ctx['title'] for ctx in result['context']],
                "success": True
            })

        except Exception as e:
            print(f"\n❌ Ошибка: {e}")
            results.append({
                "query": query,
                "error": str(e),
                "success": False
            })

        print("="*70)

    # Сохранение результатов в файл
    save_results(results)

    return results


def save_results(results):
    """Сохранение результатов тестирования"""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path("test_results")
    output_dir.mkdir(exist_ok=True)

    # Сохранение в JSON
    json_file = output_dir / f"test_results_{timestamp}.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    # Сохранение в читаемом формате
    txt_file = output_dir / f"test_results_{timestamp}.txt"
    with open(txt_file, 'w', encoding='utf-8') as f:
        f.write("РЕЗУЛЬТАТЫ ТЕСТИРОВАНИЯ RAG-БОТА\n")
        f.write("="*70 + "\n")
        f.write(f"Дата: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Всего тестов: {len(results)}\n")
        f.write(f"Успешных: {sum(1 for r in results if r['success'])}\n")
        f.write(f"С ошибками: {sum(1 for r in results if not r['success'])}\n")
        f.write("="*70 + "\n\n")

        for i, result in enumerate(results, 1):
            f.write(f"\nТЕСТ {i}\n")
            f.write("-"*70 + "\n")
            f.write(f"Вопрос: {result['query']}\n\n")

            if result['success']:
                if result.get('reasoning'):
                    f.write(f"Рассуждение:\n{result['reasoning']}\n\n")
                f.write(f"Ответ:\n{result['answer']}\n\n")
                f.write(f"Источники: {', '.join(result['sources'])}\n")
            else:
                f.write(f"Ошибка: {result.get('error')}\n")

            f.write("-"*70 + "\n")

    print(f"\n✅ Результаты сохранены:")
    print(f"  - {json_file}")
    print(f"  - {txt_file}")


def main():
    """Главная функция"""
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  ПРЕДУПРЕЖДЕНИЕ: Не установлен OPENAI_API_KEY")
        print("Создайте файл .env и добавьте:")
        print("OPENAI_API_KEY=your_api_key_here")
        print("\nИли установите переменную окружения:")
        print("export OPENAI_API_KEY=your_api_key_here")
        return

    try:
        results = run_test_queries()

        print("\n" + "="*70)
        print("ИТОГИ ТЕСТИРОВАНИЯ")
        print("="*70)
        print(f"Всего тестов: {len(results)}")
        print(f"Успешных: {sum(1 for r in results if r['success'])}")
        print(f"С ошибками: {sum(1 for r in results if not r['success'])}")
        print("="*70)

    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
