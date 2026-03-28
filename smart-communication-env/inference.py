from app.env import MessageEnv

def run_simulation():
    env = MessageEnv()
    state = env.reset()

    print("\n📱 Chat Simulation Start\n")

    for step in range(1, 6):

        # 🔥 Detect blocked-like condition
        blocked_like = (
            state.reply_rate < 0.1 and
            state.last_reply_days > 15 and
            not state.message_seen
        )

        # 🧠 Decision logic
        if state.reply_rate > 0.5:
            action = "send_message"
        elif state.reply_rate > 0.3:
            action = "wait"
        else:
            action = "stop"

        # 💬 Chat-style output
        print(f"\n--- Step {step} ---")

        if blocked_like:
            print("⚠️ System: User may be unreachable (blocked-like behavior detected)")

        if action == "send_message":
            print("👤 You: Hi, how are you?")
        elif action == "wait":
            print("⏳ You decide to wait...")
        elif action == "stop":
            print("🚫 You stop messaging and move on")

        state, reward, done, _ = env.step(action)

        print(f"💡 Reward: {reward}")
        print(f"📊 State → reply_rate: {state.reply_rate}, last_reply_days: {state.last_reply_days}")

        if done:
            print("\n✅ Chat Ended\n")
            break


if __name__ == "__main__":
    run_simulation()