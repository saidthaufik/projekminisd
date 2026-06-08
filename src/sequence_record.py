from dataclasses import dataclass


@dataclass
class SequenceRecord:
    """Represent one DNA sequence and its basic nucleotide calculations."""

    sequence_id: str
    sequence: str

    def __post_init__(self) -> None:
        self.sequence_id = self.sequence_id.strip() or "unknown_sequence"
        self.sequence = "".join(self.sequence.upper().split())

    @property
    def length(self) -> int:
        return len(self.sequence)

    def nucleotide_frequency(self) -> dict[str, int]:
        return {
            "A": self.sequence.count("A"),
            "T": self.sequence.count("T"),
            "G": self.sequence.count("G"),
            "C": self.sequence.count("C"),
            "N": self.sequence.count("N"),
        }

    def gc_content(self) -> float:
        if self.length == 0:
            return 0.0

        frequency = self.nucleotide_frequency()
        gc_total = frequency["G"] + frequency["C"]
        return round((gc_total / self.length) * 100, 2)

    def preview(self, limit: int = 48) -> str:
        if len(self.sequence) <= limit:
            return self.sequence
        return f"{self.sequence[:limit]}..."

