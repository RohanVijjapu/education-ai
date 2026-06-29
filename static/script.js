async function askAI(){

    const query = document.getElementById("query").value;
    const mode = document.getElementById("mode").value;

    const resultDiv = document.getElementById("result");

    resultDiv.innerHTML = "Thinking...";

    const formData = new FormData();
    formData.append("query", query);
    formData.append("mode", mode);

    try {
        const response = await fetch("./ask", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Server error');
        }

        if (mode === "combined") {
            resultDiv.innerHTML = `
                <h2>Concept Teacher</h2>
                <p>${data.teacher_response}</p>

                <hr>

                <h2>Problem Solver</h2>
                <p>${data.solver_response}</p>
            `;
        } else {
            resultDiv.innerHTML = `
                <h2>${data.mode}</h2>
                <p>${data.response}</p>
            `;
        }
    } catch (error) {
        const fallback = mode === "combined"
            ? `
                <h2>Concept Teacher</h2>
                <p>Demo explanation for "${query || 'your topic'}": break the concept into simple parts and give a short example.</p>

                <hr>

                <h2>Problem Solver</h2>
                <p>Demo step-by-step guidance: identify the goal, note the known facts, and solve the problem one step at a time.</p>
            `
            : `
                <h2>${mode === 'solver' ? 'Problem Solver' : 'Concept Teacher'}</h2>
                <p>Demo response for "${query || 'your topic'}": the app is running in a static GitHub Pages view, so this fallback answer is being shown instead of the live AI backend.</p>
            `;

        resultDiv.innerHTML = fallback;
    }
}
