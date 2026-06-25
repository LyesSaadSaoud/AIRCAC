# Uploading This Code Package to GitHub

## Option A: GitHub website

1. Create a new repository on GitHub.
2. Name it something like `aircac-ai-assisted-coding-labs`.
3. Do not add another README if you will upload this package as-is.
4. Upload all files and folders from this package.
5. Commit with the message: `Initial AIRCAC lab code package`.

## Option B: Git command line

```bash
git init
git add .
git commit -m "Initial AIRCAC lab code package"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/aircac-ai-assisted-coding-labs.git
git push -u origin main
```

## Recommended repository settings

- Add a short description.
- Add topics such as `aircac`, `python`, `github-copilot`, `vscode`, and `research-automation`.
- Keep sensitive data out of the repository.
- Use synthetic sample data only.
