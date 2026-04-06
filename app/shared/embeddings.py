from typing import List


def simple_embed(text: str) -> List[float]:
    """Toy embedding function; replace with real embedding model."""
    return [float(len(text))]
