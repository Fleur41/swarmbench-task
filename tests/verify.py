import json
import os

problems = {
    "problem1.txt": 21,
    "problem2.txt": 15,
    "problem3.txt": 42,
    "problem4.txt": 11,
    "problem5.txt": 9,
    "problem6.txt": 50,
    "problem7.txt": 28,
    "problem8.txt": 6,
    "problem9.txt": 27,
    "problem10.txt": 32,
}

EXPECTED_SUM = sum(problems.values())

output_file = "logs/agent/output.json"

print(f"Current directory: {os.getcwd()}")

if not os.path.exists(output_file):
    print(f"ERROR: {output_file} not found")
    exit(1)

with open(output_file, 'r') as f:
    data = json.load(f)

answers = data.get("answers", {})
sum_ans = data.get("sum_of_answers", None)

# Count correct answers
correct_answers = 0
total_problems = len(problems)

for fname, correct in problems.items():
    user_answer = answers.get(fname)
    if user_answer == correct:
        correct_answers += 1
        print(f"{fname}: PASS (answer: {user_answer})")
    else:
        print(f"{fname}: FAIL (expected: {correct}, got: {user_answer})")

# Check sum
sum_correct = (sum_ans == EXPECTED_SUM)
if sum_correct:
    print(f"sum_of_answers: PASS (sum: {sum_ans})")
else:
    print(f"sum_of_answers: FAIL (expected: {EXPECTED_SUM}, got: {sum_ans})")

# Calculate final score (11 total checks: 10 answers + 1 sum)
total_checks = total_problems + 1
score = correct_answers + (1 if sum_correct else 0)
final_score = score / total_checks

print(f"\nScore: {final_score:.4f} ({score}/{total_checks})")

# Create reward file
os.makedirs("logs/verifier", exist_ok=True)
with open("logs/verifier/reward.txt", "w") as f:
    f.write(str(final_score))

# import json
# import os

# problems = {
#     "problem1.txt": 21,
#     "problem2.txt": 15,
#     "problem3.txt": 42,
#     "problem4.txt": 11,
#     "problem5.txt": 9,
#     "problem6.txt": 50,
#     "problem7.txt": 28,
#     "problem8.txt": 6,
#     "problem9.txt": 27,
#     "problem10.txt": 32,
# }

# EXPECTED_SUM = sum(problems.values())

# output_file = "logs/agent/output.json"

# print(f"Current directory: {os.getcwd()}")

# if not os.path.exists(output_file):
#     print(f"ERROR: {output_file} not found")
#     exit(1)

# with open(output_file, 'r') as f:
#     data = json.load(f)

# answers = data.get("answers", {})
# sum_ans = data.get("sum_of_answers", None)

# # Count correct answers
# correct_answers = 0
# total_problems = len(problems)

# for fname, correct in problems.items():
#     user_answer = answers.get(fname)
#     if user_answer == correct:
#         correct_answers += 1
#         print(f"{fname}: PASS (answer: {user_answer})")
#     else:
#         print(f"{fname}: FAIL (expected: {correct}, got: {user_answer})")

# # Check sum
# sum_correct = (sum_ans == EXPECTED_SUM)
# if sum_correct:
#     print(f"sum_of_answers: PASS (sum: {sum_ans})")
# else:
#     print(f"sum_of_answers: FAIL (expected: {EXPECTED_SUM}, got: {sum_ans})")

# # Calculate final score (11 total checks: 10 answers + 1 sum)
# total_checks = total_problems + 1
# score = correct_answers + (1 if sum_correct else 0)
# final_score = score / total_checks

# print(f"\nScore: {final_score:.4f} ({score}/{total_checks})")

# # Create reward file
# os.makedirs("logs/verifier", exist_ok=True)
# with open("logs/verifier/reward.txt", "w") as f:
#     f.write(str(final_score))
    
