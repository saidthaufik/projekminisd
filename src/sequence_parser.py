from src.sequence_record import SequenceRecord


class SequenceParser:
    """Parse FASTA or FASTQ text into a list of SequenceRecord objects."""

    def parse(self, file_content: str, filename: str = "") -> list[SequenceRecord]:
        clean_content = file_content.strip()
        if not clean_content:
            raise ValueError("File kosong. Silakan unggah file FASTA atau FASTQ.")

        first_character = clean_content[0]
        if first_character == ">":
            return self.parse_fasta(clean_content)
        if first_character == "@":
            return self.parse_fastq(clean_content)

        extension = filename.lower().rsplit(".", 1)[-1] if "." in filename else ""
        if extension in {"fa", "fasta", "fna"}:
            return self.parse_fasta(clean_content)
        if extension in {"fq", "fastq"}:
            return self.parse_fastq(clean_content)

        raise ValueError("Format tidak dikenali. Gunakan file FASTA atau FASTQ.")

    def parse_fasta(self, file_content: str) -> list[SequenceRecord]:
        records: list[SequenceRecord] = []
        current_id: str | None = None
        current_sequence: list[str] = []

        for line in file_content.splitlines():
            line = line.strip()
            if not line:
                continue

            if line.startswith(">"):
                if current_id is not None:
                    records.append(SequenceRecord(current_id, "".join(current_sequence)))
                current_id = line[1:].strip()
                current_sequence = []
            else:
                current_sequence.append(line)

        if current_id is not None:
            records.append(SequenceRecord(current_id, "".join(current_sequence)))

        if not records:
            raise ValueError("Tidak ada sekuens FASTA yang berhasil dibaca.")
        return records

    def parse_fastq(self, file_content: str) -> list[SequenceRecord]:
        lines = [line.strip() for line in file_content.splitlines() if line.strip()]
        if len(lines) % 4 != 0:
            raise ValueError("Struktur FASTQ tidak valid. Setiap record harus terdiri dari 4 baris.")

        records: list[SequenceRecord] = []
        for index in range(0, len(lines), 4):
            header, sequence, separator, quality = lines[index : index + 4]

            if not header.startswith("@") or not separator.startswith("+"):
                raise ValueError("Struktur FASTQ tidak valid pada bagian header atau separator.")
            if len(sequence) != len(quality):
                raise ValueError("Panjang sekuens dan quality score FASTQ tidak sama.")

            records.append(SequenceRecord(header[1:].strip(), sequence))

        if not records:
            raise ValueError("Tidak ada sekuens FASTQ yang berhasil dibaca.")
        return records

