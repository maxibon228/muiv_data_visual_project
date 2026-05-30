# MUIV Practice Task 3 — `data_visual.py`

Готовый проект для задания №3: **разработка системы улучшенной визуализации данных**.

Приложение построено на `tkinter`, `matplotlib`, `pandas` и `Pillow`.
Оно загружает `dataset.csv`, строит графики по выбранным колонкам и сохраняет PNG-файл вида `graphHH_MM_SS.png`.

## Состав архива

- `data_visual.py` — основная программа задания 3;
- `dataset.py` — модуль загрузки `dataset.csv` в глобальную переменную `df`;
- `dataset.csv` — датасет для запуска и проверки;
- `config.py` — настройки индивидуализации: первая буква фамилии и студенческий ID;
- `test_data_visual.py` — автоматическая проверка логики построения графиков;
- `requirements.txt` — зависимости Python;
- `run_windows.bat` — быстрый запуск на Windows;
- `check_windows.bat` — запуск проверки на Windows;
- `.gitignore` — исключения для GitHub.

## Быстрый запуск на Windows

1. Установите Python 3.10+ с сайта python.org и поставьте галочку **Add Python to PATH**.
2. Распакуйте архив.
3. Откройте папку проекта.
4. Дважды нажмите `run_windows.bat`.

Или через терминал PowerShell/CMD:

```bash
python -m pip install -r requirements.txt
python data_visual.py
```

## Проверка

```bash
python test_data_visual.py
```

После проверки появится папка `test_outputs` с тестовыми PNG-графиками.

## Загрузка на GitHub

Внутри распакованной папки выполните:

```bash
git init
git add .
git commit -m "Add data_visual practice task"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Замените `YOUR_USERNAME` и `YOUR_REPOSITORY` на свой логин и название репозитория.

## Индивидуализация

В файле `config.py` указана первая буква фамилии `С`, поэтому цветовая схема по умолчанию — `GnBu`.
Если нужно точно сохранить маркер точечной диаграммы из задания 2, впишите свой студенческий ID в переменную `STUDENT_ID`.
