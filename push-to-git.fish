#!/usr/bin/env fish

# ----------------------------
# CONFIG (EDIT THIS)
# ----------------------------
set GITHUB_USER willyblaise
set REPO_NAME people-tracker-v2

# ----------------------------
# INIT GIT
# ----------------------------
git init

# ----------------------------
# .gitignore
# ----------------------------
echo "Creating .gitignore..."

echo "__pycache__/
*.pyc
venv/
backend/venv/
*.db
node_modules/
dist/
.env
.DS_Store" >.gitignore

# ----------------------------
# FIRST COMMIT
# ----------------------------
git add .
git commit -m "Initial full-stack people tracker (FastAPI + React)"

# ----------------------------
# SET MAIN BRANCH
# ----------------------------
git branch -M main

# ----------------------------
# ADD REMOTE
# ----------------------------
git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git

# ----------------------------
# PUSH
# ----------------------------
git push -u origin main

echo "Done. Repo pushed to GitHub."
