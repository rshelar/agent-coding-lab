# Problem Statement

## Build a Content Creation Squad agent system that:
1.	Accepts a topic from the user.
2.	Uses a Research role (LLM call) to generate exactly 5 bullet insights about the topic.
3.	Uses a Script role (LLM call) to convert those insights into a short-form vertical video script (~60 seconds, under 120   
    words, engaging tone).
4.	Uses a Validator role (LLM call) to ensure:

    •	The script is under 120 words.

    •	The tone is engaging and suitable for TikTok/Reels audience (18–35).

    •	The output contains clean text (no markdown or formatting artifacts).

5.	If validation fails:
    •	Revise the script once using validator feedback.
    
    •	Re-validate.
6.	Return the final validated script to the user.

## Constraints

•	Use structured JSON outputs for all LLM role calls.

•	Enforce schema validation for deterministic behavior.

•	Limit revision attempts to avoid infinite loops.

•	No UI required — CLI output is sufficient.

•	External APIs may be mocked.