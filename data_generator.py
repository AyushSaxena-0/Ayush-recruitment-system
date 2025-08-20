# data_generator.py
# Author: Ayush
# Description: This script is my personal data factory. I need realistic-looking data
# to test my recruitment system, so I'm using the Faker library to generate
# candidate profiles, market stats, and even some sample interview snippets.

import json
import os
from faker import Faker
from config import CANDIDATE_DATA_DIR, CONVERSATIONAL_DATA_DIR, MARKET_DATA_PATH, JOB_ROLES

# Setting up Faker. This is the core of my data generation.
fake = Faker()

# --- Data Templates and Definitions ---
# I've defined some data structures here to make the generated data more consistent and realistic.

# This is my "skill bank". I'm mapping roles to the skills they'd likely have.
SKILLS_BANK = {
    "Senior Python Developer": ["Python", "Django", "Flask", "PostgreSQL", "Docker", "AWS", "REST APIs",
                                "Microservices"],
    "Junior Frontend Engineer": ["HTML", "CSS", "JavaScript", "React", "Vue.js", "Webpack", "Git", "Responsive Design"],
    "DevOps Specialist": ["Kubernetes", "Terraform", "Ansible", "Jenkins", "CI/CD", "Prometheus", "Grafana", "Linux"],
    "AI/ML Engineer": ["Python", "TensorFlow", "PyTorch", "Scikit-learn", "Pandas", "NumPy", "SQL",
                       "Natural Language Processing"]
}

# To test the behavioral agent, I need some sample conversations.
# I've created a few templates based on common interview questions.
CONVERSATIONAL_TEMPLATES = {
    "collaboration": [
        "In my previous project, our team used Jira for task management and held daily stand-ups to ensure everyone was aligned. We found that clear communication was key.",
        "I believe in collaborative problem-solving. When we hit a roadblock, we'd organize a brainstorming session where everyone could contribute ideas, which often led to the best solution.",
        "We used Git for version control with a strict pull request and code review process. This helped maintain code quality and share knowledge across the team."
    ],
    "problem_solving": [
        "We faced a major performance bottleneck in the user authentication service. I started by profiling the code, identified the slow database queries, and then implemented a caching layer with Redis, which reduced latency by 80%.",
        "A third-party API we relied on was unstable. To mitigate this, I designed a circuit breaker pattern and a fallback mechanism to ensure our application remained functional even when the dependency was down.",
        "The initial project requirements were quite ambiguous. I took the initiative to create detailed wireframes and held several meetings with stakeholders to clarify the scope before we wrote a single line of code."
    ],
    "communication": [
        "I was responsible for mentoring a junior developer, which involved regular one-on-ones, pair programming sessions, and providing constructive feedback on their code.",
        "I had to present our project's progress to non-technical stakeholders every two weeks. I learned to translate complex technical concepts into clear business outcomes, which was crucial for getting their buy-in.",
        "Documentation is something I'm passionate about. I created and maintained the API documentation for our microservice, which greatly reduced the onboarding time for new team members."
    ]
}


def create_candidate_profile(role):
    """This function builds a single candidate profile as a dictionary."""
    # Randomly pick some skills from my skill bank for the given role.
    skills = fake.random_elements(elements=SKILLS_BANK[role], length=fake.random_int(min=4, max=6), unique=True)

    profile = {
        "name": fake.name(),
        "contact": {
            "email": fake.email(),
            "phone": fake.phone_number()
        },
        "role_title": role,
        "professional_summary": fake.paragraph(nb_sentences=3),
        "work_experience": [
            {
                "role": role,
                "company": fake.company(),
                "duration": f"{fake.random_int(min=2, max=4)} years",
                "responsibilities": [fake.sentence() for _ in range(3)]
            },
            {
                "role": f"Mid-Level {role.split(' ')[-1]}",
                "company": fake.company(),
                "duration": "2 years",
                "responsibilities": [fake.sentence() for _ in range(2)]
            }
        ],
        "projects": [
            {
                "name": f"{fake.word().capitalize()} Application",
                "description": fake.paragraph(nb_sentences=2),
                "tech_stack": fake.random_elements(elements=skills, length=3, unique=True)
            }
        ],
        "skills": skills
    }
    return profile


def create_market_data():
    """This function creates the fake market data file."""
    market_data = {role: {
        "average_salary": f"${fake.random_int(min=80, max=150)}k",
        "top_skills_in_demand": fake.random_elements(elements=SKILLS_BANK[role], length=4, unique=True),
        "popular_sourcing_channels": ["LinkedIn", "GitHub", "Tech Conferences", "Referrals"]
    } for role in JOB_ROLES}
    return market_data


def create_conversational_data(candidate_name):
    """This function grabs a random template to create a conversational snippet."""
    category = fake.random_element(elements=list(CONVERSATIONAL_TEMPLATES.keys()))
    text = fake.random_element(elements=CONVERSATIONAL_TEMPLATES[category])
    return f"Interviewer: 'Can you tell me about a time you demonstrated {category}?' A: {candidate_name}: '{text}'"


def generate_all_data():
    """This is the main function that runs everything and saves the files."""
    # Make sure the directories exist before I try to save files to them.
    os.makedirs(CANDIDATE_DATA_DIR, exist_ok=True)
    os.makedirs(CONVERSATIONAL_DATA_DIR, exist_ok=True)

    # --- Generate Candidate and Conversational Data ---
    print("Generating candidate profiles and conversational data...")
    for role in JOB_ROLES:
        for i in range(2):  # I'll just create 2 candidates per role for now.
            profile = create_candidate_profile(role)
            candidate_name = profile["name"]
            # Creating a filename-safe version of the candidate's name.
            safe_filename = "".join(x for x in candidate_name if x.isalnum())

            # Save the candidate profile to a JSON file.
            candidate_filepath = os.path.join(CANDIDATE_DATA_DIR, f"{safe_filename}.json")
            with open(candidate_filepath, 'w') as f:
                json.dump(profile, f, indent=4)

            # Save the conversational snippet to a text file.
            conversation = create_conversational_data(candidate_name.split(' ')[0])
            conversation_filepath = os.path.join(CONVERSATIONAL_DATA_DIR, f"{safe_filename}_convo.txt")
            with open(conversation_filepath, 'w') as f:
                f.write(conversation)
    print("...Done.")

    # --- Generate Market Data ---
    print("Generating market data...")
    market_data = create_market_data()
    with open(MARKET_DATA_PATH, 'w') as f:
        json.dump(market_data, f, indent=4)
    print("...Done.")

    print("\nSynthetic data generation complete!")


# This makes the script runnable from the command line.
if __name__ == "__main__":
    generate_all_data()
