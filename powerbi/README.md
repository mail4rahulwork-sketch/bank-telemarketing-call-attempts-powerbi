# Power BI files

- `Contacts.pq` and `Jobs.pq`: Power Query (M) that reads the two CSVs straight from this repo (anonymous access, no gateway needed).
- `model.tmdl`: the semantic model: tables, a month sort column, and the KPI measures (Clients Contacted, Call Attempts, Deposits Sold, Conversion %, Calls per Sale, Share of Calls, Share of Sales).

To rebuild: Power BI Desktop > Get data > Blank query > Advanced editor > paste each .pq, name the queries Contacts and Jobs, then add the measures from model.tmdl (or open it with Tabular Editor).

Numbers it should show with no filters: 41,188 clients, 1,05,754 call attempts, 4,640 deposits sold, 11.3% conversion, 22.8 calls per sale. Clients called 4+ times: 48.2% of call attempts, 12.0% of sales.

Honest note: I wrote these as Power BI model files and built the web version (index.html) from the same numbers. There is no published Power BI service report.
