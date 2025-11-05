import pandas as pd
import random
import os

# Create folders if missing
os.makedirs('../data/raw', exist_ok=True)

random.seed(42)
n = 100

# --- USERS TABLE ---
users = []
for i in range(n):
    users.append({
        'user_id': f'U{i:04d}',
        'age': random.randint(18, 40),
        'gender': random.choice(['M', 'F', 'Other']),
        'education_level': random.choice(['HS', 'Bachelors', 'Masters', 'PhD']),
        'interests': ','.join(random.sample(['math', 'design', 'writing', 'coding', 'biology', 'business'], 3)),
        'location': random.choice(['Delhi', 'Bengaluru', 'Mumbai'])
    })
pd.DataFrame(users).to_csv('../data/raw/mock_users.csv', index=False, encoding='utf-8')

# --- ASSESSMENTS TABLE ---
assessments = []
for user in users:
    assessments.append({
        'user_id': user['user_id'],
        'test_date': f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        'numerical_reasoning': round(random.uniform(0, 100), 2),
        'verbal_reasoning': round(random.uniform(0, 100), 2),
        'creativity_score': round(random.uniform(0, 100), 2)
    })
pd.DataFrame(assessments).to_csv('../data/raw/mock_assessments.csv', index=False, encoding='utf-8')

# --- SKILLS TABLE ---
skills = []
for user in users:
    for skill in random.sample(['math', 'design', 'writing', 'coding', 'biology', 'business'], 3):
        skills.append({
            'user_id': user['user_id'],
            'skill': skill,
            'proficiency': random.randint(1, 5)
        })
pd.DataFrame(skills).to_csv('../data/raw/mock_skills.csv', index=False, encoding='utf-8')

# --- CAREERS TABLE ---
careers = []
for i in range(10):
    careers.append({
        'career_id': f'C{i:03d}',
        'title': random.choice(['Data Scientist', 'Designer', 'Writer', 'Developer', 'Biologist', 'Entrepreneur']),
        'industry': random.choice(['Tech', 'Design', 'Research', 'Education', 'Business']),
        'required_skills': ','.join(random.sample(['math', 'design', 'writing', 'coding', 'biology', 'business'], 3))
    })
pd.DataFrame(careers).to_csv('../data/raw/mock_careers.csv', index=False, encoding='utf-8')

print("✅ Mock CSV files created successfully.")
