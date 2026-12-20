"""
Mood-Based Music Playlist Recommender
- User selects mood, AI suggests Top 5 songs
- Uses Mood-Matching Logic + Content-Based Filtering
"""
import random

# Dataset: Mood -> List of Songs
songs_database = {
    "happy": [
        "Calm Down - Rema",
        "Kesariya - Arijit Singh",
        "Levitating - Dua Lipa",
        "Brown Munde - AP Dhillon",
        "Naatu Naatu - RRR",
        "Tum Se Hi - Mohit Chauhan",
        "Dance Ka Bhoot - Brahmastra"
    ],
    "sad": [
        "Channa Mereya - Arijit Singh",
        "Agar Tum Saath Ho - Alka Yagnik",
        "Tujhe Kitna Chahne Lage - Arijit Singh",
        "Phir Bhi Tumko Chaahunga - Arijit Singh",
        "Someone Like You - Adele",
        "Let Me Down Slowly - Alec Benjamin",
        "Raabta - Arijit Singh"
    ],
    "chill": [
        "Rait Zara Si - Arijit Singh",
        "Sunset Lover - Petit Biscuit",
        "Night Changes - One Direction",
        "Perfect - Ed Sheeran",
        "Ilahi - Arijit Singh",
        "Tere Bina - A.R. Rahman",
        "Sham - Amit Trivedi"
    ],
    "hype": [
        "Kala Chashma - Badshah",
        "Malhari - Ranveer Singh",
        "Uptown Funk - Bruno Mars",
        "Jhoome Jo Pathaan - Arijit Singh",
        "Kar Gayi Chull - Badshah",
        "Party All Night - Yo Yo Honey Singh",
        "Badtameez Dil - Benny Dayal"
    ]
}

mood_messages = {
    "happy": "😊 Happy Mood - Let's Dance!",
    "sad": "😢 Sad Mood - It's okay, music will heal you.",
    "chill": "😌 Chill Mood - Relax and enjoy!",
    "hype": "🔥 Hype Mood - Full Energy Mode ON!"
}

def recommend_songs(mood):
    """Pick 5 random songs for selected mood"""
    return random.sample(songs_database[mood], 5)

# Main Program
print("=" * 45)
print("   MOOD-BASED MUSIC RECOMMENDER")
print("=" * 45)
print("Moods: happy / sad / chill / hype")
print("Type 'exit' to stop\n")

while True:
    mood = input("What is your mood? ").lower().strip()

    if mood == "exit":
        print("\nBye! Keep listening to music! 🎵")
        break

    if mood in songs_database:
        print(f"\n{mood_messages[mood]}")
        print("Top 5 Songs For You:")
        print("-" * 30)
        recommendations = recommend_songs(mood)
        for i, song in enumerate(recommendations, 1):
            print(f"{i}. {song}")
        print()
    else:
        print("Invalid mood! Please type: happy / sad / chill / hype\n")