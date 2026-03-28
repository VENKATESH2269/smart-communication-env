from app.models import MessageState
import random

class MessageEnv:
    def __init__(self):
        self.state = None

    def reset(self):
        self.state = MessageState(
            last_reply_days=random.randint(1, 20),
            reply_rate=round(random.uniform(0.0, 1.0), 2),
            message_seen=random.choice([True, False]),
            messages_sent=0
        )
        return self.state

    def step(self, action):
        reward = 0

        blocked_like = (
            self.state.reply_rate < 0.1 and
            self.state.last_reply_days > 15 and
            not self.state.message_seen
        )

        if action == "send_message":
            self.state.messages_sent += 1

            if blocked_like:
                reward = -2
            elif self.state.reply_rate > 0.5:
                reward = 2
            else:
                reward = -1

        elif action == "wait":
            reward = 0.5

        elif action == "stop":
            if blocked_like:
                reward = 2
            elif self.state.reply_rate < 0.3:
                reward = 1
            else:
                reward = -0.5

        self.state.last_reply_days += 1
        done = self.state.messages_sent >= 5

        return self.state, reward, done, {}