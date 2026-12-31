
const API_URL = "http://127.0.0.1:8000/analyze";

const form = document.getElementById("analyzeForm");
const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("fileName");
const jobDescription = document.getElementById("jobDescription");
const analyzeBtn = document.getElementById("analyzeBtn");
const message = document.getElementById("message");

const resultsSection = document.getElementById("results");

let latestReport = null;

// Show selected PDF name
resumeInput.addEventListener("change", () => {
    const file = resumeInput.files[0];

    fileName.textContent = file
        ? `Selected: ${file.name}`
        : "No file selected";
});

// Display skill tags safely
function displaySkills(elementId, skills) {
    const container = document.getElementById(elementId);
    container.replaceChildren();

    if (!skills || skills.length === 0) {
        container.textContent = "No skills found.";
        return;
    }

    skills.forEach(skill => {
        const tag = document.createElement("span");
        tag.className = "skill-tag";
        tag.textContent = skill;
        container.appendChild(tag);
    });
}

// Generate improvement recommendations
function showRecommendations(missingSkills) {
    const container = document.getElementById("recommendations");
    container.replaceChildren();

    if (!missingSkills.length) {
        const item = document.createElement("div");
        item.className = "recommendation-item";
        item.textContent =
            "All detected required skills matched. Keep updating your resume with relevant projects and experience.";
        container.appendChild(item);
        return;
    }

    missingSkills.forEach(skill => {
        const item = document.createElement("div");
        item.className = "recommendation-item";
        item.textContent =
            `Consider learning or demonstrating ${skill} through a practical project.`;
        container.appendChild(item);
    });
}

// Display analysis results
function displayResults(data) {
    const analysis = data.analysis;
    const score = analysis.match_score;

    document.getElementById("score").textContent = `${score}%`;

    document.getElementById("scoreCircle").style.background =
        `conic-gradient(#a78bfa ${score}%, #282b43 ${score}%)`;

    document.getElementById("scoreHeading").textContent =
        score >= 70 ? "Excellent Match!" :
        score >= 40 ? "Good Start!" :
        "Room for Improvement";

    document.getElementById("scoreMessage").textContent =
        score >= 70
            ? "Your resume matches many of the required skills."
            : score >= 40
            ? "Improve your missing skills to strengthen your profile."
            : "Consider developing more of the required skills.";

    document.getElementById("matchedCount").textContent =
        analysis.matched_skills.length;

    document.getElementById("missingCount").textContent =
        analysis.missing_skills.length;

    document.getElementById("totalCount").textContent =
        analysis.required_skills.length;

    displaySkills("matchedSkills", analysis.matched_skills);
    displaySkills("missingSkills", analysis.missing_skills);
    displaySkills("resumeSkills", analysis.resume_skills);

    showRecommendations(analysis.missing_skills);

    latestReport = {
        filename: data.filename,
        analysis: analysis
    };

    resultsSection.classList.remove("hidden");

    resultsSection.scrollIntoView({
        behavior: "smooth"
    });
}

// Submit resume to FastAPI
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const resume = resumeInput.files[0];
    const description = jobDescription.value.trim();

    if (!resume) {
        message.textContent = "Please select your PDF resume.";
        return;
    }

    if (!resume.name.toLowerCase().endsWith(".pdf")) {
        message.textContent = "Only PDF files are supported.";
        return;
    }

    if (!description) {
        message.textContent = "Please enter a job description.";
        return;
    }

    const formData = new FormData();

    formData.append("resume", resume);
    formData.append("job_description", description);

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analyzing...";
    message.textContent = "Analyzing your resume. Please wait...";

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Analysis failed.");
        }

        displayResults(data);

        message.textContent = "Analysis completed successfully!";

    } catch (error) {
        message.textContent = `Error: ${error.message}`;
    } finally {
        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "✦ Analyze My Resume";
    }
});

// Download report as a text file
document.getElementById("downloadBtn").addEventListener("click", () => {
    if (!latestReport) {
        alert("Please analyze a resume first.");
        return;
    }

    const analysis = latestReport.analysis;

    const report = `
RESUMEAI - RESUME ANALYSIS REPORT
=================================

Resume: ${latestReport.filename}

MATCH SCORE: ${analysis.match_score}%

MATCHED SKILLS:
${analysis.matched_skills.join(", ") || "None"}

MISSING SKILLS:
${analysis.missing_skills.join(", ") || "None"}

ALL REQUIRED SKILLS:
${analysis.required_skills.join(", ") || "None"}

SKILLS DETECTED IN RESUME:
${analysis.resume_skills.join(", ") || "None"}

Generated by ResumeAI.
    `;

    const blob = new Blob([report], {
        type: "text/plain"
    });

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;
    link.download = "ResumeAI_Analysis_Report.txt";

    link.click();

    URL.revokeObjectURL(url);
});
