import csv
from io import StringIO
from pathlib import Path


class CSVExporter:
    """Export analysis results to CSV text or file."""

    fieldnames = [
        "rank",
        "source_order",
        "id",
        "length",
        "A",
        "T",
        "G",
        "C",
        "N",
        "gc_content",
        "sequence_preview",
    ]

    def to_string(self, results: list[dict[str, object]]) -> str:
        buffer = StringIO()
        writer = csv.DictWriter(buffer, fieldnames=self.fieldnames)
        writer.writeheader()
        writer.writerows(results)
        return buffer.getvalue()

    def export(self, results: list[dict[str, object]], output_path: str | Path) -> Path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self.to_string(results), encoding="utf-8")
        return path

