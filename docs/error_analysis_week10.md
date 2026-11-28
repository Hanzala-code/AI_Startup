# Week 10 error analysis
Only 2 of 38 questions failed, so the third row is an extra probe (stated honestly).

| # | Question | Gold file retrieved? | Type | Fix tried | Worked? |
|---|----------|----------------------|------|-----------|---------|
| 1 | Which mobile wallets can I pay with? | yes (payments_faq.pdf) | generation by the lab's rule (wrong file cited; the same fact is in cod_policy.pdf and returns_refunds.pdf, partly a labelling issue) | k = 6; stricter prompt v2 | No |
| 2 | Is a new customer with no order history treated as risky? | no (risk_labels_guide.md ranked 5th, outside top 4) | retrieval | k = 6; prompt v2 | k = 6 yes; prompt v2 no |
| 3 | Mera parcel wapas kar sakta hun kya? (extra probe) | no (none of the three methods had returns_refunds.pdf in the top 3) | retrieval | k = 6 | Partly. With k = 4 the model answered a different question (refusing the parcel at the door / RTO, citing `order_changes.pdf` and `shipping_policy.pdf`). With k = 6 the Urdu FAQ was retrieved and the answer became correct (return within 7 days if unused, cited `faq_urdu.txt`), but `returns_refunds.pdf` was still not retrieved, so the right answer came from a secondary source that happens to hold the same fact. Roman Urdu stays a weak spot: a real fix would be a Roman Urdu version of the returns policy or query translation before search. |

Dominant failure type for our product: retrieval ranking (paraphrased, keyword-poor or Roman Urdu questions fall below the top 4). Trade-off of k = 6: more text sent per call.
