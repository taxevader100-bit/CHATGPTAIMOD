# CHATGPTAIMOD

## Pushing an update to GitHub

The mod is edited in `Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod`. This repository is a copy of that folder, kept in `%TEMP%\CHATGPTAIMOD` (any folder works).

One-time setup:
1. Install Git for Windows: `winget install --id Git.Git -e --source winget`.
2. Clone the repository: `git clone https://github.com/taxevader100-bit/CHATGPTAIMOD.git` into `%TEMP%` (creates `%TEMP%\CHATGPTAIMOD`).

Each update (Git Bash, from the clone folder):
1. Copy the mod folder over the clone, keeping the repository's own files:
   ```
   rsync -a --delete --exclude .git --exclude README.md --exclude .gitattributes --exclude .gitignore "/c/Users/Jim Jacobe/Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod/" ./
   ```
   Without rsync, use PowerShell instead: `robocopy "C:\Users\Jim Jacobe\Documents\Paradox Interactive\Hearts of Iron IV\mod\chatgptaiclubmod" . /MIR /XD .git /XF README.md .gitattributes .gitignore`
2. Stage and commit:
   ```
   git add -A
   git commit -m "Describe the update"
   ```
3. Push:
   ```
   git push origin main
   ```
   The first push opens a GitHub sign-in page in the browser (Git Credential Manager). After signing in, the login is saved in Windows Credential Manager and later pushes need no sign-in.
   When the push is run by an AI agent whose shell disables prompts, run it as:
   ```
   GCM_INTERACTIVE=always GIT_TERMINAL_PROMPT=1 git -c credential.helper=manager push origin main
   ```

To revoke access: remove the `git:https://github.com` entry in Windows Credential Manager, or revoke "Git Credential Manager" under GitHub → Settings → Applications.
