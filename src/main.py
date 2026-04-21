import pandas as pd
from pathlib import Path

from .cleaner import clean_data
from .validator import validate
from .report import generate_report


def main() -> None:
    input_file = Path("data/leads.xlsx")
    output_file = Path("output/leads_tratados.xlsx")

    if not input_file.exists():
        print("Arquivo não encontrado em data/leads.xlsx")
        return

    df = pd.read_excel(input_file)

    df = clean_data(df)
    df = validate(df)

    output_file.parent.mkdir(exist_ok=True)
    df.to_excel(output_file, index=False)

    generate_report(df)

    print("Tratamento concluído com sucesso.")
    print(f"Arquivo gerado: {output_file}")


if __name__ == "__main__":
    main()