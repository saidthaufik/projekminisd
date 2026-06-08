from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file

from src.csv_exporter import CSVExporter
from src.gc_analyzer import GCAnalyzer
from src.sequence_parser import SequenceParser


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "outputs"
LATEST_CSV = OUTPUT_DIR / "hasil_gc_content.csv"

app = Flask(__name__)
parser = SequenceParser()
exporter = CSVExporter()


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/analyze")
def analyze():
    uploaded_file = request.files.get("sequence_file")
    if uploaded_file is None or uploaded_file.filename == "":
        return jsonify({"error": "Silakan pilih file FASTA atau FASTQ terlebih dahulu."}), 400

    try:
        file_content = uploaded_file.read().decode("utf-8")
        records = parser.parse(file_content, uploaded_file.filename)
        analyzer = GCAnalyzer(records)
        results = analyzer.analyze()
        summary = analyzer.summary(results)
        csv_text = exporter.to_string(results)
        exporter.export(results, LATEST_CSV)
    except UnicodeDecodeError:
        return jsonify({"error": "File harus berupa teks FASTA atau FASTQ."}), 400
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    return jsonify(
        {
            "summary": summary,
            "top_three": results[:3],
            "results": results,
            "csv": csv_text,
            "download_url": "/download-csv",
        }
    )


@app.get("/download-csv")
def download_csv():
    if not LATEST_CSV.exists():
        return jsonify({"error": "Belum ada hasil analisis untuk diunduh."}), 404

    return send_file(
        LATEST_CSV,
        mimetype="text/csv",
        as_attachment=True,
        download_name="hasil_gc_content.csv",
    )


if __name__ == "__main__":
    app.run(debug=True)

