# Checkout test — variation answers

> **ANSWER KEY — open only after you have run your own audit.**

## banner_test_variation

- Allocation: control 5500, treatment 4500 (expected 5000 each on a planned 50/50).
- SRM chi-square = 100.00, p = < 0.001.
- Conversion: control 550/5500 = 10.00%; treatment 540/4500 = 12.00%.
- Difference 2.00 percentage points; 95% CI 0.76 to 3.24 points; z = 3.19; p = 0.0014.

## checkout_redesign_variation

- Allocation: control 6010, treatment 5990 (expected 6000 each on a planned 50/50).
- SRM chi-square = 0.03, p = 0.8551.
- Conversion: control 613/6010 = 10.20%; treatment 671/5990 = 11.20%.
- Difference 1.00 percentage points; 95% CI -0.10 to 2.11 points; z = 1.78; p = 0.0757.
- Refund guardrail: control 13/613 = 2.12%; treatment 17/671 = 2.53%; difference 0.41 points, 95% CI -1.23 to 2.06 points.
- Median latency guardrail: control 1.82 s, treatment 1.85 s.

## Decisions

- Banner test: allocation failed (5,500/4,500 on a planned 50/50). Hold it; report no lift, however pretty the conversion gap looks.
- Checkout variation: allocation clean. Judge the lift by its interval, check the refund guardrail interval, and state the decision separately from the banner test.
- Same audit order as Chapter 19: allocation first, lift second, guardrails always.
