# Учетник

Учебное веб-приложение на Flask. Оно предназначено для просмотра учебных заданий и их статуса.

## Возможности

- главная страница с информацией о приложении;
- страница заданий;
- формы регистрации и входа;
- сохранение данных пользователей в SQLite;
- оформление страниц с помощью HTML и CSS.

## Технологии

- Python
- Flask
- HTML
- CSS
- SQLite

## Структура проекта

```text
Individual_project/
├── app.py
├── static/
│   ├── css/
│   │   ├── header.css
│   │   ├── login.css
│   │   └── main.css
│   └── img/
│       └── ikon.png
└── templates/
    ├── base.html
    ├── card.html
    ├── index.html
    ├── login.html
    ├── register.html
    └── student.html

    Установка и запуск
1. Склонируйте репозиторий. Вместо <URL-репозитория> укажите ссылку на него:
   git clone <URL-репозитория> Individual_project
   cd Individual_project
2. Создайте виртуальное окружение и активируйте его:
   py -m venv venv
   .\venv\Scripts\Activate.ps1
3. Установите Flask:
   python -m pip install Flask
4. Запустите приложение:
   python app.py
5. Откройте сайт в браузере:
   http://127.0.0.1:5000/
Остановить сервер можно сочетанием клавиш Ctrl+C в терминале.

Страницы приложения:
Адрес	Страница
/ или /index	Главная
/login	Вход
/register	Регистрация
/task	Задания