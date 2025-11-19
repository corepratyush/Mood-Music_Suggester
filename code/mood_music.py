                                            #MOODY MUSIC MASTER


# Mood Based Song Suggester with YouTube Autoplay
import webbrowser

print("🎵 Welcome to Mood-Based Song Suggester 🎵")
print("Select your mood:")
print("1. Happy")
print("2. Sad")
print("3. Energetic")
print("4. Chill")
print("5. Romantic")

choice = input("Enter your mood number: ")

# Songs + YouTube Links
songs = {
    "1": [  # HAPPY
        ("Happy – Pharrell Williams", "https://youtu.be/ZbZSe6N_BXs"),
        ("Good Life – OneRepublic", "https://youtu.be/jZhQOvvV45w"),
        ("On Top of the World – Imagine Dragons", "https://youtu.be/w5tWYmIOWGk"),
        ("Can't Stop the Feeling – Justin Timberlake", "https://youtu.be/ru0K8uYEZWw"),
        ("Uptown Funk – Bruno Mars", "https://youtu.be/OPf0YbXqDm0"),
        ("Best Day of My Life – American Authors", "https://youtu.be/Y66j_BUCBMY"),
        ("I Gotta Feeling – Black Eyed Peas", "https://youtu.be/uSD4vsh1zDA"),
        ("Sugar – Maroon 5", "https://youtu.be/09R8_2nJtjg")
    ],

    "2": [  # SAD
        ("Someone Like You – Adele", "https://youtu.be/hLQl3WQQoQ0"),
        ("Let Her Go – Passenger", "https://youtu.be/RBumgq5yVrA"),
        ("Fix You – Coldplay", "https://youtu.be/k4V3Mo61fJM"),
        ("Say Something – A Great Big World", "https://youtu.be/-2U0Ivkn2Ds"),
        ("Jealous – Labrinth", "https://youtu.be/50VWOBi0VFs"),
        ("All I Want – Kodaline", "https://youtu.be/mtf7hC17IBM"),
        ("Drivers License – Olivia Rodrigo", "https://youtu.be/ZmDBbnmKpqQ"),
        ("When I Was Your Man – Bruno Mars", "https://youtu.be/ekzHIouo8Q4")
    ],

    "3": [  # ENERGETIC
        ("Believer – Imagine Dragons", "https://youtu.be/7wtfhZwyrcc"),
        ("Stronger – Kanye West", "https://youtu.be/PsO6ZnUZI0g"),
        ("Lose Yourself – Eminem", "https://youtu.be/_Yhyp-_hX2s"),
        ("Power – Little Mix", "https://youtu.be/oNd3nTTFf6Y"),
        ("Thunder – Imagine Dragons", "https://youtu.be/fKopy74weus"),
        ("Titanium – David Guetta", "https://youtu.be/JRfuAukYTKg"),
        ("Can't Hold Us – Macklemore", "https://youtu.be/2zNSgSzhBfM"),
        ("Hall of Fame – The Script", "https://youtu.be/mk48xRzuNvA")
    ],

    "4": [  # CHILL
        ("Sunflower – Post Malone", "https://youtu.be/ApXoWvfEYVU"),
        ("Night Changes – One Direction", "https://youtu.be/syFZfO_wfMQ"),
        ("Heat Waves – Glass Animals", "https://youtu.be/mRD0-GxqHVo"),
        ("Let Me Down Slowly – Alec Benjamin", "https://youtu.be/50VNCymT-Cs"),
        ("Lovely – Billie Eilish", "https://youtu.be/V1Pl8CzNzCw"),
        ("A Thousand Years – Christina Perri", "https://youtu.be/rtOvBOTyX00"),
        ("Ocean Eyes – Billie Eilish", "https://youtu.be/viimfQi_pUw"),
        ("Until I Found You – Stephen Sanchez", "https://youtu.be/GxldQ9eX2wo")
    ],

    "5": [  # ROMANTIC
        ("Perfect – Ed Sheeran", "https://youtu.be/2Vv-BfVoq4g"),
        ("Love Me Like You Do – Ellie Goulding", "https://youtu.be/AJtDXIazrMo"),
        ("All of Me – John Legend", "https://youtu.be/450p7goxZqg"),
        ("Stay With Me – Sam Smith", "https://youtu.be/pB-5XG-DbAA"),
        ("Thinking Out Loud – Ed Sheeran", "https://youtu.be/lp-EO5I60KA"),
        ("Just the Way You Are – Bruno Mars", "https://youtu.be/LjhCEhWiKXk"),
        ("I Like Me Better – Lauv", "https://youtu.be/BYKaPL9i2GA"),
        ("Shape of You – Ed Sheeran", "https://youtu.be/JGwWNGJdvx8")
    ]
}

# Show songs if choice is valid
if choice in songs:
    print("\n🎧 Based on your mood, here are some suggestions:\n")

    mood_songs = songs[choice]

    for index, (name, link) in enumerate(mood_songs, start=1):
        print(f"{index}. {name}")

    # ask user which song to play
    num = input("\nEnter the number of the song you want to play: ")

    if num.isdigit() and 1 <= int(num) <= len(mood_songs):
        song_name, url = mood_songs[int(num) - 1]
        print(f"\n▶ Playing: {song_name}")
        webbrowser.open(url)
    else:
        print("❌ Invalid song number.")
else:
    print("❌ Invalid choice. Please restart and pick from 1 to 5.")