# Project 1: Linux Command Line Investigation

*SDEV 2300, Module 2. These instructions match the Canvas assignment. Canvas has the due date and the rubric.*

## What you will do

The `server` folder is a copy of part of the file system of a staging server named mustang-staging-01: configuration in `etc`, logs in `var/log`, user home folders in `home`, and the application in `opt`. You will investigate it using only the command line, the way an administrator would on a server that has no graphical interface.

## Part 1: Investigate the server (answers.txt)

Answer each question in `answers.txt` by replacing `???` with your answer. Every question can be answered with one command or a short pipeline. In `commands.md`, record the exact command you used for each one.

**Questions about the server folder**

| Question | What to find |
|---|---|
| q1 | How many regular files (not folders) are in `server/var/log` and all of its subfolders? |
| q2 | What port number is set in `server/etc/mustang/app.conf`? |
| q3 | How many lines in `server/var/log/auth.log` contain the text `Failed password`? |
| q4 | Which IP address appears in the most `Failed password` lines? |
| q5 | Which user's home folder contains a file named `TODO.txt`? (Give the user name.) |
| q6 | What is the name of the largest file in `server/opt/backups`? |
| q7 | Which file in `server/opt/app` is executable? |
| q8 | How many lines in `server/etc/hosts` are neither blank nor comments (lines starting with `#`)? |
| q9 | What is the value of `DB_HOST` in the hidden file in `server/opt/app`? |
| q10 | How many user home folders are in `server/home`? |

Check your answers at any time with `python -m pytest -v` from inside the `p01-linux` folder. The test file stores only scrambled (hashed) versions of the answers, so it tells you whether each answer is right without revealing it.

## Part 2: Administer your own environment (sysadmin.md)

Your cloud development environment is a real Linux system. Create `sysadmin.md` and, for each task below, record the command you ran and the important part of its output (as text, not a screenshot), with one sentence explaining what the output tells you.

1. Who you are logged in as, and which groups you belong to (`whoami`, `id`).
2. The computer's host name and Linux kernel version (`hostname`, `uname -r`).
3. How much disk space is free on the root file system, in human-readable units (`df -h /`).
4. How much memory is in use (`free -h`).
5. The five processes using the most memory (`ps aux --sort=-%mem | head -6`).
6. How long the system has been running (`uptime`).
7. The folders in your `PATH` environment variable, one per line (`echo "$PATH" | tr ':' '\n'`).
8. The permissions of a file, in both symbolic and number form (`ls -l` and `stat -c %a`), and what each part means.

## Part 3: Your first script (hello.sh)

Create `hello.sh` in the `p01-linux` folder. It must start with the line `#!/usr/bin/env bash` and print `Hello from` followed by the computer's host name (use `$(hostname)`). Make it executable with `chmod +x hello.sh` and run it with `./hello.sh`. The tests check both.

## Steps

1. Create a branch named `p01-linux`. Change into the `p01-linux` folder.
2. Complete Parts 1, 2, and 3. Run `python -m pytest -v` until all 12 tests pass.
3. Commit `answers.txt`, `commands.md`, `sysadmin.md`, and `hello.sh`. Check that Git kept the executable permission: `git ls-files -s hello.sh` should begin with `100755`.
4. Push, open a pull request into `main`, and merge it.

## Useful commands

`ls -la`, `cd`, `pwd`, `find`, `grep` (with `-c`, `-v`, `-i`), `wc -l`, `sort`, `uniq -c`, `head`, `tail`, `cut`, `awk '{print $1}'`, `cat`, `less`, `du -h`, and the pipe `|`, which sends one command's output into the next command. The Linux Command Line book and the MIT Missing Semester lectures in the Module 2 Overview explain each one.

## What to submit

Submit the URL of your merged pull request.
