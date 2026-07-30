# CFG-Assignments
## CFGDegree Foundation Module Assignments.

I'm Roselle, I've been working on Python foundations on and off since I had a **little girl**. I was thinking of ways forward for our future and fell in love with the weird and wonderful world of tech.

I've been utilising AI to help make a cosy game step by step, but this is *unfinished for now* - I'm struggling with the scope to this as I got greedy and added too many features. I've simplified this but will pick this up again once I have focused on work and upskilling in other areas like Cybersecurity

# Week 1, Assignment 1
## Tasks
<ins>Demonstrate these commands in a file:</ins>
```
Checking the status
Creating a branch
Adding files to a branch
Adding commits with meaningful messages
Opening a pull request
Merging and deploying to main branch
```
## Configuring my identity
Firstly I configured Git with my username and email, however came across an error `fatal: not in a git directory`. I ran `git-config -l --show-origin` to show the origin and quickly realised it was because my Github account was created with my other email, so I correctly configured my identity with the right email after. Then I checked the configuration with `git config --list`.

<img width="639" height="795" alt="Screenshot 2026-07-28 125934" src="https://github.com/user-attachments/assets/56322c14-8f95-4856-aaad-912e6a2d9a8b" />

# Git workflow
Once that was done I created an empty repository in the folder using `git init` and checked the status using `git status` where I came across some warnings.

<img width="546" height="426" alt="Screenshot 2026-07-28 130011" src="https://github.com/user-attachments/assets/66af888d-2527-4569-bf5a-5a8ee740cfd5" />
<img width="539" height="38" alt="Screenshot 2026-07-28 130024" src="https://github.com/user-attachments/assets/b97474e1-e233-4f03-9590-7c833dc0d365" />

I added the READme.md file I created in Notepad using `git add` and committed my first message using `git commit -m "..."`

<img width="370" height="128" alt="Screenshot 2026-07-28 130123" src="https://github.com/user-attachments/assets/0e2ffeb7-9695-4d0f-95aa-c01b85ff6925" />

Soon after I realised I *should have* created this repository in a specific folder called 'my-first-repo' and instead did it straight in my main folder in /c/Users/Roselle. I tried to search up a method to move this, but got a fatal error. I used Claude to find out why this happened and it firstly explained I did not need to use the whole command I found on git's manual. Then it explained that it would be better to remove the directory and recreate it once I moved into the right folder, this is because I would not want to include all the items in my main folder.

I used `rm -rf.git` to remove this repository. Moved READme.md into the right folder `mv READme.md my-first-repo`. Checked where I am using `pwd`, then changed directories using `cd` to `my-first-repo`. Then double checked it worked using `pwd`

<img width="561" height="330" alt="Screenshot 2026-07-28 130148" src="https://github.com/user-attachments/assets/825ba13c-ab77-4bef-b658-2f19d5dc8d4a" />

Finally once I resolved my issue, I created the repository again, added the READme.md and committed my first message again. I lastly checked my status using `git status` and it confirmed I was on my 'master' branch and there was nothing further to commit.

<img width="542" height="247" alt="Screenshot 2026-07-28 130204" src="https://github.com/user-attachments/assets/3b00b20f-fb21-4313-9e05-32b16de23d9d" />

I linked my local repository to a remote one on Github using `git remote add origin`. Then attempted to push my changes, but I got an error because my branch is called 'master' not 'main', so I changed that and it was successful. When I ran `git push` it confirmed it was up to date.

<img width="622" height="386" alt="Screenshot 2026-07-28 133021" src="https://github.com/user-attachments/assets/26bc2a97-ee77-4c21-b0fc-4e95a84cc6c1" />

## Cloning
I demonstrated creating a copy of an existing repository on github using `git clone`.

<img width="499" height="149" alt="Screenshot 2026-07-28 133849" src="https://github.com/user-attachments/assets/8d5074c0-8c3e-4145-9941-1451224ad7ba" />

## Next is creating and merging pull requests.
I firstly created a new branch called 'feature-branch' and switched to it using `git checkout -b feature-branch` and added the READme.md file to this using 'git add'.

Then I made changes to the READme.md file and checked that this change is ready to be committed using `git status`

<img width="473" height="166" alt="Screenshot 2026-07-28 163121" src="https://github.com/user-attachments/assets/4f024981-26de-4017-acf9-0e6d58b6cbc9" />

I then committed the change to the remote repository on Github using `git commit` and pushed the feature-branch to Github using `git push origin feature-branch` to compare the changes between my master branch and this feature branch, have it reviewed and accepted and then merged.

<img width="734" height="292" alt="Screenshot 2026-07-28 163131" src="https://github.com/user-attachments/assets/fee5a4da-a8ad-40b1-8256-880849a95cc5" />

On Github I compared the changes myself, accepted the change, and merged it.

## Adding .gitignore and requirements.txt

I demonstrated this on the feature-branch and created the files using `touch`.
<img width="517" height="139" alt="Screenshot 2026-07-28 202958" src="https://github.com/user-attachments/assets/9387f14a-da3f-4d8b-921d-67ebfb8bf538" />

I then used `git add` to add them to the staging area, and committed them. I didn't get screenshots but below I showed the log for the branch confirming this.

<img width="513" height="91" alt="Screenshot 2026-07-30 200753" src="https://github.com/user-attachments/assets/d0aa0479-b57e-445d-8bb5-d2747281cd6b" />

Lastly, I pushed it to my remote repo. Then compared the change and pulled it on Github to merge it with the master branch.

<img width="461" height="167" alt="Screenshot 2026-07-30 200819" src="https://github.com/user-attachments/assets/f665763a-1e93-4f40-ba38-cbf2db18d193" />

.gitignore is used to place untracked files for Git to ignore. Requirements.txt is used to list all the dependencies for the project, this is empty for mine.

