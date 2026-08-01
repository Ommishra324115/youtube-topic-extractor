from services.pdf_service import generate_pdf

playlist = {

    "title": "Complete Python Course",

    "uploader": "CodeWithHarry",

    "video_count": 143,

    "ai": {

        "summary": "This playlist teaches Python from beginner to advanced level with practical examples.",

        "difficulty": "Beginner",

        "estimated_duration": "40 Hours",

        "prerequisites": [

            "Basic Computer Knowledge",

            "No Programming Experience"

        ],

        "roadmap": [

            "Introduction",

            "Variables",

            "Operators",

            "Loops",

            "Functions",

            "OOP",

            "NumPy",

            "Pandas"

        ],

        "topics": {

            "Python Basics": [

                "Variables",

                "Data Types",

                "Input Output"

            ],

            "Functions": [

                "Functions",

                "Lambda",

                "Recursion"

            ],

            "Libraries": [

                "NumPy",

                "Pandas"

            ]

        }

    }

}

generate_pdf(
    playlist,
    "sample3.pdf"
)

print("PDF Generated Successfully")