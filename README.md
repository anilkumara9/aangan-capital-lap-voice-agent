# Aangan Capital LAP voice agent

A voice agent that calls existing customers of Aangan Capital, tells them
about a Loan Against Property offer of up to Rs 75,00,000, and checks if
they fit the offer. If they fit, a senior loan expert calls them back.
If they do not fit, the agent says so politely and ends the call.

The agent is Priya, female, professional and warm. She speaks English
by default and Hindi when the call is in Hindi. She runs on Retell AI.
See `RETELL_SETUP.md` for the live agent details.

## System design

![System design](docs/system-design.png)

The customer calls in, Priya in Retell checks the seven things, then
hands a qualified customer to a senior loan expert, a transfer customer
to a transfer specialist, and ends the call for everyone else. The
prompt and the Python tests live in GitHub, and call recordings and
transcripts go to Google Drive. The diagram is also in
[docs/system-design.html](docs/system-design.html) and
[docs/system-design-dark.png](docs/system-design-dark.png).
It was made with the stack-diagram skill
(`npx skills add caru-ini/stack-diagram`).

## Files

- `prompts/system-prompt.md` is the full system prompt. Paste it into
  Bolna or Retell as the agent instructions. It is 318 lines.
- `prompts/system-prompt.txt` is the same prompt as plain text, for
  pasting into a platform that does not take Markdown.
- `src/agent.py` is the same logic as a plain Python state machine.
  It exists so the rules can be tested without a live call. It is not
  a live voice agent on its own. The live agent is the prompt above,
  running on Bolna or Retell.
- `tests/scenarios.json` holds 15 simulated customer conversations.
- `tests/run_tests.py` runs them and writes a transcript for each one
  into `tests/transcripts/`.
- `TESTING_NOTES.md` says what was planned, what broke in testing,
  and what changed because of it.
- `PLATFORM_RESEARCH.md` compares Bolna and Retell for this job.
- `RETELL_SETUP.md` says how the live Retell agent is set up, and
  that the live test calls are still open.
- `docs/system-design.png` is the system design diagram, with the
  HTML version in `docs/system-design.html`.

## The rules, in short

Seven checks, in order:

1. Property type: house or flat, shop or office, or factory. Farm land
   does not fit.
2. Ownership: sole or joint, both fit.
3. Original property documents: must be ready. A photocopy does not fit.
4. Loan amount: 75 lakh or less. If they ask for more, offer 75 lakh.
   If they say no to 75 lakh, end the call.
5. Occupation and income: salaried or self employed, both fit, but
   the income must come by bank. Cash income does not fit.
6. Market value: take their best estimate, read it back, confirm it.
7. Tenure: 3 to 15 years. Less than 3 or more than 15 does not fit.

If a customer already has a loan on the property, or wants a lower EMI
on a loan they already have, stop the fresh loan checks. Say a loan
transfer specialist will call shortly, and end the call.

If all seven fit, say a senior loan expert will call back shortly with
the exact interest rate. The agent never quotes a rate, a fee, or an EMI
herself. She never asks for an OTP, Aadhaar, PAN, bank account, card,
or password. If a customer starts to give one, she stops them.

She asks one question at a time, in one or two short sentences. If a
customer gives answers out of order, she keeps them and does not ask
those questions again. If a question was skipped, she goes back to it
before handing over. She cannot hand over until all seven are answered.

Numbers are always read back in words and in digits, and confirmed,
before moving on. 15 and 50 sound alike on a phone line, and the agent
must not guess.

## How to run the tests

From the repo root:

```
python3 tests/run_tests.py
```

You need Python 3 only. No other packages. The run prints one line
per scenario, PASS or FAIL, and a total at the end. It also writes
15 transcript files into `tests/transcripts/`. All 15 pass at the
time of writing.

## How to use the prompt on a voice platform

Platform used: Retell AI. The agent Priya is already built there,
voice Monika (en-IN), English plus Hindi, model Tell 1, prompt pasted
and saved as a draft. See `RETELL_SETUP.md` for the full details.

1. Open the Priya agent in Retell.
2. Paste `prompts/system-prompt.txt` into the agent instructions,
   if it is not already there.
3. Set the variables the prompt uses: company_name Aangan Capital,
   agent_name Priya, agent_gender female, customer_name for each call,
   language_to_speak English or Hindi, and the date and time.
4. Make a web test call first, then a real call to your own number.
   Save the recording and the transcript for each call.

## What is still not done

This repo has the prompt, the code, the simulated tests, and the
system design diagram. It is pushed to GitHub at
https://github.com/anilkumara9/aangan-capital-lap-voice-agent, and
the prompts and transcripts are in a Google Drive folder set to
anyone with the link. What it does not yet have is a live call
recording, because that needs a person with a microphone to run
the Retell web test calls. Once those are done, their recordings
and transcripts go in the same Drive folder.
