/* ==================================
   VIDYORA JAVASCRIPT
================================== */


/* ==================================
   AI FEATURES
================================== */


async function runAI(task, inputId, languageId) {


    const text = document.getElementById(inputId).value.trim();

    const language = document.getElementById(languageId).value;

    const resultBox = document.getElementById(task + "Result");


    // Validate input

    if (!text) {

        alert("Please enter some text first!");

        return;

    }


    // Show loading message

    resultBox.style.display = "block";

    resultBox.innerText = "✨ Your AI response is being generated...";


    try {


        // Send request to Flask backend

        const response = await fetch("/api/ai", {


            method: "POST",


            headers: {

                "Content-Type": "application/json"

            },


            body: JSON.stringify({

                task: task,

                text: text,

                language: language

            })


        });


        const data = await response.json();


        if (!response.ok) {

            throw new Error(data.error || "Something went wrong.");

        }


        // Display AI response

        resultBox.innerText = data.result;


    }


    catch (error) {


        resultBox.innerText = "⚠️ " + error.message;


    }


}


/* ==================================
   ANALYTICS DASHBOARD
================================== */


let chartInstance = null;


async function loadAnalytics() {


    try {


        const response = await fetch("/api/analytics");


        if (!response.ok) {

            throw new Error("Analytics request failed.");

        }


        const data = await response.json();


        const labels = [

            "Translation",

            "Lessons",

            "AI Tutor",

            "Quizzes"

        ];


        const values = [

            data.translate,

            data.lesson,

            data.ask,

            data.quiz

        ];


        const ctx = document.getElementById("analyticsChart");


        // Remove previous chart

        if (chartInstance) {

            chartInstance.destroy();

        }


        // Create new chart

        chartInstance = new Chart(ctx, {


            type: "bar",


            data: {


                labels: labels,


                datasets: [{

                    label: "Learning Activities",

                    data: values,

                    backgroundColor: [

                        "#6854d9",

                        "#9c87ec",

                        "#c3b5f4",

                        "#8170db"

                    ],

                    borderRadius: 10,

                    borderSkipped: false

                }]


            },


            options: {


                responsive: true,

                maintainAspectRatio: true,


                plugins: {

                    legend: {

                        display: false

                    }

                },


                scales: {


                    y: {

                        beginAtZero: true,

                        ticks: {

                            precision: 0

                        }

                    }


                }


            }


        });


    }


    catch (error) {


        alert("Unable to load analytics. Please try again.");


    }


}


/* ==================================
   DARK AND LIGHT MODE
================================== */


function toggleTheme() {


    const body = document.body;

    const button = document.getElementById("themeToggle");


    // Switch theme

    body.classList.toggle("dark-theme");


    const isDark = body.classList.contains("dark-theme");


    // Change icon

    button.innerText = isDark ? "☀️" : "🌙";


    // Save preference

    localStorage.setItem(

        "selectedTheme",

        isDark ? "dark" : "light"

    );


}


/* ==================================
   LOAD SAVED THEME
================================== */


window.addEventListener("DOMContentLoaded", function() {


    const savedTheme = localStorage.getItem("selectedTheme");


    const button = document.getElementById("themeToggle");


    if (savedTheme === "dark") {


        document.body.classList.add("dark-theme");


        button.innerText = "☀️";


    }


    else {


        button.innerText = "🌙";


    }


});


/* ==================================
   END OF VIDYORA JAVASCRIPT
================================== */