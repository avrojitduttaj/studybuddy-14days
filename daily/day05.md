# Day 5 – Structured Output: Flashcards and Quizzes

**Date:** 25/12/2026  
**Topic:** Personal Finance Basics in India (SIP, Emergency Fund, CIBIL Credit Score)

## What I Learned
- Free text breaks application code because formatting varies between runs.
- **Pydantic** defines strict schemas with field types, descriptions, and validators (`@field_validator`).
- **`with_structured_output()`** returns typed Python objects directly from the LLM instead of raw strings.
- **Validation still matters:** A schema guarantees the shape (an integer index), not the bounds (0–3) or factual accuracy.

## Files Added / Updated
- `studybuddy/schemas.py` — `Flashcard`, `FlashcardSet`, `QuizQuestion`, `QuizSet`
- `studybuddy/chains.py` — added `make_flashcards()` and `make_quiz()`
- `day05_experiment.py` — prints 5 flashcards and runs an interactive 3-question CLI quiz

## Terminal Quiz Output
`=== Generating 5 Flashcards: Personal Finance Basics in India (SIP, Emergency Fund, and CIBIL Credit Score) ===

Topic: Personal Finance Basics in India (5 cards)

Card 1
  Q: What does SIP stand for and why is it popular among Indian investors?
  A: Systematic Investment Plan; it lets you invest small, regular amounts in mutual funds, benefiting from rupee‑cost averaging and compounding.

Card 2
  Q: What is the recommended size of an emergency fund for an Indian household?
  A: Typically 3–6 months of essential expenses, roughly ₹50,000 to ₹2 lakh depending on your lifestyle.

Card 3
  Q: Where can you open a SIP account in India?
  A: Through banks, mutual‑fund distributors, or online platforms such as Zerodha Coin, Groww, Paytm Money, etc.

Card 4
  Q: What is the CIBIL Credit Score range and what score is considered good for loan approvals?
  A: Scores range from 300 to 900; a score of 750 or higher is viewed as good and eases loan approvals.

Card 5
  Q: How does a high CIBIL score affect the interest rate on a personal loan in India?
  A: A higher score signals lower risk, so lenders offer lower interest rates and more favorable loan terms.

=== Generating 3-Question Quiz: Personal Finance Basics in India (SIP, Emergency Fund, and CIBIL Credit Score) ===

Q1. What is the primary advantage of a Systematic Investment Plan (SIP) in mutual funds?
   [0] Rupee cost averaging, which reduces the impact of market volatility
   [1] Guaranteeing a fixed return irrespective of market conditions
   [2] Providing tax exemption on all earnings
   [3] Allowing investors to withdraw funds without any exit load
Your answer (0-3): 1
Wrong. Correct answer: [0] Rupee cost averaging, which reduces the impact of market volatility
Why: SIP spreads investments over time, achieving rupee cost averaging and mitigating short‑term market fluctuations.

Q2. According to Indian financial planning guidelines, an emergency fund should ideally cover:
   [0] 3 to 6 months of essential living expenses
   [1] Only one month of rent and utilities
   [2] All future large purchases like a car or house
   [3] The total amount of all outstanding loans
Your answer (0-3): 0
Correct!

Q3. A CIBIL credit score of 750 in India generally indicates:
   [0] Good creditworthiness, likely to get loans at favorable rates
   [1] Poor credit history, making loan approval unlikely
   [2] Neutral score, requiring a co‑applicant for any loan
   [3] Excellent score, guaranteeing loan approval without any documentation
Your answer (0-3): 1
Wrong. Correct answer: [0] Good creditworthiness, likely to get loans at favorable rates
Why: Scores above 750 are considered good and signal lenders that the borrower is reliable, often resulting in better loan terms.

=== Final Score: 1/3 ===`

## One Thing the Model Got Wrong (or Almost Broke)
`all 3 correct answers landed at index [0]. Schemas guarantee shape, not randomness—shuffle in code`