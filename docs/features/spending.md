# Spending records

Afemel records finances; it does not transfer money, hold escrow, or verify every transaction. Display **Recorded spending** and clearly identify unverified owner-provided entries.

## Separate financial concepts

| Record | Meaning | Included in paid total |
|---|---|---|
| Budget line | Planned allocation by stage or category | No |
| Estimate | Forecast or quotation, with date and source | No |
| Commitment | Agreed future cost, such as an accepted contract | No |
| Payment or expense | Amount reported as paid | Yes, excluding reversed or duplicate entries |

An invoice is supporting evidence, not another paid transaction by itself. Link payments to commitments and receipts so the app does not count a quote, invoice, and payment three times. Support partial payments and distinguish remaining commitment from total commitment.

## Entry fields

Record project, category or stage, original amount, currency, transaction date, payee or description, record type, source, supporting receipt, creator, and verification status. Use exact decimal amounts or integer minor units, never floating point for currency.

Ghana cedi is the proposed project default. Preserve original currencies. If offering a combined reporting-currency total, record the exchange rate, source, and conversion date for each conversion. Until an FX method is implemented, show separate currency totals rather than silently adding unlike amounts.

## Editing permissions

Owners and finance-authorized admins create or correct records. Watchers have no spending access. Technicians may suggest estimates and see financial records only when explicitly granted access. An estimate suggestion does not silently modify the budget or ledger.

Do not erase a recorded payment to correct it. Use a reversal or adjustment linked to the original, with an actor, timestamp, and reason. Preserve budget revisions too. Flag likely duplicates for review without automatically removing legitimate repeated payments.

## Owner presentation

Show paid total, budget, remaining allocation, commitments, and estimates as distinct labeled values. A budget comparison is meaningful only when the data is reasonably complete; provide **Financial records incomplete** when the owner has not supplied all spending.

For example, a GHS 20,000 commitment with GHS 5,000 paid displays GHS 5,000 recorded spending and GHS 15,000 outstanding commitment. It does not show GHS 25,000 spent.

Keep Afemel's monitoring fees separate from the construction ledger. Spending data must never drive an unsupported physical completion percentage. Financial entry saves require server acknowledgment; draft entry support can be added later without pretending offline drafts are posted transactions.
