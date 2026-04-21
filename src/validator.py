import re
import pandas as pd


def is_valid_phone(phone: str) -> bool:
    if not phone:
        return False
    digits = re.sub(r"\D", "", phone)
    return len(digits) in (12, 13)


def validate(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    if "telefone" in df.columns:
        df["telefone_valido"] = df["telefone"].apply(is_valid_phone)
    else:
        df["telefone_valido"] = False

    if "nome" in df.columns:
        df["nome_preenchido"] = df["nome"].astype(str).str.len().gt(0)
    else:
        df["nome_preenchido"] = False

    if "cidade" in df.columns and "uf" in df.columns:
        df["localizacao_preenchida"] = (
            df["cidade"].astype(str).str.len().gt(0) &
            df["uf"].astype(str).str.len().gt(0)
        )
    else:
        df["localizacao_preenchida"] = False

    df["prontidao_contato"] = (
        df["telefone_valido"] &
        df["nome_preenchido"] &
        df["localizacao_preenchida"]
    )

    return df