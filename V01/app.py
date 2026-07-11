from flask import Flask, render_template, request, jsonify

from ai.openrouter_client import ask_ai


from memory.nora import (
    save_message,
    get_recent_messages,
    create_chat,
    get_all_chats,
    get_chat_messages,
    delete_chat
)


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/chat", methods=["POST"])
def chat():

    # پیام و شناسه چت
    user_msg = request.json.get("message")
    chat_id = request.json.get("chat_id", 1)

    # ذخیره پیام کاربر در چت فعلی
    save_message(chat_id, "user", user_msg)

    # خواندن تاریخچه همان چت
    history = get_recent_messages(chat_id, limit=10)

    # تبدیل به فرمت OpenRouter
    messages = []

    for role, content in history:

        messages.append({
            "role": role,
            "content": content
        })

    # ارسال حافظه به هوش مصنوعی
    reply = ask_ai(messages)

    # ذخیره پاسخ نورا در همان چت
    save_message(chat_id, "assistant", reply)

    return jsonify({
        "reply": reply
    })


@app.route("/delete_chat/<int:chat_id>", methods=["DELETE"])
def remove_chat(chat_id):

    delete_chat(chat_id)

    return jsonify({
        "success": True
    })



@app.route("/new_chat", methods=["POST"])
def new_chat():

    chat_id = create_chat()

    return jsonify({
        "chat_id": chat_id
    })



@app.route("/load_chat/<int:chat_id>")
def load_chat(chat_id):

    messages = get_chat_messages(chat_id)

    return jsonify(messages)

@app.route("/get_chats")
def get_chats():

    chats = get_all_chats()

    return jsonify(chats)


@app.route("/history")
def history():

    messages = get_recent_messages(1, limit=50)

    return jsonify(messages)


if __name__ == "__main__":
    app.run(debug=True)
