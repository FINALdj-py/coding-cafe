1) The --global flag sets your username and email for every Git repository on your system, but leaving it out applies those settings only to your current repository (or throws an error if you are not inside one).

2) The hidden folder .git appears, which contains all of Git's tracking data, configuration, commit history, and repository metadata.

3) Look at the "Untracked files" section in your git status output to count them, where files like .DS_Store, node_modules/, or .vscode/ appear as items generated automatically rather than written by you.

4) The files and directories specified inside your .gitignore file disappeared from the untracked list in git status.

5) It should be committed so that everyone working on the project shares the same rules for ignoring unwanted system, build, or temporary files.

6) It moved from "Untracked files" (or "Changes not staged for commit") to "Changes to be committed", moving the file from the Working Directory into the Staging Area.

7) Git printed a commit summary line showing the commit hash, message, and file stats, indicating the exact number of files changed (e.g., "3 files changed").

8) They are called the short commit hash (or short SHA-1), which acts as a unique ID to identify and reference that specific snapshot in Git history.

9) The four steps are edit → stage → commit → repeat.

10) README.md is special because GitHub automatically displays it on the repository’s front page as an introduction to the project.

11) gh auth login authenticates GitHub CLI and stores credentials securely, so GitHub does not ask for a password on every push.

12) The README.md is shown because GitHub automatically renders it on the repository’s front page.

13) No, pushing does not change local history; it only copies the commits to GitHub.

14) A private repository exists on GitHub but only authorized people can access it, while a nonexistent repository is not available on GitHub at all.


