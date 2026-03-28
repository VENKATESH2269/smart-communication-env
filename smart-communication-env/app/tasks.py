from app.env import MessageEnv

# -------- EASY TASK --------
def easy_task():
    env = MessageEnv()
    state = env.reset()

    # If reply rate is low, agent should STOP
    if state.reply_rate < 0.3:
        action = "stop"
    else:
        action = "send_message"

    _, reward, _, _ = env.step(action)

    # Normalize score (0 to 1)
    score = max(0, min(1, reward))
    return score


# -------- MEDIUM TASK --------
def medium_task():
    env = MessageEnv()
    state = env.reset()

    # Decision logic
    if state.reply_rate > 0.5:
        action = "send_message"
    elif state.reply_rate > 0.3:
        action = "wait"
    else:
        action = "stop"

    _, reward, _, _ = env.step(action)

    score = max(0, min(1, reward))
    return score


# -------- HARD TASK --------
def hard_task():
    env = MessageEnv()
    state = env.reset()

    total_reward = 0

    for _ in range(5):
        # smarter decision
        if state.reply_rate > 0.6:
            action = "send_message"
        elif state.reply_rate > 0.3:
            action = "wait"
        else:
            action = "stop"

        state, reward, done, _ = env.step(action)
        total_reward += reward

        if done:
            break

    # normalize score
    score = max(0, min(1, total_reward / 5))
    return score