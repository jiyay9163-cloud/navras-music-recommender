import pandas as pd
import random
import re
import tkinter as tk
from tkinter import messagebox

# Load CSV
data = pd.read_csv(r"C:\Users\DELL\Desktop\navras music recommender\songs.csv")
data["emotion"] = data["emotion"].str.lower().str.strip()

# Emotion mapping
emotion_map = {
    "happy": ["happy", "energetic"],
    "sad": ["sad", "calm"],
    "calm": ["calm", "sad"],
    "energetic": ["energetic", "happy"],
    "angry": ["angry", "energetic"],
    "romantic": ["romantic", "calm"],
    "nostalgic": ["nostalgic", "calm", "sad"],
    "anxious": ["anxious", "calm"],
    "confident": ["confident", "energetic"],
    "lonely": ["lonely", "sad"],
    "dreamy": ["dreamy", "calm"]
}

# Navras mapping (Kathak connection)
navras_map = {
    "happy": "Hasya",
    "sad": "Karuna",
    "angry": "Raudra",
    "energetic": "Veera",
    "calm": "Shanta",
    "romantic": "Shringara",
    "nostalgic": "Karuna",
    "anxious": "Bhayanaka",
    "confident": "Veera",
    "lonely": "Karuna",
    "dreamy": "Shanta"
}
#reason mapping
reason_map = {
    "happy": "uplifts mood and brings joy (Hasya)",
    "sad": "supports emotional release and healing (Karuna)",
    "calm": "creates peace and relaxation (Shanta)",
    "energetic": "boosts energy and confidence (Veera)",
    "angry": "channels intensity and strong emotions (Raudra)",
    "romantic": "expresses love and connection (Shringara)",
    "nostalgic": "evokes memories and reflection (Karuna)",
    "anxious": "helps reduce stress and anxiety (Bhayanaka → Shanta)",
    "confident": "enhances self-belief and strength (Veera)",
    "lonely": "connects with deep emotions (Karuna)",
    "dreamy": "creates imagination and soft feelings (Shanta)"
}

# Emotion detection
def detect_emotions(user_input):
    user_input = re.sub(r'[^a-zA-Z\s]', '', user_input.lower())
    words = user_input.split()
    detected = set()

    # exact match
    for word in words:
        for emotion in emotion_map:
            if word == emotion:
                detected.add(emotion)

    # partial match fallback
    for emotion in emotion_map:
        if emotion in user_input:
            detected.add(emotion)

    return list(detected)

def recommend():
    user_input = entry.get()

    if not user_input:
        messagebox.showwarning("Input Error", "Please enter your mood")
        return

    emotions = detect_emotions(user_input)

    # CLEAR OUTPUT FIRST 
    output_box.delete("1.0", tk.END)

    if not emotions:
        output_box.insert(
            tk.END,
            "❌ Mood not recognized!\nTry words like:\n" + ", ".join(emotion_map.keys())
        )
        return

    # Get related emotions
    related = []
    for emo in emotions:
        related.extend(emotion_map[emo])
    related = list(set(related))

    # Get songs
    songs = data[data["emotion"].isin(related)]["song"].tolist()

    print("Songs found:", songs)
    print("Number of songs:", len(songs))

    if not songs:
        output_box.insert(tk.END, "No songs found in dataset!")
        return

    # Pick multiple songs
    recommended = random.sample(songs, min(5, len(songs)))

    # Format output
    emotions_text = ", ".join(emotions)
    navras = ", ".join([navras_map[e] for e in emotions])

    output = f"🧠 Detected Emotion: {emotions_text}\n"
    output += f"🎭 Related Navras: {navras}\n\n"
    output += "🎧 Recommended Songs:\n\n"

    for s in recommended:
        emo = random.choice(emotions)
        reason = reason_map.get(emo, "matches your mood")

        output += f"• {s}\n"
        output += f"   → {reason}\n\n"

    # FINAL OUTPUT
    output_box.insert(tk.END, output)

# UI Setup
root = tk.Tk()
root.title("Navras Music Recommender - Kathak x AI")
root.geometry("450x550")
root.configure(bg="#f5f0e6")   

tk.Label(root, text="Navras Music Recommender", 
         font=("Georgia", 16, "bold"), bg="#f5f0e6").pack(pady=5)

tk.Label(root, text="Inspired by Kathak Emotion Theory", 
         font=("Georgia", 10), bg="#f5f0e6").pack()
# Input
tk.Label(root, text="How are you feeling today?",
          font=("Arial", 12), bg="#e6f1f5").pack(pady=10)
entry = tk.Entry(root, width=40)
entry.pack(pady=5)

# Button
tk.Button(root, text="Get Recommendations 🎧", 
          bg="#d4a373", fg="white",
          padx=10, pady=5,
          command=recommend).pack(pady=10)

def clear_text():
    entry.delete(0, tk.END)
    output_box.delete("1.0", tk.END)

tk.Button(root, text="Clear 🧹", 
          bg="#a98467", fg="white",
          command=clear_text).pack(pady=5)

# Output
output_box = tk.Text(root, height=20, width=60, wrap="word")
output_box.pack(pady=10)

scrollbar = tk.Scrollbar(root, command=output_box.yview)
scrollbar.pack(side="right", fill="y")

output_box.config(font=("Arial", 10), bg="#fffaf0")

footer = tk.Label(root, text="Built by Jiya • Kathak x AI Project", font=("Arial", 8))
footer.pack(side="bottom", pady=10)

# Run app
root.mainloop()
