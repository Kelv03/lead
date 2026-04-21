import json
import pandas as pd
from pathlib import Path


def generate_report(df: pd.DataFrame, output_dir: str = "output") -> None:
    Path(output_dir).mkdir(exist_ok=True)

    summary = {
        "total_registros": int(len(df)),
        "telefones_validos": int(df["telefone_valido"].sum()) if "telefone_valido" in df.columns else 0,
        "prontos_para_contato": int(df["prontidao_contato"].sum()) if "prontidao_contato" in df.columns else 0,
    }

    with open(Path(output_dir) / "resumo.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)