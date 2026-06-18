async function generateParaphrases() {

    const text = document.getElementById(
        "inputText"
    ).value;

    const resultDiv = document.getElementById(
        "results"
    );

    resultDiv.innerHTML =
        "<p>Generating paraphrases...</p>";

    try {

        const response = await fetch(

            "http://127.0.0.1:8000/paraphrase",

            {
                method: "POST",

                headers: {
                    "Content-Type":
                    "application/json"
                },

                body: JSON.stringify({
                    text: text
                })
            }
        );

        const data = await response.json();

        resultDiv.innerHTML = "";

        data.results.forEach(item => {

            resultDiv.innerHTML += `

                <div class="card">

                    <h2>
                    Paraphrased Text
                    </h2>

                    <p>
                    ${item.paraphrased_text}
                    </p>

                    <h3>
                    Plagiarism Score:
                    ${item.plagiarism_score}
                    </h3>

                    <h3>
                    Risk Level:
                    ${item.risk_level}
                    </h3>

                </div>

                <hr>
            `;
        });

    } catch (error) {

        resultDiv.innerHTML =

        "<h2 style='color:red;'>Backend connection failed</h2>";

        console.log(error);
    }
}