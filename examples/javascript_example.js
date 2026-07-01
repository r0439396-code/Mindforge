const API_URL = "http://localhost:5000/api";

async function makeRequest(endpoint, data) {
    const response = await fetch(`${API_URL}${endpoint}`, {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    return await response.json();
}

async function runExamples() {
    console.log("1. Chat API");
    console.log(await makeRequest('/chat', {message: "Hello!"}));
    
    console.log("\n2. Classification");
    console.log(await makeRequest('/classify', {text: "Amazing!"}));
    
    console.log("\n3. Prediction");
    console.log(await makeRequest('/predict', {data: [1, 2, 3]}));
    
    console.log("\n✅ Done!");
}

runExamples();