from typing import TypedDict, Literal

Difficulty = Literal["Beginner", "Intermediate", "Advanced"]


class ResourceLink(TypedDict):
    title: str
    url: str
    icon: str


class Resources(TypedDict):
    articles: list[ResourceLink]
    videos: list[ResourceLink]
    assignments: list[ResourceLink]
    projects: list[ResourceLink]


class Module(TypedDict):
    id: str
    title: str
    description: str
    difficulty: list[Difficulty]
    domain: str
    resources: Resources


MODULES: list[Module] = [
    {
        "id": "python-fundamentals",
        "title": "Python Fundamentals",
        "description": "Master the basics of Python, from variables and data types to loops and functions.",
        "difficulty": ["Beginner"],
        "domain": "Data Science/AI/ML/Backend Development",
        "resources": {
            "articles": [
                {
                    "title": "Official Python Tutorial",
                    "url": "https://docs.python.org/3/tutorial/",
                    "icon": "book",
                },
                {
                    "title": "W3Schools Python",
                    "url": "https://www.w3schools.com/python/",
                    "icon": "globe",
                },
            ],
            "videos": [
                {
                    "title": "Python for Everybody",
                    "url": "https://www.youtube.com/watch?v=8DvywoWv6fI",
                    "icon": "youtube",
                }
            ],
            "assignments": [
                {
                    "title": "HackerRank Python Basics",
                    "url": "https://www.hackerrank.com/domains/python/py-introduction",
                    "icon": "code",
                }
            ],
            "projects": [
                {"title": "Build a Simple Calculator", "url": "#", "icon": "tool"}
            ],
        },
    },
    {
        "id": "html-css-basics",
        "title": "HTML & CSS for Beginners",
        "description": "Learn to build and style your first websites with the foundational languages of the web.",
        "difficulty": ["Beginner"],
        "domain": "Web Development",
        "resources": {
            "articles": [
                {
                    "title": "MDN Web Docs: HTML",
                    "url": "https://developer.mozilla.org/en-US/docs/Web/HTML",
                    "icon": "book",
                },
                {
                    "title": "MDN Web Docs: CSS",
                    "url": "https://developer.mozilla.org/en-US/docs/Web/CSS",
                    "icon": "book",
                },
            ],
            "videos": [
                {
                    "title": "HTML & CSS Crash Course",
                    "url": "https://www.youtube.com/watch?v=gQpn4ngDPn8",
                    "icon": "youtube",
                }
            ],
            "assignments": [
                {
                    "title": "freeCodeCamp Responsive Web Design",
                    "url": "https://www.freecodecamp.org/learn/2022/responsive-web-design/",
                    "icon": "code",
                }
            ],
            "projects": [
                {
                    "title": "Create a Personal Portfolio Page",
                    "url": "#",
                    "icon": "user-cog",
                }
            ],
        },
    },
    {
        "id": "intro-to-sql",
        "title": "Introduction to SQL",
        "description": "Understand how to query and manage databases, a crucial skill for any developer.",
        "difficulty": ["Beginner"],
        "domain": "Backend Development/Data Science",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "javascript-essentials",
        "title": "JavaScript Essentials",
        "description": "Bring your websites to life with interactive elements and dynamic content using JavaScript.",
        "difficulty": ["Beginner", "Intermediate"],
        "domain": "Web Development",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "dsa",
        "title": "Data Structures & Algorithms",
        "description": "Deepen your programming knowledge with essential data structures and algorithms.",
        "difficulty": ["Intermediate"],
        "domain": "Computer Science/Data Science/AI/ML",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "react-frontend",
        "title": "React for Frontend Development",
        "description": "Build modern, fast, and scalable user interfaces with the popular React library.",
        "difficulty": ["Intermediate"],
        "domain": "Web Development",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "nodejs-api",
        "title": "Node.js & Express API",
        "description": "Create powerful backend APIs using Node.js and the Express framework.",
        "difficulty": ["Intermediate", "Advanced"],
        "domain": "Backend Development",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "intro-to-ml",
        "title": "Intro to Machine Learning",
        "description": "Explore the fundamentals of machine learning, including models like regression and classification.",
        "difficulty": ["Intermediate"],
        "domain": "AI/ML",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "android-kotlin",
        "title": "Advanced Android with Kotlin",
        "description": "Dive deeper into Android development with advanced topics like Coroutines, Dagger, and Jetpack Compose.",
        "difficulty": ["Advanced"],
        "domain": "Mobile Development",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
    {
        "id": "cloud-docker",
        "title": "Cloud Deployment with Docker",
        "description": "Learn to containerize and deploy your applications using Docker for scalable solutions.",
        "difficulty": ["Advanced"],
        "domain": "DevOps/Cloud",
        "resources": {"articles": [], "videos": [], "assignments": [], "projects": []},
    },
]