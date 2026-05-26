# Executive SQL Insights

## Dataset Health

- Orders analyzed: 1,200
- Unique customers: 1,189
- Date range: 2023-01-01 to 2025-06-30
- Duplicate rows removed: 0
- Missing coupon values were standardized as `NO_COUPON` so they can be grouped in SQL.

## Commercial Findings

1. **Top revenue product:** Chair leads product revenue with $195,620.11 across 178 orders.
2. **Strongest acquisition channel:** Instagram produced $275,285.45 in revenue and 259 orders.
3. **Most frequent order status:** Cancelled appears in 250 orders, worth $276,396.21 in gross revenue.
4. **Completed revenue base:** delivered and shipped orders contribute $488,759.90, which is the cleanest revenue base for operational planning.
5. **Premium order segment:** 180 orders are worth at least $2,000, making them useful for retention and service-quality prioritization.

## Recommendation

Focus the next business review on the top product-channel combinations, then compare completed revenue against cancelled and returned order value. This turns SQL output into a practical decision tool: where to push marketing, where to protect fulfillment, and where revenue is leaking before completion.

## Generated SQL Outputs

CSV result files are saved in `outputs/sql_results/`.
