# Bank telemarketing: who is worth another call?

A Power BI style report on 41,188 real phone contacts from a Portuguese bank's term deposit campaign (UCI Bank Marketing data, May 2008 to Nov 2010).

**Live web version:** https://mail4rahulwork-sketch.github.io/bank-telemarketing-call-attempts-powerbi/

![Dashboard](screenshots/dashboard.jpg)

## The question
If you run a calling team, when do you stop calling the same customer? And who should get the call first?

## What the data says
- 11.3% of clients took a term deposit. It took 22.8 call attempts per sale on average.
- Clients who were called 4 or more times used up **48% of all call attempts** but brought in only **12% of the sales**. Conversion falls from 13.0% on the first call to 5.5% after six or more.
- Clients who said yes in a previous campaign converted at **65.1%**, with under 3 calls per sale. Only 1,373 of them were in the list.
- May had the most contacts (13,769) and the worst conversion (6.4%). Mar, Sep, Oct and Dec converted at 44-50%, but on very small volumes.
- Mobile contacts converted at 14.7% vs 5.2% on landline (54.5 call attempts per landline sale).

![Calls vs sales](screenshots/calls-vs-sales.jpg)


## What I'd tell the campaign manager
1. Put a cap of 3 attempts per client and move that time to fresh leads. Half the dialling effort is going into the least likely people.
2. Call previous "yes" customers first. Tiny list, best return.
3. Don't judge the team on May. Busy months pull the rate down; compare like with like.
4. Prefer mobile numbers when both are available.

## How I built it
1. Downloaded the UCI file and wrote `analysis/build_data.py` to group it into two small CSVs (month, attempt band, previous outcome, age band, contact type). Raw file stays out of the repo.
2. Defined the KPIs before any chart: clients, call attempts (sum of the campaign column), sales, conversion, calls per sale.
3. Wrote the Power Query and the measures in `powerbi/` (model.tmdl), then built the same report as a web page (index.html, Chart.js) so anyone can open it without Power BI.
4. Checked the totals in the page against pandas before publishing.

## What surprised me / what I got wrong first
- The file I downloaded was called bank-full, so I expected 45,211 rows. It had 41,188 and extra columns like euribor3m. It was actually the "bank-additional-full" version. Small thing, but it changed every total, so I now check row counts before writing anything.
- Call duration is the strongest signal in this file and I nearly built the report around it. But you only know how long a call lasted after it's over, so it can't help decide who to call. I left it out.

## What I'd improve next
- Split by year, since 2008-2010 includes the financial crisis and rates move a lot.
- Add a simple "who to call next" score using only what's known before the call.

![Filtered to clients who said yes before](screenshots/filter-said-yes-before.jpg)

## Files
- `index.html` web version (GitHub Pages)
- `data/contacts.csv`, `data/jobs.csv` aggregated data
- `analysis/build_data.py` rebuilds the CSVs from the UCI file
- `powerbi/` Power Query, model and measures

## Data and licence
Moro, S., Cortez, P. and Rita, P. (2014). A Data-Driven Approach to Predict the Success of Bank Telemarketing. Decision Support Systems. UCI Machine Learning Repository, Bank Marketing, CC BY 4.0. Code under MIT.
