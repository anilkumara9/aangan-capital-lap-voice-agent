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

- Free trial: $10 in free credits on sign up. Retell own pricing
  FAQ, read by the research agent on 8 Dec 2026: new accounts get
  $10 in free credits at signup, with full platform access and no
  contract. Add a payment method when you are ready to keep calling,
  purchase phone numbers, or scale up. Retell own quick start doc
  says the same: $10 in free trial credits, no payment method
  required. You only need to add one if you want to purchase a
  phone number. No time limit stated. Third party checks say the
  $10 is once per email address; Retell own pages do not state
  that limit in the text read.
- Card: not needed for web test calls. Retell own quick start:
  web call testing works on a draft, unpublished agent with no
  payment method or phone number required. One caveat, unconfirmed
  for India: community reports show some signups hitting an SMS
  phone verification step that fails for some non US numbers.
  That could not be verified without signing up, so treat it as
  a possible blocker.
- Cost: $0.07 to $0.31 a minute, depending on the model and voice.
  The parts are published: $0.055 a minute for voice infrastructure,
  voices from $0.015 a minute, the language model on top, and
  $0.015 a minute for telephony on a Retell number. A Retell phone
  number costs $2 a month, $5 for toll free. At about $0.11 a minute
  for a plain build, $10 buys about 80 to 90 minutes of web calls.
  Prompt size quirk: prompts averaging over 4,000 tokens inflate
  billed time in proportion. For example a 4,800 token prompt bills
  20 percent more time. Our prompt is about 4,200 words, so it is
  likely over 4,000 tokens. Keep that in mind when budgeting the
  $10, and use a cheap model and a platform voice for the test calls.
- Hindi: supported, `hi-IN`. Retell language page lists Hindi among
  55 languages and 63 locales. Hindi text to speech is covered by
  Platform, MiniMax, Cartesia, Inworld, Fish Audio, ElevenLabs,
  and OpenAI. Hindi speech recognition is covered by Deepgram,
  Azure, Soniox, and AssemblyAI. Indian English `en-IN` is listed
  too, along with Kannada, Marathi, Tamil, and Urdu. Telugu,
  Bengali, Gujarati, Malayalam, and Punjabi are not listed.
  Nuance: the curated Platform voice library read lists only
  American, British, and Mexican accents, with no named Hindi or
  Indian accent Platform voice found. For Hindi you would need an
  ElevenLabs, OpenAI, Cartesia, or MiniMax voice, not the curated
  list. Hinglish code mixing is not promised in Retell own docs.
- Gender: there is no separate gender field in Retell. Gender is
  an attribute of the chosen voice. Pick a female voice to set
  the agent to female.
- Web test call: yes, free in the browser, from the Retell
  playground, on a draft agent. It uses the same agent, prompt,
  and voice as a phone call, and it appears in call history with
  a recording and a transcript. It needs a microphone and mic
  permission in the browser.
- Real outbound phone call: no, not on the free trial alone.
  Retell managed numbers are US and Canada only, $2 a month for
  a normal number. No Indian number can be bought from Retell,
  so caller ID would be a US or Canada number. Buying a number
  needs a payment method, through Stripe. KYC is mandatory before
  outbound calls: automatic if registration data passes, otherwise
  Persona with a government issued ID, and each person can verify
  only one account. India is a supported outbound destination
  from a Retell number, at $0.15 a minute through Twilio or $0.25
  through Telnyx, on top of the agent minute cost. Cheapest India
  outbound is about $0.22 a minute, mid range about $0.26 to
  $0.28 a minute. So $10 would buy roughly 22 to 45 minutes of
  India phone calls, if a number and KYC were already in place.
  Some newly purchased numbers also have a 2 minute hold on
  outbound calls.
- Public share link: no single public page link found. Dashboard
  call history shows the recording player, transcript, summary,
  and analysis, and you can copy the transcript, but sharing a
  filtered view is for workspace members only, not public. The
  API Get Call returns a transcript and a recording URL, a direct
  `.wav` file. By default that recording URL does not expire, so
  it is effectively anyone with the link, but the transcript has
  no equivalent public URL. Do not paste a default recording URL
  into a public submission without noting it is public and
  non expiring. The safe route is still to download both files
  and put them in Drive.
- Prompt, name, gender, voice: Agents tab, create an agent, choose
  Single prompt, paste the system prompt into the prompt or Global
  Prompt field. Via the API this is `general_prompt`. Set the
  agent name in the `agent_name` field, pick a voice from the
  library, and set the language to `en-IN` or `hi-IN`.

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

Retell first, because the $10 credit is bigger, the no card point
for web test calls is confirmed in Retell own docs, and the web
test call is free. Bolna second, because its Hindi voices are
stronger and its Indian English is better covered, and because a
real call to your own verified number is possible on the trial
without buying a number. If the submission must show a real call
to an Indian mobile, Retell is blocked without a payment card, a
$2 a month US number, and KYC with government ID, so plan for
that, or use Bolna for the phone call part.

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
- Retell pricing: https://www.retellai.com/pricing
- Retell quick start: https://docs.retellai.com/get-started/quick-start
- Retell language support: https://docs.retellai.com/build/language-support
- Retell platform voices: https://docs.retellai.com/build/platform-voices
- Retell international calls: https://docs.retellai.com/deploy/international-call
- Retell purchase number: https://docs.retellai.com/deploy/purchase-number
- Retell KYC: https://docs.retellai.com/accounts/kyc
- Retell session history: https://docs.retellai.com/features/session-history
- Retell Get Call API: https://docs.retellai.com/api-references/get-call
- Retell data map blog: https://www.retellai.com/blog/voice-ai-data-map
- Retell changelog, multilingual support and Hindi: https://www.retellai.com/changelog
- Retell languages, as quoted by TalkSorted: https://talksorted.com/voice-ai/retell-ai
