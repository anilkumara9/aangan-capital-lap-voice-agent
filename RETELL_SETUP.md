# Retell AI setup, as built on 8 Dec 2026

Platform: Retell AI, chosen by Akshay.
Account used: the Retell workspace already signed in on his Windows Chrome, Rahul Kumar, educationalpro6@gmail.com, workspace "campus pe", org org_NlBvJcsReftvyJju. Akshay said to use the account already added, not akshaykammar31@gmail.com.
Agent: Priya, agent_1ca235c17851a77c2705f9cb16, draft, not published.
Voice: Monika (en-IN), ElevenLabs, professional female Indian English.
Languages: English (US) plus Hindi (India) hi-IN.
Model: Tell 1, Retell default.
Prompt: the full prompt from prompts/system-prompt.txt was pasted into the agent and auto saved at 22:16 IST on 8 Dec 2026. Verified after a reload, Hindi section intact.
Cost shown by Retell: 7.1k to 9.2k tokens, $0.166/min. Free trial: $10.00 remaining, no card entered, no phone number bought.

## Live test calls: not done yet, and why

A live Retell web test call needs a person with a live microphone and speaker. The browser I used on this machine could not hear or speak, the call stayed on Connecting with an empty transcript, and Call History showed 0 sessions. I stopped rather than faking a call. No live recording or transcript exists yet, so none is in this repo or in the Drive folder. Do not label the simulated transcripts in tests/transcripts/ as Retell recordings. They are logic tests, run with python3 tests/run_tests.py, 15 passed, 0 failed.

To finish the live calls, open the Priya agent in Retell, open Manual Test, set customer_name Rohit Kumar and language_to_speak English for call 1, Hindi for call 2, then click Run test and speak as the customer:
1. English happy path: flat, sole, original papers ready, 40 lakh, salaried, bank, value 80 lakh, tenure 10 years.
2. Hindi happy path: same answers in Hindi.
3. English cash income: shop, joint, original papers ready, 50 lakh, self employed, cash. Priya should end the call there.
Save each recording and transcript from Call History into the Drive folder, and add a line to TESTING_NOTES.md saying what she got right and what she missed.
