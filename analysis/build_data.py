"""Rebuilds the small CSVs in /data from the UCI Bank Marketing file (bank-additional-full.csv).

Source: Moro, S., Cortez, P. and Rita, P. (2014). A Data-Driven Approach to Predict the
Success of Bank Telemarketing. Decision Support Systems. UCI Machine Learning Repository,
"Bank Marketing" dataset, CC BY 4.0. 41,188 real phone contacts, Portuguese bank, May 2008 - Nov 2010.

Note: I left out the 'duration' column on purpose. You only know how long a call lasted
after it's over, so it can't help decide who to call.
"""
import sys
import pandas as pd

src = sys.argv[1] if len(sys.argv) > 1 else "bank-additional-full.csv"
d = pd.read_csv(src, sep=";")
d["sub"] = (d["y"] == "yes").astype(int)
d["attempts"] = pd.cut(d["campaign"], [0, 1, 2, 3, 5, 1000], labels=["1", "2", "3", "4-5", "6+"]).astype(str)
d["age_band"] = pd.cut(d["age"], [0, 24, 34, 44, 59, 200], labels=["<25", "25-34", "35-44", "45-59", "60+"]).astype(str)
d["prev"] = d["poutcome"].map({"success": "yes_before", "failure": "no_before", "nonexistent": "new"})
months = ["mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
d["month"] = pd.Categorical(d["month"], months, ordered=True)

cube = (d.groupby(["month", "attempts", "prev", "age_band", "contact"], observed=True)
          .agg(clients=("sub", "size"), subs=("sub", "sum"), calls=("campaign", "sum"))
          .reset_index())
cube.to_csv("data/contacts.csv", index=False)

jobs = (d.groupby(["job", "prev", "age_band"], observed=True)
          .agg(clients=("sub", "size"), subs=("sub", "sum")).reset_index())
jobs.to_csv("data/jobs.csv", index=False)

print(len(d), d["sub"].sum(), round(d["sub"].mean() * 100, 2), "% subscribed")
print("call attempts:", d["campaign"].sum(), "| on clients called 4+ times:", d.loc[d.campaign >= 4, "campaign"].sum(),
      "| subs from them:", d.loc[d.campaign >= 4, "sub"].sum())
