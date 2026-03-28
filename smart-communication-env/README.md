# Smart Message Reachability Environment

## 📌 Description
This project simulates a real-world communication scenario where an AI agent learns when to send messages, wait, or stop messaging based on user responsiveness.

The goal is to avoid wasting time on unresponsive conversations.

---

## 🧠 Problem Statement
In real messaging platforms, users often send messages without knowing if the receiver is active or likely to respond. This leads to wasted time and effort.

This environment helps an AI agent predict whether communication is effective.

---

## ⚙️ Environment Details

### State (Observation)
- last_reply_days: Number of days since last reply
- reply_rate: Probability of receiving a reply (0–1)
- message_seen: Whether previous message was seen
- messages_sent: Number of messages sent

---

### Actions
- send_message
- wait
- stop

---

### Reward Function
- +2 → Message likely to get reply
- +1 → Correctly stopping when user inactive
- -1 → Sending message when user unlikely to respond
- +0.5 → Waiting

---

## 🎯 Tasks

### 🟢 Easy
Detect inactive users and stop messaging.

### 🟡 Medium
Choose between sending, waiting, or stopping.

### 🔴 Hard
Optimize long-term messaging strategy.

---

## ▶️ How to Run

```bash
python inference.py

---

## 💡 Smart Feature: Blocked-like Behavior Detection

This environment includes a smart detection mechanism that identifies "blocked-like" behavior based on:

- Very low reply rate
- Long inactivity (many days since last reply)
- Messages not seen

Instead of explicitly detecting blocks, the system intelligently warns:

⚠️ "User may be unreachable"

This helps the agent avoid wasting time on ineffective communication.

---

## 💬 Chat Simulation

The system simulates real-world messaging behavior with a chat-like interface, helping visualize decision-making clearly.

Example:

User: Hi  
System: ⚠️ User unreachable  
Decision: Stop messaging 

## 🌍 Real-World Impact

This system can inspire modern messaging platforms to provide intelligent communication feedback, helping users avoid wasted time while maintaining privacy.