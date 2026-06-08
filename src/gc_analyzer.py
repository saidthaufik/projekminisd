from src.sequence_record import SequenceRecord


class GCAnalyzer:
    """Analyze nucleotide frequency and GC content from sequence records."""

    def __init__(self, records: list[SequenceRecord]) -> None:
        if not records:
            raise ValueError("Analisis membutuhkan minimal satu sekuens.")
        self.records = records

    def analyze(self) -> list[dict[str, object]]:
        results: list[dict[str, object]] = []

        for rank_source, record in enumerate(self.records, start=1):
            frequency = record.nucleotide_frequency()
            results.append(
                {
                    "source_order": rank_source,
                    "id": record.sequence_id,
                    "length": record.length,
                    "A": frequency["A"],
                    "T": frequency["T"],
                    "G": frequency["G"],
                    "C": frequency["C"],
                    "N": frequency["N"],
                    "gc_content": record.gc_content(),
                    "sequence_preview": record.preview(),
                }
            )

        sorted_results = sorted(results, key=lambda item: item["gc_content"], reverse=True)
        for rank, item in enumerate(sorted_results, start=1):
            item["rank"] = rank
        return sorted_results

    def top_three(self) -> list[dict[str, object]]:
        return self.analyze()[:3]

    def summary(self, results: list[dict[str, object]]) -> dict[str, object]:
        total_sequences = len(results)
        total_length = sum(int(item["length"]) for item in results)
        average_length = round(total_length / total_sequences, 2)
        average_gc = round(
            sum(float(item["gc_content"]) for item in results) / total_sequences,
            2,
        )

        return {
            "total_sequences": total_sequences,
            "total_length": total_length,
            "average_length": average_length,
            "average_gc": average_gc,
            "highest_gc": results[0]["gc_content"],
            "lowest_gc": results[-1]["gc_content"],
        }

