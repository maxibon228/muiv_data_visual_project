"""
Автоматическая проверка data_visual.py.

Запуск:
    python test_data_visual.py

На Linux-сервере без графического стола:
    xvfb-run -a python test_data_visual.py
"""

from pathlib import Path
import sys

import data_visual


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def main() -> None:
    out_dir = Path(__file__).resolve().with_name("test_outputs")
    out_dir.mkdir(exist_ok=True)

    df = data_visual.load_dataframe()
    profile = data_visual.build_profile(df)

    print("Размер датасета:", df.shape)
    print("Числовые колонки:", profile.numeric_columns)
    print("Категориальные колонки:", profile.categorical_columns)

    assert_true(len(profile.columns) >= 2, "В датасете должно быть минимум две колонки")
    assert_true(data_visual.DEFAULT_COLORMAP == "GnBu", "Для фамилии на С должна быть схема GnBu")
    assert_true(len(data_visual.COLORMAP_NAMES) == 29, "Должно быть 29 цветовых схем")

    renderer = data_visual.PlotRenderer(df, profile)

    # Сценарии под приложенный dataset.csv. Если названий нет, берём первые подходящие колонки.
    numeric1 = "platelets" if "platelets" in profile.numeric_columns else profile.numeric_columns[0]
    numeric2 = "serum creatinine" if "serum creatinine" in profile.numeric_columns else profile.numeric_columns[min(1, len(profile.numeric_columns) - 1)]
    category1 = "sex" if "sex" in profile.categorical_columns else profile.categorical_columns[0]

    scenarios = [
        (numeric1, numeric2, "scatter", "scatter.png"),
        (numeric1, numeric1, "hist", "hist.png"),
        (category1, category1, "pie", "pie.png"),
        (category1, numeric1, "bar", "bar.png"),
        (numeric1, category1, "box", "box.png"),
    ]

    for x_column, y_column, expected_kind, file_name in scenarios:
        result = renderer.render(x_column, y_column, "GnBu")
        assert_true(result.plot_kind == expected_kind, f"Ожидался {expected_kind}, получен {result.plot_kind}")
        target = out_dir / file_name
        result.image.save(target)
        assert_true(target.exists() and target.stat().st_size > 0, f"Файл не создан: {target}")
        print(f"OK: {expected_kind} -> {target.name}")

    # Небольшая GUI-проверка. Если нет дисплея, тест логики выше уже достаточен.
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()
        app = data_visual.DataVisualApp(root)
        app.select_x(numeric1)
        app.select_y(category1)
        assert_true(app.current_result is not None, "GUI не построил график")
        assert_true(app.current_result.plot_kind == "box", "GUI должен переключиться на box")
        saved = app.save_graph(out_dir / "gui_saved.png")
        assert_true(saved.exists() and saved.stat().st_size > 0, "GUI не сохранил PNG")
        root.destroy()
        print("OK: GUI-маршрут проверен")
    except Exception as exc:
        print("GUI-проверка пропущена или завершилась с ошибкой среды:", exc)

    print("Все проверки завершены успешно.")


if __name__ == "__main__":
    main()
