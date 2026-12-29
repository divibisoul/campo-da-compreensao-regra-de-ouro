"""Campo da Compreensão + Regra de Ouro cycle engine."""

from importlib.resources import files
import json

__version__ = "0.7.0"


def load_relational_core_model() -> dict:
    """Load the exact, packaged relational-core contract without filesystem guessing."""
    resource = files("ccro_cycle.data").joinpath("relational-core.v1.json")
    return json.loads(resource.read_text(encoding="utf-8"))
