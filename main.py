from pyscript import display, document

clubs = {

    "Sports Club": {
        "Name of the club": "Sports Club",
        "Description": "A club for students who seek to push their physical limits.",
        "Meeting time": "Monday 2:00 - 4:00",
        "Location": "Gym",
        "Club Moderator": "Sir Mariano",
        "Number of members": "6"
    },

    "Science Club": {
        "Name of the club": "Science Club",
        "Description": "For students with a love for the study of the natural world.",
        "Meeting time": "Tuesday 1:30 - 4:00",
        "Location": "Labratory",
        "Club Moderator": "Sir Lucena",
        "Number of members": "7"
    },

    "Math Club": {
        "Name of the club": "Mathletes",
        "Description": "For students with a gift for the calculations.",
        "Meeting time": "Wednesday 3:00 - 5:00",
        "Location": "Room 214",
        "Club Moderator": "Miss Lim",
        "Number of members": "6"
    },

    "Music Club": {
        "Name of the club": "Glee Club",
        "Description": "A club where students may learn how to use their voice.",
        "Meeting time": "Thursday 2:30 4:30",
        "Location": "Music Room",
        "Club Moderator": "Miss Llianes",
        "Number of members": "7"
    }

}

def display_club_info(club_name):
    if club_name in clubs:
        print("\n" + club_name)
        print("-" * 25)
        for key, value in clubs[club_name].items():
            print(f"{key}: {value}")
    else:
        print("Club not found.")

for club in clubs:
    display_club_info(club)
