# GC Content Sequence Analyzer

Aplikasi web mini untuk membaca file FASTA/FASTQ, menghitung frekuensi nukleotida, menghitung GC content, mengurutkan sekuens berdasarkan GC content, menampilkan 3 sekuens terbaik, membuat grafik, dan mengekspor hasil ke CSV.

Project ini dibuat untuk mini project bioinformatika dengan konsep backend Python berbasis OOP dan frontend web sederhana.

## Fitur

- Upload file FASTA atau FASTQ.
- Menyimpan data sekuens sebagai list object `SequenceRecord`.
- Menghitung frekuensi A, T, G, C, dan N menggunakan dictionary.
- Menghitung GC content setiap sekuens.
- Mengurutkan hasil berdasarkan GC content tertinggi.
- Menampilkan top 3 sekuens terbaik.
- Menampilkan grafik GC content.
- Menyimpan dan mengunduh hasil dalam CSV.

## Struktur Folder

```text
projekminisd/
├── app.py
├── requirements.txt
├── README.md
├── data/
│   └── sample.fasta
├── outputs/
│   └── .gitkeep
├── laporan/
│   └── .gitkeep
├── src/
│   ├── sequence_record.py
│   ├── sequence_parser.py
│   ├── gc_analyzer.py
│   └── csv_exporter.py
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Konsep OOP

Project ini memisahkan tanggung jawab analisis ke beberapa class:

- `SequenceRecord`: menyimpan satu sekuens dan menghitung frekuensi nukleotida serta GC content.
- `SequenceParser`: membaca file FASTA atau FASTQ menjadi list object `SequenceRecord`.
- `GCAnalyzer`: membuat hasil analisis, summary dataset, ranking, dan top 3.
- `CSVExporter`: mengubah hasil analisis menjadi CSV dan menyimpannya ke folder `outputs`.

## Cara Kerja Pipeline

```text
Upload FASTA/FASTQ
        ↓
SequenceParser
        ↓
List[SequenceRecord]
        ↓
GCAnalyzer
        ↓
Ranking berdasarkan GC content
        ↓
Frontend: summary, top 3, grafik, tabel
        ↓
CSVExporter
```

## Catatan Dataset

File `data/sample.fasta` disediakan untuk simulasi awal. Untuk laporan final, dataset bisa diganti dengan file FASTA/FASTQ dari NCBI sesuai organisme yang dipilih.

