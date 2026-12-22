# Парадигмы и конструкции языков программирования

МГТУ им. Н. Э. Баумана · ИУ5-34Б · Смирнов В. В. · [Курс осени 2026 года](https://github.com/ugapanyuk/courses_content/wiki/COURSE_PCPL_MAIN_2026)

## Лабораторные работы

| № | Тема и код | Исходник отчёта | PDF |
|---|---|---|---|
| 1 | [Биквадратные уравнения на Python](labs/01/) | [HTML](labs/01/report.html) | [Отчёт](labs/01/report.pdf) |
| 2 | [Асинхронное и параллельное программирование](labs/02/) | [HTML](labs/02/report.html) | [Отчёт](labs/02/report.pdf) |
| 3 | [Функциональные возможности Python](labs/03/) | [HTML](labs/03/report.html) | [Отчёт](labs/03/report.pdf) |
| 4 | [Функции и обработка данных в F#](labs/04/) | [HTML](labs/04/report.html) | [Отчёт](labs/04/report.pdf) |
| 5 | Задание пока не опубликовано | — | — |
| 6 | Задание пока не опубликовано | — | — |

На 22 декабря 2026 года для ЛР‑2 в программе указана только тема. Эксперимент сравнивает время ожидания и расчёт количества прямоугольников. Для ЛР‑5 и ЛР‑6 на странице курса нет условий.

## Рубежные контроли

| Работа | Тема и код | Исходник отчёта | PDF |
|---|---|---|---|
| РК‑1 | [Вариант 20. Деталь и поставщик, запросы Г](rk1/) | [HTML](rk1/report.html) | [Отчёт](rk1/report.pdf) |
| РК‑2 | [Три модульных теста запросов](rk2/) | [HTML](rk2/report.html) | [Отчёт](rk2/report.pdf) |

[Предыдущая работа по области № 7](https://github.com/VasiliySmirnovGH/pcpl-rk1) сохранена отдельно. Для области № 20 использована та же группа запросов Г.

## Домашнее задание

[Выбор поставщиков на JavaScript](homework/) · [Исходник отчёта](homework/report.html) · [PDF](homework/report.pdf)

## Запуск

Все команды выполняются из корня репозитория. Понадобятся Python 3.10+, .NET SDK 10 и Node.js 22+. Сторонние пакеты Python и npm не нужны.

```sh
python labs/01/procedural.py 1 -5 4
python labs/01/oop.py 1 -2 1
python labs/01/functional.py 1 3 2
python labs/02/experiment.py
python labs/03/lab_python_fp/process_data.py
dotnet run --project labs/04
python -m rk1.main
python -m unittest -v rk2.test_queries
node homework/main.mjs
```

[Инструкция к полному набору вакансий](labs/03/README.md) и [формат файла предложений](homework/README.md).

### Проверки

```sh
python -m unittest discover -v
node --test homework/test.mjs
```

ЛР‑2 и ЛР‑4 дополнительно сравнивают результаты внутри программ. Для редактирования отчёта откройте локальный HTML в текстовом редакторе. Чтобы обновить PDF, распечатайте HTML из браузера на A4 с фоновыми рисунками, без полей и без стандартных колонтитулов.
