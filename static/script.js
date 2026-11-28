const chatbox = document.getElementById("chatbox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const loading = document.getElementById("loading");

let sending = false;
let history = [];   // conversation memory sent to the server

function addMessage(text, type) {
    const div = document.createElement("div");
    div.className = "message " + type;
    div.textContent = text;
    chatbox.appendChild(div);
    chatbox.scrollTop = chatbox.scrollHeight;
}

async function sendMessage(text) {
    const message = (text !== undefined ? text : userInput.value).trim();
    if (!message || sending) return;

    sending = true;
    addMessage(message, "user");
    userInput.value = "";
    sendBtn.disabled = true;
    loading.style.display = "block";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: message, history: history })
        });

        if (!response.ok) throw new Error("Server error");

        const data = await response.json();
        addMessage(data.text, "bot");

        history.push({ role: "user", content: message });
        history.push({ role: "assistant", content: data.text });
        history = history.slice(-10);

    } catch (error) {
        console.error(error);
        addMessage("Sorry! Unable to connect to FoodBot. Please check whether the Flask server is running.", "bot");
    } finally {
        sending = false;
        sendBtn.disabled = false;
        loading.style.display = "none";
        userInput.focus();
    }
}

document.addEventListener("DOMContentLoaded", () => {
    addMessage(
        "Hello! 👋 Welcome to FoodBot.\n\nAsk me anything about food:\n" +
        "🥘 Recipes from your ingredients\n🥗 Vegetarian / non-veg ideas\n" +
        "⏱️ Cooking time and steps\n\nTell me what ingredients you have!",
        "bot"
    );

    sendBtn.addEventListener("click", () => sendMessage());

    userInput.addEventListener("keydown", event => {
        if (event.key === "Enter") {
            event.preventDefault();
            sendMessage();
        }
    });

    document.querySelectorAll(".suggestions button").forEach(btn => {
        btn.addEventListener("click", () => sendMessage(btn.dataset.msg));
    });

    userInput.focus();
});
