# Day 4: The code you did not write

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day4.png)

> How: open Day 4 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day4.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Most of your app is other people's packages
- Old versions have known advisories
- Real projects run pip-audit (OSV database) in CI

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-devsecops-ai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-devsecops-ai.git` (first time only), then `%cd cbc-internship-devsecops-ai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-04` (it is fine if it is already there).
3. Make the file `day-04/deps.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-04/deps.py`. Colab: start a new cell with the line `%%writefile day-04/deps.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-04/deps.py`. Colab: `!python day-04/deps.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day4.png`.
6. Optional, on a laptop: `pip install pip-audit` and run it on a real project of yours.
7. Finish `day-04/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day4.png` and add the line `![output](output_day4.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 4: The code you did not write"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-devsecops-ai/tree/main/day-04 and check your files are there. Copy that address, paste it in the Day 4 box below and press Send. Day 5 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-devsecops-ai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Check requirements.txt of your practice shop against the advisory list and write each fix.

## Run
```
python day-04/deps.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
