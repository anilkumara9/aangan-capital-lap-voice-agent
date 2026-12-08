"""Aangan Capital LAP voice agent, deterministic version.

This file mirrors the system prompt in prompts/system-prompt.md.
It is not a demo. It runs the same eligibility rules, in the same
order, so the rules can be tested without a live call.

Run the tests with: python3 tests/run_tests.py
"""

import re

MAX_LOAN = 7500000
MIN_TENURE = 3
MAX_TENURE = 15

FIELD_ORDER = [
    "property_type",
    "ownership",
    "documents",
    "loan_amount",
    "occupation",
    "income_mode",
    "market_value",
    "tenure",
]

DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")

NUMBER_WORDS = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
    "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18,
    "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
    "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80,
    "ninety": 90, "hundred": 100,
}

DIGIT_WORDS = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
}


def spoken_digits(text):
    """Read a number spelled digit by digit, like five zero for 50.

    A caller correcting a misheard number often spells it this way.
    Adding the words would give the wrong total, so read them as digits.
    """
    words = re.findall(r"[a-z]+", text)
    digits = []
    for word in words:
        if word in DIGIT_WORDS:
            digits.append(DIGIT_WORDS[word])
        elif digits:
            break
    if len(digits) >= 2:
        return int("".join(digits))
    return None

QUESTIONS_EN = {
    "property_type": "First, can you tell me what kind of property it is? Is it a house or a flat, a shop or an office, or a factory?",
    "ownership": "Is the property in your name alone, or is it a joint property with family or partners?",
    "documents": "Do you have the original property documents with you, ready for verification?",
    "loan_amount": "How much would you like to borrow?",
    "occupation": "Are you salaried, or do you run your own business?",
    "income_mode": "And does your income come into your bank account, or do you get it in cash?",
    "market_value": "What is the current market value of the property, roughly?",
    "tenure": "In how many years would you like to repay the loan?",
}

QUESTIONS_HI = {
    "property_type": "सबसे पहले, क्या आप बता सकते हैं कि प्रॉपर्टी किस तरह की है? क्या यह घर या फ्लैट है, दुकान या ऑफिस है, या फैक्टरी है?",
    "ownership": "क्या प्रॉपर्टी केवल आपके नाम पर है, या यह परिवार या साझेदारों के साथ संयुक्त है?",
    "documents": "क्या आपके पास प्रॉपर्टी के मूल कागज़ात हैं, जाँच के लिए तैयार?",
    "loan_amount": "आप कितना लोन लेना चाहेंगे?",
    "occupation": "क्या आप नौकरी करते हैं, या अपना व्यवसाय चलाते हैं?",
    "income_mode": "और आपकी आय बैंक खाते में आती है, या नकद मिलती है?",
    "market_value": "इस प्रॉपर्टी की आज की बाज़ार कीमत लगभग कितनी होगी?",
    "tenure": "आप लोन कितने साल में चुकाना चाहेंगे?",
}


def clean(text):
    """Lowercase text and turn Devanagari digits into plain digits."""
    return text.translate(DEVANAGARI_DIGITS).lower()


def word_number(text):
    """Read a number written as words, like fifty, or five zero."""
    words = re.findall(r"[a-z]+", text)
    total = 0
    found = False
    for word in words:
        if word in NUMBER_WORDS:
            total += NUMBER_WORDS[word]
            found = True
    if not found:
        return None
    return total


def parse_money(text):
    """Parse an amount in rupees from a line of text.

    Handles 40 lakh, 1 crore, 50000, Rs 40,00,000, and fifty lakh.
    Returns rupees as an int, or None if no amount is there.
    """
    text = clean(text).replace(",", "")
    match = re.search(r"(\d+(?:\.\d+)?)\s*(crore|cr|करोड़)\b", text)
    if match:
        return int(float(match.group(1)) * 10000000)
    match = re.search(r"(\d+(?:\.\d+)?)\s*(lakh|लाख)", text)
    if match:
        return int(float(match.group(1)) * 100000)
    match = re.search(r"(\d+(?:\.\d+)?)\s*thousand", text)
    if match:
        return int(float(match.group(1)) * 1000)
    match = re.search(r"(?:rs\.?|rupees?)\s*(\d+(?:\.\d+)?)", text)
    if match:
        return int(float(match.group(1)))
    digits = spoken_digits(text)
    if digits is not None and ("lakh" in text or "लाख" in text):
        return digits * 100000
    if digits is not None and ("crore" in text or "करोड़" in text):
        return digits * 10000000
    number = word_number(text)
    if number is not None and ("lakh" in text or "लाख" in text):
        return number * 100000
    if number is not None and ("crore" in text or "करोड़" in text):
        return number * 10000000
    return None


def parse_years(text):
    """Parse a tenure in years from a line of text."""
    text = clean(text)
    match = re.search(r"(\d+)\s*(?:years?|yrs?|साल)", text)
    if match:
        return int(match.group(1))
    number = word_number(text)
    if number is not None and ("year" in text or "साल" in text):
        return number
    return None


def in_words_rupees(amount):
    """Say an amount in words a caller can check, like 40 lakh."""
    if amount >= 10000000 and amount % 10000000 == 0:
        return "%d crore" % (amount // 10000000)
    if amount % 100000 == 0:
        return "%d lakh" % (amount // 100000)
    return "Rs %d" % amount


def in_words_rupees_hi(amount):
    if amount >= 10000000 and amount % 10000000 == 0:
        return "%d करोड़ रुपये" % (amount // 10000000)
    if amount % 100000 == 0:
        return "%d लाख रुपये" % (amount // 100000)
    return "%d रुपये" % amount


def has_any(text, words):
    return any(word in text for word in words)


class Agent:
    """One call, from greeting to handoff or end."""

    def __init__(self, customer_name="Ramesh Kumar", language="en"):
        self.customer_name = customer_name
        self.language = language
        self.collected = {}
        self.state = "greeting"
        self.outcome = None
        self.end_reason = None
        self.callback_time = None
        self.pending = None
        self.over_limit = False
        self.history = []

    def questions(self):
        return QUESTIONS_HI if self.language == "hi" else QUESTIONS_EN

    def greeting(self):
        if self.language == "hi":
            return (
                "नमस्ते, मैं प्रिया बोल रही हूँ, आंगन कैपिटल से। "
                "क्या मैं %s जी से बात कर रही हूँ?" % self.customer_name
            )
        return (
            "Good morning, I am Priya calling from Aangan Capital. "
            "Am I speaking with %s?" % self.customer_name
        )

    def offer(self):
        if self.language == "hi":
            return (
                "आंगन कैपिटल के अपने ग्राहकों के लिए प्रॉपर्टी पर लोन की पेशकश है। "
                "आप अपनी प्रॉपर्टी पर 75 लाख रुपये तक का लोन ले सकते हैं। "
                "क्या मैं जल्दी से देख लूँ कि यह आपको ठीक बैठता है?"
            )
        return (
            "I am calling because Aangan Capital has a Loan Against Property "
            "offer for our existing customers. You can borrow against a "
            "property you own, up to 75 lakh. Would you like me to check "
            "quickly if this fits you?"
        )

    def confirm_line(self, field, value):
        if field in ("loan_amount", "market_value"):
            if self.language == "hi":
                return "तो यह %s है, यानी %s। क्या यह सही है?" % (
                    in_words_rupees_hi(value),
                    format(value, ",d"),
                )
            return "So that is %s, that is Rs %s. Is that right?" % (
                in_words_rupees(value),
                format(value, ",d"),
            )
        if field == "tenure":
            if self.language == "hi":
                return "तो यह %d साल है। क्या यह सही है?" % value
            return "So that is %d years. Is that right?" % value
        return ""

    def end(self, outcome, reason, line):
        self.outcome = outcome
        self.end_reason = reason
        self.state = "ended"
        return line

    def disqualify(self, reason, line):
        return self.end("disqualified", reason, line)

    def disqualify_lines(self, reason):
        if self.language == "hi":
            lines = {
                "agricultural": "धन्यवाद। यह पेशकश केवल आवासीय, वाणिज्यिक या औद्योगिक प्रॉपर्टी के लिए है, इसलिए खेती की ज़मीन इसमें नहीं आती। मैं आपका और समय नहीं लूँगी। धन्यवाद।",
                "no_documents": "धन्यवाद। इस पेशकश के लिए मूल कागज़ात जाँच के लिए तैयार होने चाहिए, इसलिए हम अभी आगे नहीं बढ़ सकते। जब आपके पास वे हों, तो आप हमें दोबारा कॉल कर सकते हैं। धन्यवाद।",
                "cash_income": "धन्यवाद। इस पेशकश के लिए आय बैंक खाते में आनी चाहिए, इसलिए नकद आय इसमें नहीं आती। मैं आपका और समय नहीं लूँगी। धन्यवाद।",
                "tenure": "धन्यवाद। इस पेशकश में चुकाने की अवधि 3 से 15 साल के बीच होनी चाहिए, इसलिए यह इसमें नहीं बैठता। धन्यवाद।",
                "amount_declined": "धन्यवाद। यह पेशकश 75 लाख रुपये तक की है, इसलिए मैं आपका और समय नहीं लूँगी। धन्यवाद।",
                "not_owner": "धन्यवाद। इस पेशकश के लिए प्रॉपर्टी आपके नाम पर होनी चाहिए, अकेले या संयुक्त रूप से। धन्यवाद।",
            }
        else:
            lines = {
                "agricultural": "Thank you for telling me. This offer is only for residential, commercial, or industrial property, so farm land does not fit it. I will not take more of your time. Thank you.",
                "no_documents": "Thank you. For this offer we need the original papers ready for checking, so we cannot go ahead right now. Once you have them, you can call us back. Thank you.",
                "cash_income": "Thank you for telling me. For this offer the income needs to come into a bank account, so cash income does not fit it. I will not take more of your time. Thank you.",
                "tenure": "Thank you. Under this offer the repayment period needs to be between 3 and 15 years, so that does not fit. Thank you.",
                "amount_declined": "Thank you. I understand. This offer goes up to 75 lakh, so I will not take more of your time. Thank you.",
                "not_owner": "Thank you. For this offer the property needs to be in your name, alone or jointly. Since it is not, it does not fit this time. Thank you.",
            }
        return lines[reason]

    def next_question(self):
        """Ask the next missing field, or hand over if none are left."""
        for field in FIELD_ORDER:
            if field not in self.collected:
                self.state = field
                return self.questions()[field]
        return self.end(
            "qualified",
            "all_checks_passed",
            "Thank you. You fit this offer. A senior loan expert will call "
            "you back shortly and tell you the exact interest rate and the "
            "next steps. Thank you for your time."
            if self.language == "en"
            else "धन्यवाद। आप इस पेशकश के लिए ठीक बैठते हैं। हमारे वरिष्ठ लोन विशेषज्ञ आपको जल्दी ही कॉल करेंगे और सही ब्याज दर और अगले कदम बताएँगे। आपके समय के लिए धन्यवाद।",
        )

    def ask_confirm(self, field, value):
        self.pending = (field, value)
        self.state = "confirming"
        return self.confirm_line(field, value)

    def accept_pending(self):
        field, value = self.pending
        self.pending = None
        if field == "loan_amount" and value > MAX_LOAN:
            self.over_limit = True
            self.state = "amount_over_limit"
            if self.language == "hi":
                return (
                    "यह पेशकश 75 लाख रुपये तक की है। क्या आप 75 लाख रुपये "
                    "के साथ आगे बढ़ना चाहेंगे, जो इस पेशकश में सबसे अधिक है?"
                )
            return (
                "This offer goes up to 75 lakh. Would you like to go ahead "
                "with 75 lakh, which is the most we can do under this offer?"
            )
        if field == "tenure" and not MIN_TENURE <= value <= MAX_TENURE:
            return self.disqualify("tenure", self.disqualify_lines("tenure"))
        self.collected[field] = value
        return self.next_question()

    def extract(self, raw):
        """Pull every field the customer mentioned in this one line.

        Returns a reply if a field fails at once, else None.
        Out of order answers are kept, not asked again.
        """
        text = clean(raw)

        if "property_type" not in self.collected:
            if has_any(text, ["agricultur", "farm land", "farmhouse", "खेत", "कृषि", "farm"]):
                return self.disqualify("agricultural", self.disqualify_lines("agricultural"))
            if has_any(text, ["house", "flat", "apartment", "residential", "मकान", "घर", "फ्लैट", "आवासीय"]):
                self.collected["property_type"] = "residential"
            elif has_any(text, ["shop", "office", "commercial", "दुकान", "ऑफिस", "वाणिज्यिक"]):
                self.collected["property_type"] = "commercial"
            elif has_any(text, ["factory", "industrial", "फैक्टरी", "औद्योगिक"]):
                self.collected["property_type"] = "industrial"

        if "ownership" not in self.collected:
            if has_any(text, ["joint", "with my wife", "with my brother", "with my family", "संयुक्त", "joint property"]):
                self.collected["ownership"] = "joint"
            elif has_any(text, ["sole", "my name alone", "only my name", "alone", "single owner", "केवल मेरे नाम", "सिर्फ मेरा"]):
                self.collected["ownership"] = "sole"
            elif has_any(text, ["not my name", "someone else name", "my father name only"]):
                return self.disqualify("not_owner", self.disqualify_lines("not_owner"))

        if "documents" not in self.collected:
            if self.state == "documents":
                if has_any(text, ["yes", "have them", "ready", "हाँ", "है", "original"]):
                    if not has_any(text, ["only copy", "photocopy", "xerox", "only a copy"]):
                        self.collected["documents"] = "original_available"
                elif has_any(text, ["no", "not", "only copy", "photocopy", "xerox", "नहीं"]):
                    if "original" not in text or "no" in text:
                        return self.disqualify("no_documents", self.disqualify_lines("no_documents"))
            elif has_any(text, ["original documents", "original papers", "मूल कागज़ात"]):
                self.collected["documents"] = "original_available"
            elif has_any(text, ["only a copy", "only photocopy", "photocopy only"]):
                return self.disqualify("no_documents", self.disqualify_lines("no_documents"))

        if "occupation" not in self.collected:
            if has_any(text, ["self employed", "self-employed", "own business", "my business", "व्यवसाय", "अपना काम", "business"]):
                self.collected["occupation"] = "self_employed"
            elif has_any(text, ["salaried", "i have a job", "i work", "salary", "नौकरी", "वेतन"]):
                self.collected["occupation"] = "salaried"
            elif has_any(text, ["pension", "retired"]):
                self.collected["occupation"] = "pension"

        if "income_mode" not in self.collected:
            if has_any(text, ["in cash", "cash in hand", "cash only", "नकद", "cash"]):
                if "bank" not in text:
                    return self.disqualify("cash_income", self.disqualify_lines("cash_income"))
                if has_any(text, ["mainly cash", "mostly cash", "main income is cash"]):
                    return self.disqualify("cash_income", self.disqualify_lines("cash_income"))
                self.collected["income_mode"] = "bank"
            elif has_any(text, ["bank", "account", "बैंक", "खाते"]):
                self.collected["income_mode"] = "bank"

        if "loan_amount" not in self.collected and self.pending is None:
            amount = None
            if has_any(text, ["worth", "value", "कीमत", "market value"]):
                pass
            elif has_any(text, ["need", "borrow", "want", "loan", "चाहिए", "लेना"]):
                amount = parse_money(text)
            elif self.state == "loan_amount":
                amount = parse_money(text)
            if amount is not None:
                return self.ask_confirm("loan_amount", amount)

        if "market_value" not in self.collected and self.pending is None:
            value = None
            if has_any(text, ["worth", "market value", "value is", "कीमत"]):
                value = parse_money(text)
            elif self.state == "market_value":
                value = parse_money(text)
            if value is not None:
                if "loan_amount" in self.collected and value == self.collected["loan_amount"]:
                    pass
                else:
                    return self.ask_confirm("market_value", value)

        if "tenure" not in self.collected and self.pending is None:
            years = None
            if has_any(text, ["year", "साल"]):
                years = parse_years(text)
            elif self.state == "tenure":
                years = parse_years(text)
            if years is not None:
                return self.ask_confirm("tenure", years)

        return None

    def process(self, raw):
        """Take one customer line and return the agent reply."""
        if self.outcome is not None:
            return "Thank you. Goodbye."
        text = clean(raw)
        self.history.append(("customer", raw))

        if self.state == "amount_over_limit":
            if has_any(text, ["yes", "ok", "fine", "go ahead", "हाँ", "ठीक"]):
                self.collected["loan_amount"] = MAX_LOAN
                self.over_limit = False
                return self.next_question()
            if has_any(text, ["no", "not", "नहीं"]):
                return self.disqualify("amount_declined", self.disqualify_lines("amount_declined"))
            return "Sorry, just to be clear, shall I note 75 lakh?"

        if self.pending is not None:
            field, value = self.pending
            if has_any(text, ["no", "not", "wrong", "नहीं", "गलत"]):
                new_value = None
                if field in ("loan_amount", "market_value"):
                    new_value = parse_money(text)
                if field == "tenure":
                    new_value = parse_years(text)
                if new_value is not None:
                    return self.ask_confirm(field, new_value)
                if field in ("loan_amount", "market_value"):
                    return "Sorry, could you say the amount once more?"
                return "Sorry, could you say the years once more?"
            if has_any(text, ["yes", "correct", "right", "that is right", "हाँ", "सही", "ठीक"]):
                return self.accept_pending()
            if field in ("loan_amount", "market_value"):
                new_value = parse_money(text)
                if new_value is not None and new_value != value:
                    return self.ask_confirm(field, new_value)
            if field == "tenure":
                new_value = parse_years(text)
                if new_value is not None and new_value != value:
                    return self.ask_confirm(field, new_value)
            return self.confirm_line(field, value)

        if has_any(text, ["existing loan", "already have a loan", "loan on this property", "have a loan", "reduce my emi", "lower my emi", "reduce the emi", "balance transfer", "transfer my loan", "emi kam", "पुराना लोन"]):
            if self.language == "hi":
                return self.end("transfer", "existing_loan", "धन्यवाद। लोन ट्रांसफर के लिए हमारे विशेषज्ञ आपको जल्दी ही कॉल करेंगे। मैं यह बात उन तक पहुँचा दूँगी। धन्यवाद।")
            return self.end("transfer", "existing_loan", "Thank you for telling me. For a loan transfer, a specialist will call you shortly. I will pass this on. Thank you.")

        if self.state == "greeting":
            if has_any(text, ["wrong number", "wrong person", "not me", "not him", "not her", "no such person", "गलत नंबर"]):
                if self.language == "hi":
                    return self.end("wrong_person", "wrong_person", "माफ़ कीजिए, यह बताने के लिए धन्यवाद।")
                return self.end("wrong_person", "wrong_person", "Sorry about that, thank you for telling me.")
            if has_any(text, ["busy", "call later", "in a meeting", "driving", "call me later", "बाद में", "व्यस्त"]):
                self.state = "callback_ask_time"
                if self.language == "hi":
                    return "कोई बात नहीं। मैं आपको दोबारा कब कॉल करूँ?"
                return "No problem at all. When would be a good time for me to call you back?"
            if has_any(text, ["yes", "speaking", "this is", "हाँ", "मैं हूँ", "yes i am"]):
                self.state = "offer"
                return self.offer()
            return self.greeting()

        if self.state == "callback_ask_time":
            self.callback_time = raw.strip()
            if self.language == "hi":
                return self.end("callback", "busy", "धन्यवाद, मैं %s पर कॉल करूँगी।" % self.callback_time)
            return self.end("callback", "busy", "Thank you, I will call you back at %s." % self.callback_time)

        if has_any(text, ["busy", "call later", "in a meeting", "driving", "call me later"]):
            self.state = "callback_ask_time"
            if self.language == "hi":
                return "कोई बात नहीं। मैं आपको दोबारा कब कॉल करूँ?"
            return "No problem at all. When would be a good time for me to call you back?"

        if has_any(text, ["not interested", "do not call", "don't call", "no need", "not required", "do not want"]):
            if self.language == "hi":
                return self.end("not_interested", "not_interested", "कोई बात नहीं, आपके समय के लिए धन्यवाद।")
            return self.end("not_interested", "not_interested", "No problem at all. Thank you for your time.")

        if self.state == "offer":
            if has_any(text, ["yes", "tell me", "ok", "go ahead", "हाँ", "बताइए", "sure"]):
                return self.next_question()
            if has_any(text, ["what is lap", "what does lap mean", "what is loan against property"]):
                if self.language == "hi":
                    return "इसका मतलब है कि आप अपनी प्रॉपर्टी को सुरक्षा के रूप में रखकर लोन लेते हैं, और प्रॉपर्टी आप ही के इस्तेमाल में रहती है। क्या मैं जल्दी से देख लूँ कि यह आपको ठीक बैठता है?"
                return "It means you take a loan keeping your own property as security with us, and you keep using the property as before. Would you like me to check quickly if this fits you?"
            return self.offer()

        if has_any(text, ["interest rate", "rate of interest", "what is the rate", "ब्याज दर", "rate kya"]):
            if self.language == "hi":
                line = "सही दर आपके मामले पर निर्भर करती है, और वरिष्ठ लोन विशेषज्ञ जब कॉल करेंगे तो आपको बता देंगे। मैं आपको गलत संख्या नहीं देना चाहती। "
            else:
                line = "The exact rate depends on your case, and the senior loan expert will tell you when they call back. I do not want to give you a wrong number. "
            return line + self.questions()[self.state] if self.state in self.questions() else line + self.next_question()

        if has_any(text, ["talk to a human", "speak to a human", "real person", "connect me to a person", "human"]):
            if self.language == "hi":
                line = "बिल्कुल। मैं यह बात वरिष्ठ लोन विशेषज्ञ तक पहुँचा दूँगी, और वे आपको जल्दी ही कॉल करेंगे। "
            else:
                line = "Of course. I will pass this to a senior loan expert, and they will call you back shortly. "
            return line + self.questions()[self.state] if self.state in self.questions() else line

        result = self.extract(raw)
        if result is not None:
            return result

        return self.next_question()
