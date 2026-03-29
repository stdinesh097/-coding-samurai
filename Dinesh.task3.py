import os

print("===== GitHub Upload Automation =====")

# 🔹 User Inputs
project_path = input("Enter your project folder path: ").strip()
github_username = input("Enter your GitHub username: ").strip()
repo_name = "CODING-SAMURAI-INTERNSHIP-TASK"

# 🔹 Change directory
try:
    os.chdir(project_path)
    print("📁 Moved to project folder")
except:
    print("❌ Invalid folder path!")
    exit()

# 🔹 Initialize Git
os.system("git init")

# 🔹 Add files
os.system("git add .")

# 🔹 Commit
commit_message = input("Enter commit message: ")
os.system(f'git commit -m "{commit_message}"')

# 🔹 Add remote (GitHub repo)
remote_url = f"https://github.com/{github_username}/{repo_name}.git"
os.system(f"git remote add origin {remote_url}")

# 🔹 Push to GitHub
os.system("git branch -M main")
os.system("git push -u origin main")

print("\n✅ SUCCESS: Your project has been uploaded to GitHub!")
