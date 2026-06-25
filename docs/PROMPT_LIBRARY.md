# Copilot Prompt Library for Non-Coders

## General script prompt

```text
I am using Visual Studio Code with GitHub Copilot Chat.
I have [describe input file or folder] located at [path or filename].
The task is to [specific action].
Important rules:
- Do not overwrite original files.
- Save outputs in a new file or folder.
- Add comments explaining each step.
Please write a small Python script that performs only this task.
After the code, list three checks I should perform to verify the result.
```

## Explain code

```text
Explain this code line by line for a beginner. Identify what files it reads, what files it writes, and what assumptions it makes. Then list three ways I can verify the output.
```

## Fix an error

```text
Here is the exact traceback from VS Code:
[paste traceback]
Explain the error in plain language. Identify the likely cause. Suggest the smallest code change to fix it. Do not rewrite unrelated parts of the script.
```

## Add validation

```text
Add validation checks to this script so it confirms that the required input columns exist, the output file was created, and the number of processed rows is printed.
```

## Make a chart

```text
Using pandas and Matplotlib, create a [bar/line/scatter] chart from [file.csv]. Use [x column] for the x-axis and [y column] for the y-axis. Add a title, axis labels, and save the figure as [figure.png].
```

## Write a README

```text
Write a short README for this script. Include purpose, required libraries, input files, output files, how to run it, and verification steps. Keep it suitable for a non-coder.
```
