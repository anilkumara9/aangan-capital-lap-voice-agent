# Testing notes

What was planned, what was tried, what broke, and what changed.

## Situations planned for

The prompt was written for the seven checks in the brief, plus the
cases real customers create that the brief does not spell out:

- Wrong person, third person answering, customer is busy, customer
  is not interested, customer wants a human now, customer wants
  WhatsApp, customer wants a callback at a fixed time, customer is
  angry, customer asks what LAP means.
- Customer asks for the interest rate, the fees, the documents list,
  or the nearest branch in the middle of the checks. The agent answers
  in one line, does not quote a number, and goes back to the question
  she was asking.
- Multiple properties, joint owner not present, property under dispute,
  property value unknown, mixed bank plus cash income, self employed
  with no bank proof, pension income in the bank.
- Vague answers: around 50 lakh, 40 to 50 lakh, 10 to 12 years.
  The agent pins one number down and confirms it.
- Two answers in one sentence, and answers given out of order.
  The agent keeps them and does not re-ask.
- Bad transcripts: 15 heard as 50, lakh heard as thousand, Hindi
  words coming through as odd English, half sentences, background
  noise. The agent reads numbers back in words and digits, asks for
  a repeat once in different words, and if it is still unclear, moves
  on and comes back to it at the end.
- Safety: the customer offers an OTP, Aadhaar, PAN, or bank details.
  The agent stops them and says she does not need those on this call.

## What was tested

15 simulated conversations in `tests/scenarios.json`, run through the
state machine in `src/agent.py` with `python3 tests/run_tests.py`.
Each run writes a transcript to `tests/transcripts/`. The list:

1. Happy path, English
2. Happy path, Hindi
3. Agricultural property, disqualify
4. Cash income, disqualify
5. No original documents, only a photocopy, disqualify
6. Tenure 20 years, disqualify
7. Asks 90 lakh, accepts 75 lakh, then qualifies
8. Transfer, already has a loan on the property
9. Transfer, wants a lower EMI
10. Busy, callback at a fixed time
11. Wrong person
12. Out of order answers, four in one line
13. ASR number confusion, 15 lakh corrected to 50 lakh
14. Asks interest rate mid call, then continues and qualifies
15. Mixed bank plus cash income, main income by bank, qualifies

Result: 15 passed, 0 failed.

## What broke, and what changed

Three real bugs showed up in the first test run, when only 12 of
15 passed. All three were fixed in the code and in the prompt, and
the run was repeated until all 15 passed.

1. The agent repeated the first question forever. After the customer
   answered property type and ownership, the agent asked about
   property type again, and never moved on. The cause was in the code:
   after reading a turn, it re-asked the current question instead of
   moving to the next missing one. The fix was to always move to the
   next missing check after a turn, unless a number is waiting for
   confirmation. The prompt was also tightened: if a question was
   skipped, go back to it, and never ask an answered question again.
   This bug also hid the no documents case, because the agent never
   reached the documents question at all.

2. Hindi amounts did not parse. A customer saying 40 लाख was not
   read as 40 lakh, because the code only looked for the English word
   lakh. The Hindi call stalled at the loan amount. The fix was to
   accept लाख and करोड़ as units, in the code, and to keep the Hindi
   prompt section in proper Hindi, not Hinglish.

3. Fifty spelled as five zero added up to 55. When the customer
   corrected 15 lakh by saying fifty lakh, five zero, the code added
   fifty plus five and got 55 lakh. That is exactly the kind of
   mistake the prompt warns about. The fix was to read digit by digit
   spellings as digits, so five zero means 50, and to keep the
   read back and confirm step for every number, so a wrong number
   gets caught by the customer before the agent moves on.

## What was not tested live yet

The simulated tests check the logic. They do not check a real voice,
a real phone line, or a real speech to text service. Those need a
live call on Bolna or Retell, at least one in Hindi, with the
recording and transcript saved. That step is still open, because it
needs an account and a phone number. See the README for what is
still blocked.

## Live Retell attempt, 8 Dec 2026

Retell agent Priya was built and the full prompt was pasted and saved. A web test call was tried from the browser on this machine. It stayed on Connecting for about two minutes with an empty transcript, the browser could not read the page audio, and no microphone prompt appeared. Call History showed 0 sessions, so no call was recorded and nothing was spent. The free trial still shows $10.00. This is a microphone limit on that browser, not a prompt failure. The live calls still need a person with a microphone, using the three scripts in RETELL_SETUP.md.
