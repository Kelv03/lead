import re
import pandas as pd


def normalize_phone(phone: str) -> str:
    if pd.isna(phone):
        return ""

    digits = re.sub(r"\D", "", str(phone))

    if len(digits) == 11:
        return f"+55{digits}"

    if len(digits) == 10:
        ddd = digits[:2]
        numero = digits[2:]
        return f"+55{ddd}9{numero}"

    if len(digits) == 13 and digits.startswith("55"):
        return f"+{digits}"

    return digits


def clean_text(value) -> str:
    if pd.isna(value):
        return ""
    return str(value).strip()


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].apply(clean_text)

    if "telefone" in df.columns:
        df["telefone"] = df["telefone"].apply(normalize_phone)

    if "nome" in df.columns:
        df["nome"] = df["nome"].str.title()

    if "cidade" in df.columns:
        df["cidade"] = df["cidade"].str.title()

    if "uf" in df.columns:
        df["uf"] = df["uf"].str.upper()

    df = df.drop_duplicates()

    return df