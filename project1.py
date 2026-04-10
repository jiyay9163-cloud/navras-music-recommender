print("🔥 CODE VERSION 4 RUNNING 🔥")

import pandas as pd
import random
import re

# Load CSV
data = pd.read_csv(r"C:\Users\DELL\Desktop\navras music recommender\songs.csv")

# Clean emotion column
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

# Navras mapping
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

print("🎧 Emotion-Based Music Recommender")

# Multi-emotion detection
def detect_emotions(user_input, emotion_map):
    user_input = re.sub(r'[^a-zA-Z\s]', '', user_input)
    words = user_input.split()

    detected = set()

    # Exact match
    for word in words:
        for emotion in emotion_map:
            if word == emotion:
                detected.add(emotion)

    # Partial match fallback
    for emotion in emotion_map:
        if emotion in user_input:
            detected.add(emotion)

    return list(detected)


# Main loop
while True:
    user_input = input("\nEnter your mood (or type 'exit'): ").lower().strip()

    if user_input == "exit":
        print("Goodbye! 👋")
        break

    emotions = detect_emotions(user_input, emotion_map)

    print("Detected emotions:", emotions)

    if emotions:
        print("MATCH FOUND ✅")

        # Combine related emotions
        related_emotions = []
        for emo in emotions:
            related_emotions.extend(emotion_map[emo])

        # Remove duplicates
        related_emotions = list(set(related_emotions))

        # Filter songs
        filtered_data = data[data["emotion"].isin(related_emotions)]
        songs_list = filtered_data["song"].tolist()

        if not songs_list:
            print("No songs found in CSV!")
            continue

        recommended = random.sample(songs_list, min(5, len(songs_list)))

        # Navras output
        navras_list = [navras_map[e] for e in emotions]

        print("\n🎭 Detected Emotions (Navras):", ", ".join(navras_list))
        print("🎧 Recommended songs:")

        for song in recommended:
            print("-", song)

    else:
        print("❌ Mood not recognized!")
        print("Try words like:", ", ".join(emotion_map.keys()))