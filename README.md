# How to Use Git

A comprehensive guide to getting started with Git version control.

## Table of Contents
- [Installation](#installation)
- [Basic Configuration](#basic-configuration)
- [Core Concepts](#core-concepts)
- [Essential Commands](#essential-commands)
- [Workflow Example](#workflow-example)
- [Branching](#branching)
- [Merging](#merging)
- [Remote Repositories](#remote-repositories)
- [Tips & Best Practices](#tips--best-practices)

## Installation

### Windows
1. Download Git from [git-scm.com](https://git-scm.com)
2. Run the installer and follow the setup wizard
3. Verify installation: `git --version`

### macOS
```bash
# Using Homebrew
brew install git
```

### Linux
```bash
# Ubuntu/Debian
sudo apt-get install git

# Fedora
sudo dnf install git
```

## Basic Configuration

After installing Git, configure your identity:

```bash
# Set your name
git config --global user.name "Your Name"

# Set your email
git config --global user.email "your.email@example.com"

# View your configuration
git config --list
```

## Core Concepts

### Repository
A folder that contains your project files and Git history.

### Commit
A snapshot of your project at a specific point in time.

### Branch
An independent line of development. The default branch is `main` or `master`.

### Remote
A version of your repository hosted on a server (e.g., GitHub).

### Staging Area
The area where you prepare changes before committing them.

## Essential Commands

### Initialize a Repository
```bash
# Create a new Git repository in current directory
git init
```

### Check Repository Status
```bash
# View the status of your working directory
git status
```

### Stage Changes
```bash
# Stage a specific file
git add filename.txt

# Stage all changes
git add .
```

### Commit Changes
```bash
# Create a commit with a message
git commit -m "Your commit message"

# Stage and commit in one command
git commit -am "Your commit message"
```

### View Commit History
```bash
# View commit history
git log

# View compact commit history
git log --oneline

# View last N commits
git log -n 5
```

### View Changes
```bash
# View unstaged changes
git diff

# View staged changes
git diff --staged
```

## Workflow Example

A typical Git workflow:

```bash
# 1. Initialize repository
git init

# 2. Make changes to files
# Edit or create files in your project

# 3. Check status
git status

# 4. Stage changes
git add .

# 5. Commit changes
git commit -m "Initial project setup"

# 6. View history
git log
```

## Branching

### Create and Switch Branches
```bash
# Create a new branch
git branch feature-branch

# Switch to a branch
git checkout feature-branch

# Create and switch in one command
git checkout -b feature-branch

# List all branches
git branch

# List all branches (local and remote)
git branch -a
```

### Delete a Branch
```bash
# Delete a local branch (if fully merged)
git branch -d branch-name

# Force delete a branch
git branch -D branch-name
```

## Merging

### Merge Branches
```bash
# Switch to the branch you want to merge into
git checkout main

# Merge another branch
git merge feature-branch
```

### Resolve Merge Conflicts
If conflicts occur during merge:
1. Open the conflicted file(s)
2. Look for conflict markers: `<<<<<<<`, `=======`, `>>>>>>>`
3. Manually resolve the conflicts
4. Stage and commit the resolved files

```bash
git add .
git commit -m "Resolve merge conflicts"
```

## Remote Repositories

### Add a Remote
```bash
# Add a remote repository (e.g., GitHub)
git remote add origin https://github.com/username/repository.git

# View remotes
git remote -v
```

### Clone a Repository
```bash
# Clone an existing repository
git clone https://github.com/username/repository.git
```

### Push Changes
```bash
# Push to remote repository
git push origin main

# Push a new branch
git push -u origin feature-branch
```

### Pull Changes
```bash
# Fetch and merge changes from remote
git pull origin main
```

### Fetch Changes
```bash
# Download changes without merging
git fetch origin
```

## Tips & Best Practices

1. **Commit Often**: Make small, logical commits with clear messages
2. **Write Meaningful Messages**: Use present tense and be descriptive
3. **Pull Before Push**: Always pull latest changes before pushing
4. **Create Branches**: Use branches for new features or fixes
5. **Review Before Committing**: Use `git diff` to review changes
6. **Avoid Committing Passwords**: Use `.gitignore` for sensitive files
7. **Use .gitignore**: Exclude unnecessary files from your repository

### Example .gitignore
```
# Python
__pycache__/
*.py[cod]
*$py.class
venv/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Environment files
.env
.env.local
```

## Common Git Commands Cheat Sheet

| Command | Description |
|---------|-------------|
| `git init` | Initialize a new repository |
| `git clone <url>` | Clone a repository |
| `git status` | Show working tree status |
| `git add <file>` | Stage changes |
| `git commit -m <msg>` | Create a commit |
| `git push` | Push changes to remote |
| `git pull` | Fetch and merge remote changes |
| `git branch` | List branches |
| `git checkout <branch>` | Switch branches |
| `git merge <branch>` | Merge a branch |
| `git log` | View commit history |
| `git diff` | Show changes |

## Additional Resources

- [Official Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com)
- [GitLab Docs](https://docs.gitlab.com)
- [Atlassian Git Tutorials](https://www.atlassian.com/git/tutorials)

---

*Last updated: December 6, 2025*
