async function sendMessage() {
    const input = document.getElementById("message");
    const message = input.value.trim();

    if (message === "") {
        return;
    }

    const chatBox = document.getElementById("chat-box");

    const userMessage = document.createElement("div");
    userMessage.className = "message user-message";
    userMessage.textContent = message;

    chatBox.appendChild(userMessage);
    input.value = "";

    const botMessage = document.createElement("div");
    botMessage.className = "message bot-message";
    botMessage.textContent = "Thinking...";

    chatBox.appendChild(botMessage);

    try {
        const response = await fetch(
            `http://127.0.0.1:8000/chat?message=${encodeURIComponent(message)}`
        );

        const data = await response.json();

        botMessage.textContent = data.response;
    } catch (error) {
        botMessage.textContent = "Sorry, I couldn't connect to the server.";
    }

    chatBox.scrollTop = chatBox.scrollHeight;

}

function handleKey(event) {
        if (event.key === "Enter") {
            sendMessage();
        }
      }
      function clearChat() {
    const chatBox = document.getElementById("chat-box");

    chatBox.innerHTML = `
        <div class="message bot-message">
            Hello! How can I help you with student services?
        </div>
    `;
}