
// ===============================
// PHISHING AWARENESS QUIZ
// ===============================

const questions = [
    {
        question: "Your account will be suspended! Verify immediately using this unknown link.",
        answer: true,
        explanation: "Urgent language and unexpected verification links are warning signs."
    },
    {
        question: "Your teacher sends an assignment from their usual school email address.",
        answer: false,
        explanation: "This appears ordinary, but always verify unexpected attachments or unusual requests."
    },
    {
        question: "A message asks you to share your OTP to receive a prize.",
        answer: true,
        explanation: "Never share OTPs. Prize claims can be used to trick people."
    },
    {
        question: "A familiar company sends an unexpected message asking you to log in through a shortened link.",
        answer: true,
        explanation: "A familiar company name does not guarantee a message is genuine."
    }
];

let currentQuestion = 0;
let score = 0;

function showQuestion() {
    const questionElement = document.getElementById("question");

    if (!questionElement) return;

    questionElement.textContent = questions[currentQuestion].question;

    document.getElementById("feedback").textContent = "";
    document.getElementById("next-btn").style.display = "none";

    document.querySelectorAll(".quiz-options button").forEach(button => {
        button.disabled = false;
    });
}

function checkAnswer(userAnswer) {
    const correctAnswer = questions[currentQuestion].answer;
    const feedback = document.getElementById("feedback");

    if (userAnswer === correctAnswer) {
        score++;
        feedback.textContent = "Correct! " + questions[currentQuestion].explanation;
    } else {
        feedback.textContent = "Not quite. " + questions[currentQuestion].explanation;
    }

    document.querySelectorAll(".quiz-options button").forEach(button => {
        button.disabled = true;
    });

    document.getElementById("next-btn").style.display = "inline-block";
}

function nextQuestion() {
    currentQuestion++;

    if (currentQuestion < questions.length) {
        showQuestion();
    } else {
        document.getElementById("quiz-container").innerHTML = `
            <h3>Quiz Completed!</h3>
            <p>Your Score: ${score}/${questions.length}</p>
            <button onclick="restartQuiz()">Try Again</button>
        `;
    }
}

function restartQuiz() {
    currentQuestion = 0;
    score = 0;

    document.getElementById("quiz-container").innerHTML = `
        <h3 id="question"></h3>
        <div class="quiz-options">
            <button onclick="checkAnswer(false)">Legitimate Message</button>
            <button onclick="checkAnswer(true)">Potential Phishing</button>
        </div>
        <p id="feedback"></p>
        <button id="next-btn" onclick="nextQuestion()" style="display:none;">
            Next Question
        </button>
        <p id="quiz-score"></p>
    `;

    showQuestion();
}

showQuestion();


// ===============================
// RISK DISTRIBUTION CHART
// ===============================

const chartCanvas = document.getElementById("riskChart");

if (chartCanvas && typeof Chart !== "undefined") {

    const chartDataElement = document.getElementById("chart-data");

    if (chartDataElement) {

        const chartData = JSON.parse(chartDataElement.textContent);

        new Chart(chartCanvas, {
            type: "doughnut",

            data: {
                labels: chartData.labels,

                datasets: [{
                    data: chartData.values,
                    backgroundColor: [
                        "#22c55e",
                        "#f59e0b",
                        "#ef4444"
                    ],
                    borderWidth: 2,
                    borderColor: "#172554"
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        position: "bottom",
                        labels: {
                            color: "#ffffff",
                            padding: 20
                        }
                    },

                    title: {
                        display: true,
                        text: "Scan Risk Overview",
                        color: "#ffffff"
                    }
                }
            }
        });
    }
}


// ===============================
// SCAN HISTORY FILTERS
// ===============================

function filterHistory() {

    const search = document.getElementById("history-search");
    const typeFilter = document.getElementById("type-filter");
    const riskFilter = document.getElementById("risk-filter");
    const rows = document.querySelectorAll(".history-row");

    if (!search || !typeFilter || !riskFilter) return;

    const searchValue = search.value.toLowerCase();
    const selectedType = typeFilter.value;
    const selectedRisk = riskFilter.value;

    let visibleCount = 0;

    rows.forEach(row => {

        const input = row.querySelector(".history-input").textContent.toLowerCase();
        const type = row.querySelector(".history-type").textContent.toLowerCase();
        const risk = row.querySelector(".history-risk").textContent.toLowerCase();

        const matchesSearch = input.includes(searchValue);
        const matchesType = selectedType === "all" || type === selectedType;
        const matchesRisk = selectedRisk === "all" || risk === selectedRisk;

        if (matchesSearch && matchesType && matchesRisk) {
            row.style.display = "";
            visibleCount++;
        } else {
            row.style.display = "none";
        }
    });

    const count = document.getElementById("history-count");
    const noResults = document.getElementById("no-history-results");

    if (count) {
        count.textContent = "Showing " + visibleCount + " scan(s)";
    }

    if (noResults) {
        noResults.style.display = visibleCount === 0 ? "block" : "none";
    }
}

function clearHistoryFilters() {

    const search = document.getElementById("history-search");
    const typeFilter = document.getElementById("type-filter");
    const riskFilter = document.getElementById("risk-filter");

    if (!search || !typeFilter || !riskFilter) return;

    search.value = "";
    typeFilter.value = "all";
    riskFilter.value = "all";

    filterHistory();
}


// ===============================
// EMAIL HISTORY VIEW MORE
// ===============================

function setupEmailHistory() {

    const emailEntries = document.querySelectorAll(".history-email-content");

    emailEntries.forEach(entry => {

        const preview = entry.querySelector(".history-email-preview");
        const fullContent = entry.querySelector(".history-email-full");
        const toggleButton = entry.querySelector(".history-toggle");

        if (!preview || !fullContent || !toggleButton) return;

        // Check whether the email actually exceeds the preview height.
        const isLongEmail = preview.scrollHeight > preview.clientHeight + 2;

        // Short emails do not need a View More button.
        if (!isLongEmail) {
            toggleButton.hidden = true;
            return;
        }

        toggleButton.hidden = false;

        toggleButton.addEventListener("click", function () {

            const isExpanded = !fullContent.hidden;

            if (isExpanded) {
                fullContent.hidden = true;
                preview.hidden = false;
                toggleButton.textContent = "View More";
            } else {
                preview.hidden = true;
                fullContent.hidden = false;
                toggleButton.textContent = "View Less";
            }
        });
    });
}


// ===============================
// INPUT RETENTION AND RESULT RESET
// ===============================

function setupScannerInputs() {

    const urlInput = document.getElementById("url-input");
    const emailInput = document.getElementById("email-input");

    const urlResult = document.getElementById("url-result");
    const emailResult = document.getElementById("email-result");

    // Hide the previous URL result when the input changes.
    if (urlInput && urlResult) {
        urlInput.addEventListener("input", function () {
            urlResult.style.display = "none";
        });
    }

    // Hide the previous email result when the email is edited.
    if (emailInput && emailResult) {
        emailInput.addEventListener("input", function () {
            emailResult.style.display = "none";
        });
    }
}


// ===============================
// PAGE INITIALIZATION
// ===============================

document.addEventListener("DOMContentLoaded", function () {

    const search = document.getElementById("history-search");
    const typeFilter = document.getElementById("type-filter");
    const riskFilter = document.getElementById("risk-filter");

    if (search) search.addEventListener("input", filterHistory);
    if (typeFilter) typeFilter.addEventListener("change", filterHistory);
    if (riskFilter) riskFilter.addEventListener("change", filterHistory);

    setupEmailHistory();
    setupScannerInputs();

    filterHistory();
});
