const uploadForm = document.querySelector("#uploadForm");
const sequenceFile = document.querySelector("#sequenceFile");
const fileName = document.querySelector("#fileName");
const statusText = document.querySelector("#statusText");
const analyzeButton = document.querySelector("#analyzeButton");
const downloadButton = document.querySelector("#downloadButton");
const summarySection = document.querySelector("#summarySection");
const resultSection = document.querySelector("#resultSection");
const tableSection = document.querySelector("#tableSection");
const topThreeList = document.querySelector("#topThreeList");
const resultTableBody = document.querySelector("#resultTableBody");
const rowCount = document.querySelector("#rowCount");
const dropZone = document.querySelector(".drop-zone");
const chartCanvas = document.querySelector("#gcChart");

sequenceFile.addEventListener("change", () => {
  const file = sequenceFile.files[0];
  fileName.textContent = file ? file.name : "Format .fasta, .fa, .fna, .fastq, atau .fq";
});

["dragenter", "dragover"].forEach((eventName) => {
  dropZone.addEventListener(eventName, (event) => {
    event.preventDefault();
    dropZone.classList.add("active");
  });
});

["dragleave", "drop"].forEach((eventName) => {
  dropZone.addEventListener(eventName, (event) => {
    event.preventDefault();
    dropZone.classList.remove("active");
  });
});

dropZone.addEventListener("drop", (event) => {
  const file = event.dataTransfer.files[0];
  if (!file) return;

  const dataTransfer = new DataTransfer();
  dataTransfer.items.add(file);
  sequenceFile.files = dataTransfer.files;
  fileName.textContent = file.name;
});

uploadForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const file = sequenceFile.files[0];

  if (!file) {
    setStatus("Pilih file terlebih dahulu.", true);
    return;
  }

  const formData = new FormData();
  formData.append("sequence_file", file);

  setLoading(true);
  setStatus("Menganalisis sekuens...", false);

  try {
    const response = await fetch("/analyze", {
      method: "POST",
      body: formData,
    });
    const payload = await response.json();

    if (!response.ok) {
      throw new Error(payload.error || "Analisis gagal.");
    }

    renderResults(payload);
    setStatus("Analisis selesai. CSV siap diunduh.", false);
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    setLoading(false);
  }
});

function setLoading(isLoading) {
  analyzeButton.disabled = isLoading;
  analyzeButton.textContent = isLoading ? "Analyzing..." : "▶ Analyze";
}

function setStatus(message, isError) {
  statusText.textContent = message;
  statusText.classList.toggle("error", isError);
}

function renderResults(payload) {
  renderSummary(payload.summary);
  renderTopThree(payload.top_three);
  renderTable(payload.results);
  drawChart(payload.top_three);

  downloadButton.classList.remove("disabled");
  downloadButton.href = payload.download_url;
  summarySection.classList.remove("hidden");
  resultSection.classList.remove("hidden");
  tableSection.classList.remove("hidden");
}

function renderSummary(summary) {
  document.querySelector("#totalSequences").textContent = summary.total_sequences;
  document.querySelector("#totalLength").textContent = summary.total_length;
  document.querySelector("#averageGc").textContent = `${summary.average_gc}%`;
  document.querySelector("#highestGc").textContent = `${summary.highest_gc}%`;
}

function renderTopThree(records) {
  topThreeList.innerHTML = records
    .map((record) => {
      return `
        <article class="top-item">
          <div class="top-item-head">
            <span class="rank-badge">${record.rank}</span>
            <span class="sequence-id" title="${escapeHtml(record.id)}">${escapeHtml(record.id)}</span>
            <span class="gc-score">${record.gc_content}%</span>
          </div>
          <p class="top-meta">length=${record.length} | A=${record.A} T=${record.T} G=${record.G} C=${record.C}</p>
          <p class="top-meta">${escapeHtml(record.sequence_preview)}</p>
        </article>
      `;
    })
    .join("");
}

function renderTable(records) {
  rowCount.textContent = `${records.length} baris`;
  resultTableBody.innerHTML = records
    .map((record) => {
      return `
        <tr>
          <td>${record.rank}</td>
          <td class="mono-cell">${escapeHtml(record.id)}</td>
          <td>${record.length}</td>
          <td>${record.A}</td>
          <td>${record.T}</td>
          <td>${record.G}</td>
          <td>${record.C}</td>
          <td>${record.N}</td>
          <td><strong>${record.gc_content}</strong></td>
          <td class="mono-cell">${escapeHtml(record.sequence_preview)}</td>
        </tr>
      `;
    })
    .join("");
}

function drawChart(records) {
  const context = chartCanvas.getContext("2d");
  const width = chartCanvas.width;
  const height = chartCanvas.height;
  const padding = { top: 28, right: 20, bottom: 92, left: 54 };
  const plotWidth = width - padding.left - padding.right;
  const plotHeight = height - padding.top - padding.bottom;
  const maxValue = Math.max(100, ...records.map((record) => Number(record.gc_content)));

  context.clearRect(0, 0, width, height);
  context.fillStyle = "#ffffff";
  context.fillRect(0, 0, width, height);

  context.strokeStyle = "#dfe7df";
  context.lineWidth = 1;
  context.fillStyle = "#60708a";
  context.font = "14px Inter, sans-serif";

  for (let tick = 0; tick <= 5; tick += 1) {
    const value = (maxValue / 5) * tick;
    const y = padding.top + plotHeight - (value / maxValue) * plotHeight;
    context.beginPath();
    context.moveTo(padding.left, y);
    context.lineTo(width - padding.right, y);
    context.stroke();
    context.fillText(`${Math.round(value)}%`, 10, y + 4);
  }

  const gap = 8;
  const barWidth = Math.max(16, (plotWidth - gap * (records.length - 1)) / records.length);

  records.forEach((record, index) => {
    const value = Number(record.gc_content);
    const barHeight = (value / maxValue) * plotHeight;
    const x = padding.left + index * (barWidth + gap);
    const y = padding.top + plotHeight - barHeight;

    const gradient = context.createLinearGradient(0, y, 0, padding.top + plotHeight);
    gradient.addColorStop(0, "#0b7fa3");
    gradient.addColorStop(1, "#8dc8ff");
    context.fillStyle = gradient;
    context.fillRect(x, y, barWidth, barHeight);

    context.fillStyle = "#10233f";
    context.font = "bold 12px Inter, sans-serif";
    context.fillText(`${value}%`, x, y - 8);

    context.save();
    context.translate(x + barWidth / 2, height - 20);
    context.rotate(-Math.PI / 4);
    context.fillStyle = "#60708a";
    context.font = "12px ui-monospace, monospace";
    context.fillText(`#${record.rank}`, 0, 0);
    context.restore();
  });

  context.strokeStyle = "#96b7a3";
  context.beginPath();
  context.moveTo(padding.left, padding.top);
  context.lineTo(padding.left, padding.top + plotHeight);
  context.lineTo(width - padding.right, padding.top + plotHeight);
  context.stroke();
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

