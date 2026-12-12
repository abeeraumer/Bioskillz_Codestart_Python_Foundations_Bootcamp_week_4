# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            : Abeera Umer
#  GitHub username : abeeraumer
#  Date            : 13 December 2026
#
#  ⚠ BEFORE YOU START
#  Practise the Session 08 examples and the Week 4 Reference Guide
#  first. Try every question yourself before asking for
#  help. Errors are part of learning!
#
#  HOW TO SUBMIT
#  1. Write your code under each question in this file.
#  2. Run the file in VS Code and make sure it works.
#  3. Rename it to:  yourname_task_08.py   (no spaces)
#                    e.g. ali_raza_task_08.py
#  4. Upload it to your GitHub repository.
#  5. Submit your GitHub link as instructed by the team.
#
#  DEADLINE: Friday, 11 December 2026, 9:00 PM (PKT)
#
#  TIP: Code shown inside comments (lines starting with #) does
#  not run. To test it, copy it below and remove the #.
# ============================================================
#
#  📂 WHAT YOU NEED
#  Git installed (check with: git --version) and a free GitHub
#  account. Most of this task happens in the TERMINAL and on
#  GitHub. In this file, you answer questions and paste what
#  you did into the variables below, so the file still runs.
#
#  This is the LAST task file. After this, your repo should
#  hold task 01 to task 08, a README.md and a .gitignore.
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------
# You just finished task_08.py. Put these in the right order:
#   A) git push
#   B) git add task_08.py
#   C) git status
#   D) git commit -m "Add task 08"

ex1_order = "C, B, D, A"          # e.g. "A, B, C, D"

# Predict:
# 1. What does git status say right after git init in a
#    folder with 2 files?
# 2. You commit but don't push. Is the change on GitHub?
# 3. What does the dot mean in git add . ?

ex1_answer_1 = (
    "It says 'No commits yet' and lists both files under"
    "'Untracked files', because Git sees them in the folder but isn't tracking them yet."
)
ex1_answer_2 = (
    "No. A commit only saves changes locally on your computer;"
    "the changes are not on GitHub until you run git push."
)
ex1_answer_3 = (
    "The dot (.) means the current directory, staging all new, modified,"
    "and deleted files in the current folder and its subfolders."
)


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------
# For each error, write WHY it happened and the command that
# fixes it.
#
# Error 1:  $ git commit -m "Add task"
#           Author identity unknown
#
# Error 2:  $ git push -u origin main
#           error: src refspec main does not match any
#
# Error 3:  $ git add .
#           fatal: not a git repository
#
# Error 4:  $ git push
#           ! [rejected] main -> main (fetch first)

ex2_error_1 = (
    "Why: Git has no user.name or user.email configured yet"
    "Fix: git config --global user.name \"Your Name\" and"
    "git config --global user.email\"you@example.com\""
)
ex2_error_2 = (
    "Why: No local main branch exists yet, usually because no commit has been made yet."
    "Fix: git add . then git commit -m \"Initial commit\" then git push -u origin main"
)
ex2_error_3 = (
    "Why: The current folder is not a Git repository yet"
    "Fix: git init (or cd into your repository folder)"
)
ex2_error_4 = (
    "Why: The remote branch has new commits not yet in your local branch."
    "Fix: git pull origin main --rebase (or git pull origin main), then git push"
)


# ------------------------------------------------------------
# Exercise 3: Build your repo (done live in the session)
# ------------------------------------------------------------
# Follow the "Build together" steps from the slides:
#   git init -> git add . -> git commit -m "..." ->
#   git remote add origin <URL> -> git branch -M main ->
#   git push -u origin main
# Then paste your repo link here.

repo_link = "https://github.com/abeeraumer/Bioskillz_Codestart_Python_Foundations_Bootcamp"


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------
# Make sure task_01 to task_08 are ALL in your repo, pushed
# with git (not only uploaded on the website).
# List the file names you can see on your GitHub repo page.

t1_files_in_repo = [
    "abeera_umer_task_01.py",
    "abeera_umer_task_02.py",
    "abeera_umer_task_03.py",
    "abeera_umer_task_04.py",
    "abeera_umer_task_05.py",
    "abeera_umer_task_06.py",
    "abeera_umer_task_07.py",
    "abeera_umer_task_08.py",
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------
# Create README.md in your repo with:
#   - a title (# ...)
#   - one line about CodeStart and who you are
#   - a list of your tasks (- Task 01: ...)
#   - one link (your LinkedIn or the BioSkillz website)
# Commit and push it, then check that GitHub shows it under
# your files. Paste the FIRST line of your README here.

t2_readme_title = "Bioskillz CodeStart - Python Foundations"


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------
# Make at least 3 commits with CLEAR messages (start with a
# verb: Add, Fix, Update). Then run:
#     git log --oneline
# and paste the output between the triple quotes.

t3_git_log = """
7edcb81 (HEAD -> main, origin/main, origin/HEAD) Add clone test line to README
4b66c5c Update .gitignore with pycache and venv
1ccae34 Update project history for Task 08
508fe2e Update README with task list and link
971aa6d Add tasks 01-08, README and .gitignore
"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------
# Add a .gitignore file to your repo that skips at least:
#     __pycache__/
#     .venv/
# Commit and push it. Paste its contents here.

t4_gitignore = """
__pycache__/
.venv/
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------
# 1. Clone your repo into a NEW folder:
#        git clone <your repo URL>
# 2. Edit any file in the cloned copy (e.g. add a line to
#    README.md).
# 3. git add, git commit, git push from the cloned folder.
# 4. Check the change on GitHub.
# Write the exact commands you used, one per line.

t5_commands = """
git clone https://github.com/abeeraumer/Bioskillz_Codestart_Python_Foundations_Bootcamp.git
cd Bioskillz_Codestart_Python_Foundations_Bootcamp
Add-Content README.md "Clone test line"
git add .
git commit -m "Add clone test line to README"
git push
"""


# ------------------------------------------------------------
# Summary: run this file to check your answers are filled in
# ------------------------------------------------------------
answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}
for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")
print("Task files listed:", len(t1_files_in_repo), "of 8")
