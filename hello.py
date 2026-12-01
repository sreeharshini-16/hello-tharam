from datetime import date

name = "Sreeharshini"
tagline = "A second-year IT student who is learning to code, one small program at a time."
goals = [
    "Writing clean and readable Python code",
    "Learning AI-assisted programming",
    "Building small projects from scratch",
    "Building confidence in problem-solving",
]
today = date.today()
target = date(2026, 12, 5)
days_left = (target - today).days

line = "=" * 46

print(line)
print(f"  Hello, I am {name}! Welcome to my coding journey.")
print(line)
print(f"  About me : {tagline}")
print()
print("  Things I want to learn in this internship:")
for number, goal in enumerate(goals, start=1):
    print(f"    {number}. {goal}")
print()
print(f"  Today's date : {today:%d %B %Y}")
print(f"  Days until 5 December 2026 : {days_left}")
print(line)
