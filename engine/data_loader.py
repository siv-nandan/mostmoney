import json
from pathlib import Path

from .models import InvestmentOption


def load_banks():

    path = Path("data/banks.json")

    with open(path, "r") as file:
        data = json.load(file)

    return [
        InvestmentOption(
            name=bank["name"],
            annual_rate=bank["annual_rate"]
        )
        for bank in data
    ]