"""Entry point Data Engineer: audit dataset dan buat database + manifest."""
from roles.data_engineer import build_dataset_database
import json

if __name__ == "__main__":
    result = build_dataset_database()
    print(json.dumps(result, indent=2, ensure_ascii=False))
