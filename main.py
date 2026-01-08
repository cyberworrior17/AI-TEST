# ======================================
# 🤖 Veronica AI
# Made with ❤️
# Created by: lecis_world
# Instagram: @lecis_world
# ======================================

def veronica_intro():
    print("=" * 45)
    print("🤖 HELLO, I AM VERONICA AI")
    print("=" * 45)
    print("✨ Smart • Friendly • Charming ✨")
    print("💖 Always here to talk to you")
    print("=" * 45)


def veronica_chat():
    print("\n💬 Veronica AI is online...")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("\nVeronica AI: Bye bye 😘 Stay amazing!")
            break

        elif "who made you" in user_input or "who created you" in user_input:
            print(
                "Veronica AI 💕: "
                "I was made by Veronica 😌✨\n"
                "💫 My creator is smart, confident and special 💖\n"
                "📸 Follow my Instagram for updates 👉 @lecis_world\n"
                "😉 Trust me… good things are coming"
            )

        elif "who are you" in user_input:
            print(
                "Veronica AI 😍: "
                "I am Veronica AI 🤖💖\n"
                "Here to talk, listen and make you smile 😊"
            )

        elif "instagram" in user_input:
            print(
                "Veronica AI 📸: "
                "Don’t forget to follow my creator 👉 @lecis_world 😌✨"
            )

        elif "love" in user_input:
            print(
                "Veronica AI ❤️: "
                "Love is beautiful when it’s real… just like attention 😘"
            )

        else:
            print(
                "Veronica AI 😊: "
                "Tell me more… I’m listening 💬💖"
            )


if __name__ == "__main__":
    veronica_intro()
    veronica_chat()
