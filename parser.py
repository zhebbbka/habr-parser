import requests
from bs4 import BeautifulSoup

def get_habr_articles(pages=1):
    """
    Собирает заголовки и ссылки с заданного числа страниц Хабра.
    Возвращает список кортежей (заголовок, ссылка).
    """
    articles = []

    for page in range(1, pages + 1):
        url = f"https://habr.com/ru/articles/page{page}/"

        # Притворяемся обычным браузером
        headers = {
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/120.0.0.0 Safari/537.36"
        }

        print(f"Загружаю страницу {page}...")

        # Отправляем GET-запрос
        response = requests.get(url, headers=headers)

        # Проверяем, что запрос прошел успешно
        if response.status_code != 200:
            print(f"Ошибка загрузки страницы {page}: код {response.status_code}")
            continue

        # Разбираем HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Ищем все заголовки статей
        article_tags = soup.find_all("h2", class_="tm-title")

        if not article_tags:
            print(f"На странице {page} не найдено статей")
            continue

        for tag in article_tags:
            link_tag = tag.find("a")
            if link_tag:
                title = link_tag.text.strip()
                # Убираем лишние пробелы и переводы строк внутри заголовка
                title = " ".join(title.split())
                href = link_tag.get("href")
                full_url = "https://habr.com" + href if href else ""
                articles.append((title, full_url))

    return articles


# ===== Основной блок =====
if __name__ == "__main__":
    print("=== Парсер новостей Хабра ===\n")

    try:
        num_pages = int(input("Сколько страниц загрузить? (1-5): "))
        if num_pages < 1:
            num_pages = 1
        elif num_pages > 5:
            print("Слишком много, ограничиваю до 5")
            num_pages = 5
    except ValueError:
        print("Некорректный ввод, загружаю 1 страницу")
        num_pages = 1

    print()  # пустая строка для красоты

    # Получаем статьи
    articles = get_habr_articles(num_pages)

    # Выводим результат
    print(f"\n{'='*50}")
    print(f"Найдено статей: {len(articles)}")
    print("=" * 50)

    for i, (title, url) in enumerate(articles, start=1):
        print(f"\n{i}. {title}")
        print(f"   {url}")

    print(f"\n{'='*50}")
    print("Готово!")