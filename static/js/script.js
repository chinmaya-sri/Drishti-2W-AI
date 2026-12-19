
const videoInput = document.getElementById("videoInput");
const analyzeBtn = document.getElementById("analyzeBtn");
const fileName = document.getElementById("fileName");
const statusBox = document.getElementById("status");
const resultsBox = document.getElementById("results");

const videoPreview = document.getElementById("videoPreview");
const videoPreviewContainer = document.getElementById("videoPreviewContainer");
const downloadReportBtn = document.getElementById("downloadReportBtn");

let previewURL = null;
let riskChart = null;
let latestResults = null;

// Video preview
videoInput.addEventListener("change", () => {
    const file = videoInput.files[0];

    if (previewURL) {
        URL.revokeObjectURL(previewURL);
        previewURL = null;
    }

    if (file) {
        previewURL = URL.createObjectURL(file);
        videoPreview.src = previewURL;
        videoPreviewContainer.hidden = false;
    } else {
        videoPreview.removeAttribute("src");
        videoPreviewContainer.hidden = true;
    }

    fileName.textContent = file
        ? `Selected: ${file.name}`
        : "No video selected";

    statusBox.textContent = "";
    resultsBox.innerHTML = "";
    downloadReportBtn.hidden = true;
    latestResults = null;

    if (riskChart) {
        riskChart.destroy();
        riskChart = null;
    }
});

// Analyze video
analyzeBtn.addEventListener("click", async () => {
    const file = videoInput.files[0];

    if (!file) {
        statusBox.textContent = "Please select a video first.";
        return;
    }

    const formData = new FormData();
    formData.append("video", file);

    analyzeBtn.disabled = true;
    statusBox.textContent = "AI analysis running. Please wait...";
    resultsBox.innerHTML = "";
    downloadReportBtn.hidden = true;

    if (riskChart) {
        riskChart.destroy();
        riskChart = null;
    }

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Analysis failed.");
        }

        const result = data.results;
        latestResults = result;

        statusBox.textContent = data.message;

        const objectEntries = Object.entries(result.object_counts);

        const maxCount = Math.max(
            1,
            ...objectEntries.map(([name, count]) => count)
        );

        // Calculate total object detections
        const totalDetections = objectEntries.reduce(
            (total, [name, count]) => total + count,
            0
        );

        // Find most frequently detected object
        const mostDetected = objectEntries.length
            ? objectEntries.reduce((a, b) => a[1] >= b[1] ? a : b)
            : null;

        // Display analysis results
        resultsBox.innerHTML = `

            <div class="result-card">
                <h3>Analysis Summary</h3>

                <p>Total Frames: ${result.total_frames}</p>
                <p>Processed Frames: ${result.processed_frames}</p>
                <p>Total Object Detections: ${totalDetections}</p>

                <p>
                    Most Frequently Detected:
                    ${mostDetected
                        ? `${mostDetected[0]} (${mostDetected[1]})`
                        : "None"}
                </p>

                <p>
                    HIGH Risk Frames:
                    ${result.risk_counts.HIGH}
                </p>
            </div>

            <div class="result-card">
                <h3>Risk Analysis</h3>

                <p>LOW: ${result.risk_counts.LOW}</p>
                <p>MEDIUM: ${result.risk_counts.MEDIUM}</p>
                <p>HIGH: ${result.risk_counts.HIGH}</p>

                <p class="risk-note">
                    Risk levels are experimental visual indicators,
                    not validated collision predictions.
                </p>
            </div>

            <div class="result-card">
                <h3>Detected Road Objects</h3>

                ${
                    objectEntries.length
                    ? objectEntries.map(([name, count]) => `
                        <div class="object-bar">

                            <p>${name}: ${count}</p>

                            <p class="confidence-label">
                                AI Confidence:
                                ${result.object_average_confidence?.[name] ?? "N/A"}%
                            </p>

                            <div class="bar-background">
                                <div class="bar-fill"
                                    style="width: ${(count / maxCount) * 100}%">
                                </div>
                            </div>

                        </div>
                    `).join("")
                    : "<p>No road objects detected.</p>"
                }
            </div>
        `;

        // Risk Distribution Chart
        const chartCanvas = document.getElementById("riskChart");

        riskChart = new Chart(chartCanvas, {
            type: "doughnut",

            data: {
                labels: ["LOW", "MEDIUM", "HIGH"],

                datasets: [{
                    data: [
                        result.risk_counts.LOW,
                        result.risk_counts.MEDIUM,
                        result.risk_counts.HIGH
                    ],

                    backgroundColor: [
                        "#00c853",
                        "#ffc107",
                        "#ff5252"
                    ],

                    borderWidth: 2
                }]
            },

            options: {
                responsive: true,

                plugins: {
                    legend: {
                        position: "bottom"
                    }
                }
            }
        });

        downloadReportBtn.hidden = false;

    } catch (error) {
        statusBox.textContent = error.message;

    } finally {
        analyzeBtn.disabled = false;
    }
});

// Download CSV report
downloadReportBtn.addEventListener("click", () => {

    if (!latestResults) {
        statusBox.textContent = "No analysis results available.";
        return;
    }

    const result = latestResults;

    const rows = [
        ["Drishti-2W AI Analysis Report"],
        ["Total Frames", result.total_frames],
        ["Processed Frames", result.processed_frames],
        [],
        ["Risk Level", "Frame Count"],
        ["LOW", result.risk_counts.LOW],
        ["MEDIUM", result.risk_counts.MEDIUM],
        ["HIGH", result.risk_counts.HIGH],
        [],
        ["Road Object", "Detection Count", "Average AI Confidence (%)"]
    ];

    Object.entries(result.object_counts).forEach(([name, count]) => {
        rows.push([
            name,
            count,
            result.object_average_confidence?.[name] ?? "N/A"
        ]);
    });

    const csvContent = rows
        .map(row =>
            row.map(value =>
                `"${String(value ?? "").replace(/"/g, '""')}"`
            ).join(",")
        )
        .join("\n");

    const blob = new Blob(
        [csvContent],
        { type: "text/csv;charset=utf-8;" }
    );

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = "Drishti-2W-AI-Analysis-Report.csv";

    document.body.appendChild(link);
    link.click();
    link.remove();

    URL.revokeObjectURL(url);
});

