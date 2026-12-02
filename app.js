
const chatForm = document.getElementById("chatForm");
const userInput = document.getElementById("userInput");
const chatMessages = document.getElementById("chatMessages");
const sendBtn = document.getElementById("sendBtn");
const languageBtn = document.getElementById("languageBtn");

let currentLanguage = "fa";

function addMessage(text, type) {
    const message = document.createElement("div");
    message.className = `message ${type}-message`;

    const bubble = document.createElement("div");
    bubble.className = "bubble";
    bubble.textContent = text;

    message.appendChild(bubble);
    chatMessages.appendChild(message);

    scrollToBottom();
}

function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function formatPrice(price) {
    return new Intl.NumberFormat(
        currentLanguage === "fa" ? "fa-IR" : "en-US"
    ).format(price) + (
        currentLanguage === "fa" ? " تومان" : " Toman"
    );
}

function showProducts(recommendations) {
    if (!recommendations || recommendations.length === 0) {
        return;
    }

    const list = document.createElement("div");
    list.className = "product-list";

    recommendations.forEach(item => {
        const product = item.product;
        const card = document.createElement("article");
        card.className = "product-card";

        const placeholder = document.createElement("div");
        placeholder.className = "product-placeholder";
        placeholder.textContent = "🛍️";

        const name = document.createElement("h3");
        name.textContent = product.name;

        const brand = document.createElement("div");
        brand.className = "brand-name";
        brand.textContent = product.brand || "";

        const price = document.createElement("div");
        price.className = "product-price";
        price.textContent = formatPrice(product.price);

        const score = document.createElement("div");
        score.className = "product-score";
        score.textContent = (
            currentLanguage === "fa"
                ? `تطبیق ${item.score}٪`
                : `${item.score}% Match`
        );

        const reasons = document.createElement("ul");
        reasons.className = "product-reasons";

        (item.reasons || []).forEach(reason => {
            const li = document.createElement("li");
            li.textContent = reason;
            reasons.appendChild(li);
        });

        card.append(
            placeholder,
            name,
            brand,
            price,
            score,
            reasons
        );

        list.appendChild(card);
    });

    chatMessages.appendChild(list);
    scrollToBottom();
}

function showTyping() {
    const typing = document.createElement("div");
    typing.className = "typing";
    typing.id = "typingIndicator";

    typing.textContent = currentLanguage === "fa"
        ? "دستیار هوشمند در حال بررسی درخواست شماست..."
        : "AI is analyzing your request...";

    chatMessages.appendChild(typing);
    scrollToBottom();
}

function hideTyping() {
    document.getElementById("typingIndicator")?.remove();
}

async function sendMessage(message) {
    if (!message.trim()) return;

    addMessage(message, "user-message");

    userInput.value = "";
    sendBtn.disabled = true;

    showTyping();

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Server error"
            );
        }

        hideTyping();

        addMessage(data.answer, "assistant-message");

        showProducts(data.recommendations);

    } catch (error) {
        hideTyping();

        addMessage(
            currentLanguage === "fa"
                ? "ارتباط با سرور برقرار نشد. لطفاً اجرای بک‌اند و Ollama را بررسی کن."
                : "Could not connect to the server. Please check the backend and Ollama.",
            "assistant-message"
        );

        console.error(error);

    } finally {
        sendBtn.disabled = false;
        userInput.focus();
    }
}

chatForm.addEventListener("submit", function(event) {
    event.preventDefault();
    sendMessage(userInput.value);
});

document.querySelectorAll(".suggestion").forEach(button => {
    button.addEventListener("click", () => {
        sendMessage(button.dataset.message);
    });
});

// تغییر زبان فارسی و انگلیسی
languageBtn.addEventListener("click", () => {
    currentLanguage = currentLanguage === "fa" ? "en" : "fa";

    document.documentElement.lang = currentLanguage;
    document.documentElement.dir =
        currentLanguage === "fa" ? "rtl" : "ltr";

    document.body.dir = document.documentElement.dir;

    languageBtn.textContent =
        currentLanguage === "fa" ? "EN" : "FA";

    document.querySelectorAll("[data-fa]").forEach(element => {
        element.textContent =
            element.dataset[currentLanguage];
    });

    userInput.placeholder =
        userInput.dataset[`${currentLanguage}Placeholder`];

    document.querySelectorAll(".suggestion").forEach(button => {
        if (currentLanguage === "en") {
            button.textContent = {
                "یک هدفون برای موسیقی تا ۵ میلیون تومان می‌خواهم":
                    "🎧 Headphones under 5M",
                "یک وسیله کاربردی برای خانه پیشنهاد بده":
                    "🏠 Home essentials",
                "یک کتاب برنامه‌نویسی خوب می‌خواهم":
                    "📚 Programming book"
            }[button.dataset.message];
        } else {
            button.textContent = {
                "یک هدفون برای موسیقی تا ۵ میلیون تومان می‌خواهم":
                    "🎧 هدفون تا ۵ میلیون",
                "یک وسیله کاربردی برای خانه پیشنهاد بده":
                    "🏠 وسیله خانه",
                "یک کتاب برنامه‌نویسی خوب می‌خواهم":
                    "📚 کتاب برنامه‌نویسی"
            }[button.dataset.message];
        }
    });
});
