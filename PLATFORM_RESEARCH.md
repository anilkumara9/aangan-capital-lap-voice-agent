# Platform research: Bolna vs Retell AI

Checked 8 Dec 2026. No account was created, no card was given, no
money was spent. Sources are the vendors own pricing and docs pages,
read that day, plus third party reviews that quote those pages.
Do not treat a vendor review as the vendor page itself. Where a
claim comes from a review, it says so below.

## Verdict

Use Retell AI first for the web test calls, and keep Bolna as the
Hindi backup. Neither platform gives a public anyone with the link
playback page for a call, as far as the pages checked show. So the
submission link will not be a Bolna or Retell link. It will be a
Google Drive folder with the downloaded recordings and transcripts,
set to anyone with the link. That matches what the submission form
asks for: a Drive folder link.

## Retell AI

- Free trial: $10 in free credits on sign up. Sources that quote
  the Retell pricing page give the same figure: Revoyant, checked
  19 Nov 2026, and Cozzo, checked 3 Dec 2026.
- Card: a third party review of the Retell pricing page says new
  accounts get $10 in free credits with no payment method required,
  granted once per email address, and browser test calls are free.
  A card is added only when you buy a phone number. That card point
  comes from a review, not from Retell own page, so confirm it at
  sign up before promising it.
- Cost: $0.07 to $0.31 a minute, depending on the model and voice.
  The parts are published: $0.055 a minute for voice infrastructure,
  voices from $0.015 a minute, the language model on top, and
  $0.015 a minute for telephony on a Retell number. A Retell phone
  number costs $2 a month. At about $0.11 a minute for a plain
  build, $10 buys about 90 minutes of calls.
- Hindi: supported. Retell own changelog lists Hindi among its
  multilingual languages, and its docs list Hindi, Tamil, Kannada,
  and Marathi, with mid call language switching. English India is
  also listed.
- Web test call: yes, free in the browser, from the Retell
  playground. It uses the same agent, prompt, and voice as a phone
  call, and it appears in call history with a recording and a
  transcript.
- Real outbound phone call: needs a Retell phone number, which
  costs $2 a month and is billed to a card, not from credits,
  according to the reviews quoted above. So a real phone call is
  not free on the trial, even though the minutes are. A web test
  call is the free route.
- Public share link: no evidence found that a Retell call can be
  shared as a public link. Recordings and transcripts live in the
  dashboard and through the API. Plan to download them and put
  them in Drive.
- Prompt, name, gender, voice: set in the agent builder. Paste the
  system prompt in as the instructions, set the agent language to
  English or Hindi, and pick a voice per agent. One agent per
  language is the clean way to do the Hindi call.

## Bolna

- Free trial: $5 in free credits on sign up, from Bolna own pricing
  page, read 8 Dec 2026. Every new account starts with $5 in free
  credits. There is no free plan beyond that.
- Card: not confirmed either way. No Bolna page found states that
  no card is needed, and no Bolna page found states that one is.
  Confirm it at sign up.
- Cost: headline rate 6 cents a minute, so $5 is up to about 83
  minutes at that rate. Bolna own pricing page also says telephony
  and a platform fee are added per minute, with no amount given,
  so the real minutes will be less. Calls stop when credits run out.
- Hindi: strong, and the best fit part of Bolna. Bolna docs list
  Hindi with transcribers and voices from Sarvam, Soniox, Gemini,
  Cartesia, ElevenLabs, Maya, and Kalpa Labs, 129 Hindi voices on
  Sarvam, and mid call switching between Hindi and English. Each
  language gets its own prompt, in its native script, and its own
  voice. Indian English is listed through Maya and Sarvam.
- Web test call: yes, in Agent Studio, listed as Web Call, talk to
  the agent in your browser, testing voice without using phone
  minutes. It appears in the same call history as phone calls,
  with a recording and a transcript.
- Real outbound phone call: yes on trial, but only to numbers
  verified once with a one time code. Bolna docs say trial accounts
  can only make calls to verified phone numbers, and each number
  is verified once from the dashboard. That means the test call
  goes to your own number, not to an evaluator number, unless
  the evaluator does the OTP step themselves. Bolna own shared
  number is used when no from number is given, so no number
  purchase is needed for a trial test call.
- Public share link: no evidence found. The debugging page link
  is on platform.bolna.ai and there is no statement that it works
  without a login. The API returns a recording URL, but it needs
  a bearer key, so it is not a public link either. Plan to
  download the recording and copy the transcript, and put them
  in Drive.
- Prompt, name, gender, voice: set in Agent Studio. Agent name,
  company name, languages, and gender, male or female, are set
  when the agent is built, and the gender picks a matching voice.
  The prompt is edited per language in the Agent tab.

## Which one for this assignment

Retell first, because the $10 credit is bigger, the card point is
clearer in the reviews, and the web test call is free. Bolna second,
because its Hindi voices are stronger and its Indian English is
better covered, and because a real call to your own verified number
is possible on the trial without buying a number.

For either one, the submission pack is the same: download each
call recording, copy each transcript, save them with the prompt
in a Google Drive folder, and set that folder to anyone with the
link. Do not promise the evaluator a live call to their number,
and do not promise a public Bolna or Retell playback link, because
neither was found.

## Sources

- Bolna pricing: https://www.bolna.ai/pricing
- Bolna agent setup: https://www.bolna.ai/docs/agent-setup/overview
- Bolna languages: https://www.bolna.ai/docs/customizations/languages/overview
- Bolna Hindi voices: https://www.bolna.ai/hindi-text-to-speech
- Bolna web calls: https://www.bolna.ai/web-calls
- Bolna outbound calling: https://www.bolna.ai/ai-outbound-calling
- Retell pricing, as quoted by Revoyant: https://www.revoyant.com/product/retell-ai
- Retell pricing, as quoted by Cozzo: https://cozzo.io/guides/retell-pricing
- Retell changelog, multilingual support and Hindi: https://www.retellai.com/changelog
- Retell languages, as quoted by TalkSorted: https://talksorted.com/voice-ai/retell-ai
