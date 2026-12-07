from matcher.nlp import analyse

resume = """
I am a student skilled in Python, Django, SQL and Git.
I built a project using machine learning and pandas.
Good communication and teamwork.
"""

jd = """
We are hiring a Python developer with experience in Django, SQL, Docker and AWS.
Knowledge of machine learning is a plus. Strong communication skills required.
"""

result = analyse(resume, jd)
print(result)