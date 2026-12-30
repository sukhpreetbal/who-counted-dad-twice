# Checkout test — Chapter 20 fresh extract answers

> **ANSWER KEY — open only after you have run your own audit.**

## checkout_fresh

- Allocation: control 8012, treatment 7988 (expected 8000 each on a planned 50/50).
- SRM chi-square = 0.04, p = 0.8495.
- Conversion: control 801/8012 = 10.00%; treatment 879/7988 = 11.00%.
- Difference 1.01 percentage points; 95% CI 0.06 to 1.96 points; z = 2.08; p = 0.0378.
- Refund guardrail: control 16/801 = 2.00%; treatment 21/879 = 2.39%; difference 0.39 points, 95% CI -1.01 to 1.79 points.
- Median latency guardrail: control 1.79 s, treatment 1.84 s.

## search_test_fresh

- Allocation: control 5005, treatment 4995 (expected 5000 each on a planned 50/50).
- SRM chi-square = 0.01, p = 0.9203.
- Conversion: control 505/5005 = 10.09%; treatment 498/4995 = 9.97%.
- Difference -0.12 percentage points; 95% CI -1.30 to 1.06 points; z = -0.20; p = 0.8418.

## Decisions

- Check allocation before lift on both experiments, out loud, before opening this file.
- State each decision separately, with its interval; a guardrail interval that includes harm is uncertainty to monitor, not proof of safety.
