# Safety and Verification Guide

## Core rule

AI-generated code is draft code. Treat every script as untrusted until you have read it, tested it, and verified the output.

## Before running a script

- Work on a copy of the data.
- Confirm the input file names and folder paths.
- Read the code or ask Copilot to explain it line by line.
- Look for dangerous operations such as deletion, overwriting, network requests, credentials, or shell commands.
- Start with a tiny test file where the correct answer is known.

## After running a script

- Check row counts before and after cleaning.
- Open the output file manually.
- Compare a few values against the original data.
- Verify charts against the data table.
- Save the prompt, script, output, and verification notes.

## Sensitive data reminder

Do not paste student records, human-subjects data, health-related information, unpublished manuscripts, proprietary data, confidential institutional records, credentials, or access tokens into AI tools unless the workflow is approved by the relevant institutional policy and project protocol.
