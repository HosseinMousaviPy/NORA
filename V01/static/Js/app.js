// ELEMENTS

let currentChatId = 1;

const chatHistory =document.getElementById("chatHistory");

const chatBox = document.getElementById("chatBox");
const messageInput = document.getElementById("messageInput");
const sendBtn = document.getElementById("sendBtn");

const settingsBtn = document.getElementById("settingsBtn");
const settingsModal = document.getElementById("settingsModal");
const closeSettingsBtn = document.getElementById("closeSettingsBtn");
const saveSettingsBtn = document.getElementById("saveSettingsBtn");

const themeSelect = document.getElementById("themeSelect");
const languageSelect = document.getElementById("languageSelect");
const fontSizeSelect = document.getElementById("fontSizeSelect");
const accentColorSelect = document.getElementById("accentColorSelect");

const newChatBtn = document.getElementById("newChatBtn");
const historyBtn = document.getElementById("historyBtn");
const favoritesBtn = document.getElementById("favoritesBtn");
const profileBtn = document.getElementById("profileBtn");


// SETTINGS

settingsBtn.addEventListener("click", () => {
    settingsModal.style.display = "flex";
});

closeSettingsBtn.addEventListener("click", () => {
    settingsModal.style.display = "none";
});

window.addEventListener("click", (e) => {
    if (e.target === settingsModal) {
        settingsModal.style.display = "none";
    }
});

saveSettingsBtn.addEventListener("click", () => {

    localStorage.setItem("theme", themeSelect.value);
    localStorage.setItem("language", languageSelect.value);
    localStorage.setItem("fontSize", fontSizeSelect.value);
    localStorage.setItem("accentColor", accentColorSelect.value);

    applySettings();

    settingsModal.style.display = "none";
});

function applySettings() {

    const theme =
        localStorage.getItem("theme") || "dark";

    const fontSize =
        localStorage.getItem("fontSize") || "16";

    const accent =
        localStorage.getItem("accentColor") || "#32ff9d";

    if (theme === "light") {
        document.body.classList.add("light");
    } else {
        document.body.classList.remove("light");
    }

    document.body.style.fontSize = fontSize + "px";

    document.documentElement
        .style
        .setProperty("--green", accent);

    themeSelect.value = theme;
    fontSizeSelect.value = fontSize;
    accentColorSelect.value = accent;
}


// CHAT

async function sendMessage() {

    const text = messageInput.value.trim();

    if (!text) return;

    addMessage(text, "user");

    messageInput.value = "";

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
            message: text,
            chat_id: currentChatId
            })


        });

        const data = await response.json();

        addMessage(data.reply, "bot");

    }

    catch (error) {

        addMessage(
            "Connection error.",
            "bot"
        );

        console.log(error);
    }
}

function addMessage(text, sender) {

    const div = document.createElement("div");

    div.className =
        sender === "user"
        ? "user-message"
        : "bot-message";

    div.innerHTML = text;

    chatBox.appendChild(div);

    chatBox.scrollTop =
        chatBox.scrollHeight;
}


// SIDEBAR BUTTONS

newChatBtn.addEventListener("click", async () => {

    if(!confirm("Start a new chat?"))
        return;

    const response = await fetch(
        "/new_chat",
        {
            method: "POST"
        }
    );

    const data = await response.json();

    currentChatId = data.chat_id;

    chatBox.innerHTML = `
        <div class="bot-message">
            سلام حسین 👋<br>
            چت جدید شروع شد.
        </div>
    `;

    loadChats();

});

historyBtn.addEventListener("click", () => {

    loadChats();

});

favoritesBtn.addEventListener("click", () => {

    alert("Favorites feature coming soon.");

});

profileBtn.addEventListener("click", () => {

    alert(
        "User: حسین\nCompany: HonAI\nAssistant: NORA"
    );

});


// EVENTS

sendBtn.addEventListener(
    "click",
    sendMessage
);

messageInput.addEventListener(
    "keydown",
    (e) => {

        if(e.key === "Enter"){
            sendMessage();
        }

    }
);


// STARTUP

window.addEventListener(
    "load",
    applySettings
);

id="e5mj2i"
console.log("JS LOADED");

sendBtn.addEventListener("click", () => {
    alert("BUTTON WORKS");
});

async function loadChats(){

    const response = await fetch("/get_chats");

    const chats = await response.json();

    chatHistory.innerHTML = "";

    chats.forEach(chat => {

        const btn = document.createElement("button");

        btn.className = "history-item";

        btn.innerHTML = `
            <span>
                <i class="fa-solid fa-message"></i>
                ${chat[1]}
            </span>

            <i class="fa-solid fa-trash delete-chat"></i>
        `;

        // باز کردن چت
        btn.addEventListener("click", () => {

            document
                .querySelectorAll(".history-item")
                .forEach(el =>
                    el.classList.remove("active-chat")
                );

            btn.classList.add("active-chat");

            openChat(chat[0]);

        });

        // حذف چت
        btn.querySelector(".delete-chat")
            .addEventListener("click", async (e) => {

                e.stopPropagation();

                if(!confirm("Delete this chat?"))
                    return;

                await fetch(
                    `/delete_chat/${chat[0]}`,
                    {
                        method: "DELETE"
                    }
                );

                // اگر چت فعلی حذف شد
                if(currentChatId === chat[0]){

                    chatBox.innerHTML = `
                        <div class="bot-message">
                            چت حذف شد 🗑️
                        </div>
                    `;

                    currentChatId = 1;
                }

                loadChats();

            });

        chatHistory.appendChild(btn);

    });

}


window.addEventListener(
    "load",
    () => {

        applySettings();

        loadChats();

    }
);


async function openChat(chatId){

    currentChatId = chatId;

    const response =
        await fetch(`/load_chat/${chatId}`);

    const messages =
        await response.json();

    chatBox.innerHTML = "";

    messages.forEach(msg => {

        addMessage(
            msg[1],
            msg[0]
        );

    });

}


if ("serviceWorker" in navigator) {

    window.addEventListener("load", () => {

        navigator.serviceWorker
            .register("/static/sw.js")
            .then(() => {
                console.log("PWA Ready");
            });

    });

}
