"""
Минимальный модуль загрузки данных для связки с data_visual.py.

При импорте модуль загружает dataset.csv из той же папки и сохраняет
DataFrame в глобальную переменную df, как требуется в практике.
"""

from pathlib import Path
import pandas as pd

DATASET_PATH = Path(__file__).resolve().with_name("dataset.csv")

df = pd.read_csv(DATASET_PATH)

if __name__ == "__main__":
    print(df.shape)
    print(df.info())
    print(df.isna().sum())
