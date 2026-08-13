/**
 * Client-side JavaScript for Emotion Detection Web Application
 * Handles AJAX requests, UI updates, and visual emotion dashboard rendering.
 */

let RunSentimentAnalysis = () => {
    let textInput = document.getElementById("textToAnalyze");
    let textToAnalyze = textInput ? textInput.value : "";
    let responseContainer = document.getElementById("system_response");
    let visualDashboard = document.getElementById("visual_dashboard");
    let analyzeBtn = document.getElementById("analyzeBtn");
    let btnSpinner = document.getElementById("btnSpinner");
    let btnText = document.getElementById("btnText");

    if (!textToAnalyze.trim()) {
        if (responseContainer) {
            responseContainer.innerHTML = "<span style='color: #F87171;'>⚠️ Please enter some text before analyzing.</span>";
        }
        if (visualDashboard) visualDashboard.style.display = "none";
        return;
    }

    // Show loading state
    if (btnSpinner) btnSpinner.style.display = "inline-block";
    if (btnText) btnText.textContent = "Analyzing...";
    if (analyzeBtn) analyzeBtn.disabled = true;

    let xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function() {
        if (this.readyState === 4) {
            // Restore button state
            if (btnSpinner) btnSpinner.style.display = "none";
            if (btnText) btnText.textContent = "Run Sentiment Analysis";
            if (analyzeBtn) analyzeBtn.disabled = false;

            if (this.status === 200) {
                let responseText = xhttp.responseText;
                // Preserve exact response text in system_response element for automated tests & text view
                if (responseContainer) {
                    responseContainer.innerHTML = responseText;
                }

                // Update Visual Dashboard
                updateVisualDashboard(responseText);
            } else {
                if (responseContainer) {
                    responseContainer.innerHTML = "<span style='color: #F87171;'>Error connecting to emotion detection server.</span>";
                }
                if (visualDashboard) visualDashboard.style.display = "none";
            }
        }
    };

    xhttp.open("GET", "emotionDetector?textToAnalyze=" + encodeURIComponent(textToAnalyze), true);
    xhttp.send();
};

/**
 * Parses raw server response string and renders interactive visual components.
 * @param {string} responseText 
 */
function updateVisualDashboard(responseText) {
    let visualDashboard = document.getElementById("visual_dashboard");
    if (!visualDashboard) return;

    if (responseText.includes("Invalid text")) {
        visualDashboard.style.display = "none";
        return;
    }

    // Emotion definitions with metadata & icons
    const emotionConfig = {
        joy: { icon: "😃", label: "Joy", class: "fill-joy", color: "#10B981", bg: "rgba(16, 185, 129, 0.15)", glow: "rgba(16, 185, 129, 0.4)" },
        sadness: { icon: "😢", label: "Sadness", class: "fill-sadness", color: "#3B82F6", bg: "rgba(59, 130, 246, 0.15)", glow: "rgba(59, 130, 246, 0.4)" },
        anger: { icon: "😡", label: "Anger", class: "fill-anger", color: "#EF4444", bg: "rgba(239, 68, 68, 0.15)", glow: "rgba(239, 68, 68, 0.4)" },
        fear: { icon: "😨", label: "Fear", class: "fill-fear", color: "#8B5CF6", bg: "rgba(139, 92, 246, 0.15)", glow: "rgba(139, 92, 246, 0.4)" },
        disgust: { icon: "🤢", label: "Disgust", class: "fill-disgust", color: "#F59E0B", bg: "rgba(245, 158, 11, 0.15)", glow: "rgba(245, 158, 11, 0.4)" }
    };

    let emotions = {};
    let dominantEmotion = null;

    // Parse scores using regex matching server response pattern
    Object.keys(emotionConfig).forEach(emotion => {
        let regex = new RegExp(`'${emotion}':\\s*([0-9\\.]+)`, 'i');
        let match = responseText.match(regex);
        if (match && match[1]) {
            emotions[emotion] = parseFloat(match[1]);
        } else {
            emotions[emotion] = 0;
        }
    });

    let dominantMatch = responseText.match(/dominant emotion is ([a-zA-Z]+)/i);
    if (dominantMatch && dominantMatch[1]) {
        dominantEmotion = dominantMatch[1].toLowerCase().trim();
    }

    if (!dominantEmotion || !emotionConfig[dominantEmotion]) {
        visualDashboard.style.display = "none";
        return;
    }

    // Render Dominant Spotlight Card
    let dominantMeta = emotionConfig[dominantEmotion] || { icon: "📊", label: dominantEmotion, color: "#8B5CF6", bg: "rgba(139, 92, 246, 0.15)", glow: "rgba(139, 92, 246, 0.4)" };
    
    let spotlightEl = document.getElementById("dominant_spotlight");
    if (spotlightEl) {
        spotlightEl.style.setProperty('--dominant-color', dominantMeta.color);
        spotlightEl.style.setProperty('--dominant-bg', dominantMeta.bg);
        spotlightEl.style.setProperty('--dominant-glow', dominantMeta.glow);

        spotlightEl.innerHTML = `
            <div class="dominant-info">
                <div class="dominant-icon-box">${dominantMeta.icon}</div>
                <div>
                    <div class="dominant-meta-title">Dominant Emotion Detected</div>
                    <div class="dominant-meta-name">${dominantMeta.label}</div>
                </div>
            </div>
            <div class="dominant-badge">Primary Sentiment</div>
        `;
    }

    // Render Grid Cards
    let gridEl = document.getElementById("emotions_grid");
    if (gridEl) {
        gridEl.innerHTML = "";
        Object.keys(emotionConfig).forEach(key => {
            let score = emotions[key] || 0;
            let percent = (score * 100).toFixed(1);
            let meta = emotionConfig[key];

            let card = document.createElement("div");
            card.className = "emotion-card";
            card.innerHTML = `
                <div class="emotion-card-header">
                    <span class="emotion-card-name">
                        <span>${meta.icon}</span>
                        <span>${meta.label}</span>
                    </span>
                    <span class="emotion-card-score">${percent}%</span>
                </div>
                <div class="progress-track">
                    <div class="progress-fill ${meta.class}" style="width: 0%"></div>
                </div>
            `;
            gridEl.appendChild(card);

            // Animate progress bar fill after DOM append
            setTimeout(() => {
                let fill = card.querySelector(".progress-fill");
                if (fill) fill.style.width = Math.max(percent, 2) + "%";
            }, 50);
        });
    }

    visualDashboard.style.display = "block";
}

/**
 * Utility to set sample input text into the textarea
 * @param {string} text 
 */
function setSampleText(text) {
    let input = document.getElementById("textToAnalyze");
    if (input) {
        input.value = text;
        updateCharCounter();
        input.focus();
    }
}

/**
 * Updates character count indicator
 */
function updateCharCounter() {
    let input = document.getElementById("textToAnalyze");
    let counter = document.getElementById("charCounter");
    if (input && counter) {
        counter.textContent = `${input.value.length} chars`;
    }
}

// Attach keyboard shortcuts and input listeners on load
document.addEventListener("DOMContentLoaded", () => {
    let input = document.getElementById("textToAnalyze");
    if (input) {
        input.addEventListener("input", updateCharCounter);
        input.addEventListener("keydown", (e) => {
            if ((e.ctrlKey || e.metaKey) && e.key === "Enter") {
                e.preventDefault();
                RunSentimentAnalysis();
            }
        });
    }
});
