from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Offre:
    site: str
    id: str
    url: str
    titre: str
    entreprise: str = ""
    lieu: str = ""
    contrat: str = ""
    salaire: str = ""
    date: str = ""
    description: str = ""
    candidature_simplifiee: bool | None = None

    @property
    def cle(self) -> str:
        return f"{self.site}:{self.id}"


@dataclass
class Evaluation:
    score: int
    retenue: bool
    raisons: list[str] = field(default_factory=list)

    @property
    def resume(self) -> str:
        return " ; ".join(self.raisons)
