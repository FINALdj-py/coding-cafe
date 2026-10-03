1. What did 'pwd' print?
pwd printed the path of the current folder the terminal is accessing.

2. What did 'ls -Force' show that plan 'ls' did not?
All files that are typically inaccessible to users are shown in 'ls -Force' and not in 'ls'.

3. Pick one line from 'ls'. What do you think the 'Mode' column means?
d-----        28/08/2025     23:24                Documents
Mode shows the type of file/folder, eg: d----- could stand for directory while -a---- could mean application.

4. Why does that work from where you are standing? Which kind of path is 'coding-cafe'? Absolute or Relative?
'coding-cafe\week02' is relative since it does not inlcude the full extent of the file path starting from partition (C:\). Absolute referencing works here since the terminal is currently accessing one of week02's parent directories.

5. 'mv' did two different jobs above. What were they?
'mv' both moved and renamed the READEME.md file.

6. How many folders are on your 'PATH'?
18.

7. **Write down exactly where your 'pyhon' lives** - the 'Source' column.
"C:\Users\djdhr\AppData\Local\Programs\Python"

8. They are, since we both installed Python on the default file path.

9. What exactly did the shell say? Explain the error in your own words, using the word **PATH**.
pyton : The term 'pyton' is not recognized as the name of a cmdlet, function, script file, or operable program. Check the spelling of the name, or if a path was included,
verify that the path is correct and try again.
At line:1 char:1
+ pyton
+ ~~~~~
    + CategoryInfo          : ObjectNotFound: (pyton:String) [], CommandNotFoundException
    + FullyQualifiedErrorId : CommandNotFoundException
the error arised since there was an error in spelling the path of the file.

10. '.venv' did not appear with plain 'ls'. Why not?
'.venv.' did appear with plain 'ls', don't know why though ¯\_(ツ)_/¯.

11.

12. Compare this with what you wrote down for question 7. Is it the same?
The source location differs. While Get-Command showed the general location of python inside Programs, after activating the .venv, Python appears inside the .venv

13. What is in the second list that was not in the first?
The following:
Package            Version
------------------ ---------
certifi            2026.7.22
charset-normalizer 3.5.1
idna               3.19
requests           2.34.2
urllib3            2.7.0

14. Where does 'python' point now?
Python now again points to the original location in AppData.

15. Find what the '-Recurse' flag does. Write it in your own words.
-Recurse essentially applies a search to all the files within a directory, not just the surface level files. For instance, if a directory has 3 subdirectories, -Recurse searches both the directory and subdirectories. 

16. What is the difference between what Ctrl + C and Ctrl + Z did?
Ctrl + C stops any currently running scripts/commands, while Ctrl + Z stops keyboard inputs, signalling that the user is done typing.