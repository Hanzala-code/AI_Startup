# Week 12: Check Your Understanding

Each member must rewrite these in their own words in the team README under their own name. Model answers with working:

**1. With L = 0.31, what share of usability problems do 3 users find?**
1 - (1 - 0.31)^3 = 1 - 0.69^3 = 1 - 0.3285 = 0.6715, so **about 67%**.

**2. A tester answers 5, 1, 5, 1, 5, 1, 5, 1, 5, 1. What is the SUS score?**
Odd items (Q1, 3, 5, 7, 9) = 5, each contributes 5 - 1 = 4, total 20. Even items (Q2, 4, 6, 8, 10) = 1, each contributes 5 - 1 = 4, total 20. SUS = (20 + 20) x 2.5 = **100**.

**3. 3 of 5 users succeeded. Compute the adjusted Wald 95% interval.**
z = 1.96, z^2 = 3.8416. Adjusted p = (3 + 3.8416/2) / (5 + 3.8416) = 4.9208 / 8.8416 = 0.5566. Half-width = 1.96 x sqrt(0.5566 x 0.4434 / 8.8416) = 1.96 x 0.1671 = 0.3275. Interval = 0.2291 to 0.8841, so **23% to 88%**.

**4. Why is "Would you use this app?" a poor interview question?**
It asks about an imagined future, people answer politely, and compliments are noise. Past behaviour, money and time are signal. Ask "When did you last need to verify a COD order? What did you do? What did it cost you?" instead.

**5. A severity-4 issue hit one user; a severity-2 issue hit five. Which do you fix first, and why?**
The severity-4 issue. Severity-4 problems (crashes, data loss, wrong actions) are blockers and are fixed first however rare. Severity x users would rank it lower (4 vs 10), which is why the blocker rule exists. In our app a wrong or unconfirmed WhatsApp message would be a severity-4 issue.

**6. Why does the interface receive a `pending_action` instead of the agent calling `input()`?**
A web page cannot block on a terminal prompt. The agent returns the action it wants; the UI shows Confirm and Cancel, and only a click on Confirm calls `execute_action`. The Week 11 safety property (no side effect without human confirmation) survives in the interface, and the decision is made by the user in the browser, not by text the model could be tricked into producing.

---
## Member answers (rewrite in your own words)

### Shoaib ur Rehman
1. 
2. 
3. 
4. 
5. 
6. 

### Raheel Ijaz
1. 
2. 
3. 
4. 
5. 
6. 

### Muhammad Hanzala
1. 
2. 
3. 
4. 
5. 
6. 
