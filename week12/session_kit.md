# Week 12 session kit (print or copy for each of the 5 sessions)

One member facilitates, one takes notes. Use a fresh app session and the frozen commit. Test five users from ONE real target group (store owners, COD or order-support staff), not classmates.

## 1. Consent script (read aloud)

**English**
```text
Thank you for helping. We are testing our app, not you: if something is
hard, that is our problem to fix. Please think aloud: say what you are
looking at, what you expect, and what confuses you. The session takes about
25 minutes. We will take notes but will not record your name, face, or voice
unless you agree. You can stop at any time. Is that OK?
```

**Roman Urdu**
```text
Shukriya ke aap ne waqt diya. Hum apni app test kar rahe hain, aap ko nahi:
agar kuch mushkil lage to woh hamari ghalti hai. Meherbani karke bolte jayen
ke aap kya dekh rahe hain, kya expect kar rahe hain aur kya samajh nahi aa
raha. Session takreeban 25 minute ka hai. Hum notes likhenge lekin aap ka
naam, chehra ya awaaz record nahi karenge jab tak aap ijazat na dein. Aap
kisi bhi waqt rok sakte hain. Kya yeh theek hai?
```
Never test with minors unless a guardian is present. Write consent (yes/no, date) on the sheet.

Add after the consent script: "The orders in this app are sample orders and the WhatsApp message is simulated. No real customer is contacted."

Brand-specific questions for each owner are in `sessions_plan.md`.

## 2. Plan (25 minutes)

| Min | Step |
|-----|------|
| 2 | Welcome and consent |
| 3 | Background questions (past behaviour) |
| 12 | Tasks T1 to T3 with think-aloud |
| 3 | SUS questionnaire |
| 5 | Debrief |

## 3. Background questions (ask about their life, not your idea)
1. Tell me about your store. What do you sell, and roughly how many orders a week?
2. How many are cash on delivery?
3. When did you last get a COD order you were unsure about? What did you do?
4. How do you verify COD orders today? Who does it, and how long does it take?
5. What happens when a COD parcel is refused or returned? What does it cost you?

*Roman Urdu:*
1. Apne store ke baare mein bataiye. Aap kya bechte hain aur hafte mein kitne orders aate hain?
2. In mein se kitne cash on delivery hote hain?
3. Aakhri baar kab ek COD order par shak hua? Aap ne kya kiya?
4. Aaj kal COD orders kaise verify karte hain? Kaun karta hai aur kitna waqt lagta hai?
5. Jab COD parcel refuse ya wapas aata hai to kya hota hai? Kitna nuqsaan hota hai?

## 4. Tasks (read one at a time; start the stopwatch)

| ID | English | Roman Urdu |
|----|---------|------------|
| T1 | A customer wants to pay cash on delivery for a large order. Find out the highest order value the store allows for cash on delivery. | Ek customer COD par bara order dena chahta hai. Pata karein store COD ke liye zyada se zyada kitni value ka order allow karta hai. |
| T2 | A customer messages about order ORD-1002. Find out where the order stands, whether the store's COD rules require it to be verified before dispatch, and where that rule is written. | Ek customer order ORD-1002 ke baare mein message karta hai. Pata karein order ki kya position hai, kya COD rules ke mutabiq dispatch se pehle verification chahiye, aur yeh rule kahan likha hai. |
| T3 | ORD-1002 needs to be checked with the customer. Get the customer contacted for verification. | ORD-1002 ko customer se verify karwana hai. Customer ko verification ke liye contact karwayen. |

Success = finished **without help**. Say nothing about button names.

## 5. Facilitation rules

| Do | Do not |
|----|--------|
| Ask "What are you thinking right now?" | Explain how the app works |
| Stay silent when they struggle, up to 2 minutes | Point at the right button |
| Ask "What did you expect to happen?" | Ask "Was that easy?" |
| Write down exact quotes | Defend the design or fix bugs mid-session |

Watch for: do they read the sources, do they notice the Confirm button, do they hesitate before clicking it, do they type Roman Urdu.

## 6. Session sheet (copy once per user)

```text
User: U__   Brand: ____________   Group: brand owners   Date: ________   Facilitator: ________
Notes taker: ________   Consent given: yes / no   Commit tested: ________
OK to name the brand? yes / no   OK to quote (with / without name)? yes / no / no
Background (how they verify COD today): ________________________________

Task | Success (1/0) | Seconds | Errors | Help given? | Quote
T1   |               |         |        |             |
T2   |               |         |        |             |
T3   |               |         |        |             |

SUS Q1..Q10 (1-5): __ __ __ __ __ __ __ __ __ __
Most confusing moment: _____________________________________________
Looked at sources? yes / no     Noticed Confirm button? yes / no
"When did you last have this problem, and what did you do?": __________
```

## 7. SUS statements (Brooke, 1996): 1 = strongly disagree, 5 = strongly agree

| # | Statement | Answer |
|---|-----------|--------|
| 1 | I think that I would like to use this system frequently. | |
| 2 | I found the system unnecessarily complex. | |
| 3 | I thought the system was easy to use. | |
| 4 | I think that I would need the support of a technical person to be able to use this system. | |
| 5 | I found the various functions in this system were well integrated. | |
| 6 | I thought there was too much inconsistency in this system. | |
| 7 | I would imagine that most people would learn to use this system very quickly. | |
| 8 | I found the system very cumbersome to use. | |
| 9 | I felt very confident using the system. | |
| 10 | I needed to learn a lot of things before I could get going with this system. | |

Score = 2.5 x [sum of odd (answer - 1) + sum of even (5 - answer)]. About 68 is average.

## 8. Debrief questions
1. What was the most confusing moment?
2. Which answer would you act on without checking it yourself? Why?
3. The app asked you to confirm before the WhatsApp message was sent. What did you think? Would you prefer it to send automatically?
4. What would make you stop using a tool like this?
5. What do you spend now, in time or money, on COD verification?
6. Who else should we talk to about this?

Do NOT ask: "Would you use this app?", "Do you like it?", "Was that easy?", "Is this a good idea?".

## 9. After each session (within 10 minutes)
- Finish the sheet while you remember; mark the most confusing moment and the best quote.
- Enter the rows into `sessions/obs.csv`, `sessions/sus.csv`, `sessions/issues.csv` (or the data cell in the notebook).
- Do not fix bugs until all five sessions are done.
- Thank the user; later tell them what you changed because of them.
