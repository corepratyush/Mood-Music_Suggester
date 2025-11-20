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



# HAPPY SONGS
happy_names = [
    "Happy – Pharrell Williams",
    "Good Life – OneRepublic",
    "On Top of the World – Imagine Dragons",
    "Can't Stop the Feeling – Justin Timberlake",
    "Uptown Funk – Bruno Mars",
    "Best Day of My Life – American Authors",
    "I Gotta Feeling – Black Eyed Peas",
    "Sugar – Maroon 5"
]

happy_links = [
    "https://youtu.be/ZbZSe6N_BXs",
    "https://youtu.be/jZhQOvvV45w",
    "https://youtu.be/w5tWYmIOWGk",
    "https://youtu.be/ru0K8uYEZWw",
    "https://youtu.be/OPf0YbXqDm0",
    "https://youtu.be/Y66j_BUCBMY",
    "https://youtu.be/uSD4vsh1zDA",
    "https://youtu.be/09R8_2nJtjg"
]

# SAD SONGS
sad_names = [
    "Someone Like You – Adele",
    "Let Her Go – Passenger",
    "Fix You – Coldplay",
    "Say Something – A Great Big World",
    "Jealous – Labrinth",
    "All I Want – Kodaline",
    "Drivers License – Olivia Rodrigo",
    "When I Was Your Man – Bruno Mars"
]

sad_links = [
    "https://youtu.be/hLQl3WQQoQ0",
    "https://youtu.be/RBumgq5yVrA",
    "https://youtu.be/k4V3Mo61fJM",
    "https://youtu.be/-2U0Ivkn2Ds",
    "https://youtu.be/50VWOBi0VFs",
    "https://youtu.be/mtf7hC17IBM",
    "https://youtu.be/ZmDBbnmKpqQ",
    "https://youtu.be/ekzHIouo8Q4"
]

# ENERGETIC SONGS
energetic_names = [
    "Believer – Imagine Dragons",
    "Stronger – Kanye West",
    "Lose Yourself – Eminem",
    "Power – Little Mix",
    "Thunder – Imagine Dragons",
    "Titanium – David Guetta",
    "Can't Hold Us – Macklemore",
    "Hall of Fame – The Script"
]

energetic_links = [
    "https://youtu.be/7wtfhZwyrcc",
    "https://youtu.be/PsO6ZnUZI0g",
    "https://youtu.be/_Yhyp-_hX2s",
    "https://youtu.be/oNd3nTTFf6Y",
    "https://youtu.be/fKopy74weus",
    "https://youtu.be/JRfuAukYTKg",
    "https://youtu.be/2zNSgSzhBfM",
    "https://youtu.be/mk48xRzuNvA"
]

# CHILL SONGS
chill_names = [
    "Sunflower – Post Malone",
    "Night Changes – One Direction",
    "Heat Waves – Glass Animals",
    "Let Me Down Slowly – Alec Benjamin",
    "Lovely – Billie Eilish",
    "A Thousand Years – Christina Perri",
    "Ocean Eyes – Billie Eilish",
    "Until I Found You – Stephen Sanchez"
]

chill_links = [
    "https://youtu.be/ApXoWvfEYVU",
    "https://youtu.be/syFZfO_wfMQ",
    "https://youtu.be/mRD0-GxqHVo",
    "https://youtu.be/50VNCymT-Cs",
    "https://youtu.be/V1Pl8CzNzCw",
    "https://youtu.be/rtOvBOTyX00",
    "https://youtu.be/viimfQi_pUw",
    "https://youtu.be/GxldQ9eX2wo"
]

# ROMANTIC SONGS
romantic_names = [
    "Perfect – Ed Sheeran",
    "Love Me Like You Do – Ellie Goulding",
    "All of Me – John Legend",
    "Stay With Me – Sam Smith",
    "Thinking Out Loud – Ed Sheeran",
    "Just the Way You Are – Bruno Mars",
    "I Like Me Better – Lauv",
    "Shape of You – Ed Sheeran"
]

romantic_links = [
    "https://youtu.be/2Vv-BfVoq4g",
    "https://youtu.be/AJtDXIazrMo",
    "https://youtu.be/450p7goxZqg",
    "https://youtu.be/pB-5XG-DbAA",
    "https://youtu.be/lp-EO5I60KA",
    "https://youtu.be/LjhCEhWiKXk",
    "https://youtu.be/BYKaPL9i2GA",
    "https://youtu.be/JGwWNGJdvx8"
]

# DECIDING WHICH LIST TO USE
if choice == "1":
    names = happy_names
    links = happy_links
elif choice == "2":
    names = sad_names
    links = sad_links
elif choice == "3":
    names = energetic_names
    links = energetic_links
elif choice == "4":
    names = chill_names
    links = chill_links
elif choice == "5":
    names = romantic_names
    links = romantic_links
else:
    print("❌ Invalid choice. Please restart and pick from 1 to 5.")
    exit()

# SHOW SONGS
print("\n🎧 Based on your mood, here are some suggestions:\n")

for i in range(len(names)):
    print(str(i + 1) + ". " + names[i])

num = input("\nEnter the number of the song you want to play: ")

# PLAY SONG
if num.isdigit():
    n = int(num)
    if 1 <= n <= len(names):
        print("\n▶ Playing: " + names[n - 1])
        webbrowser.open(links[n - 1])
    else:
        print("❌ Invalid song number.")
else:
    print("❌ Invalid input.")


     