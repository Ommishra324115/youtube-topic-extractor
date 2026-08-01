from services.cleaner import clean_title


titles = [

    "Lecture 1 | Variables | Hindi",

    "Lecture 12 - Data Types",

    "Complete Python Course Episode 20",

    "Functions (Hindi)",

    "NumPy Tutorial 2025",

    "Crash Course - Pandas",

    "Playlist #10"

]

for t in titles:

    print(clean_title(t))