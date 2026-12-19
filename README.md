# Do more ads lead to more paid subscriptions?

**Seou Lee · Product analytics · SQLite and Python**

[Read the four-page report](Sparkify_LeeSeou.pdf) · [Funnel SQL](funnel.sql) · [Audit notebook](Sparkify_Audit.ipynb)

I expected frequent ads to encourage listeners to upgrade. Among 195 free users of Sparkify, a simulated music service, the lowest ad-rate group converted at **80.3%** and the highest at **52.3%**. Before recommending a change to ad frequency, I checked how the result depended on the way I measured exposure.

## Where did listeners drop out?

![Of 195 free users, 168 visited the upgrade page and 131 upgraded.](chart1.png)

37 visitors never upgraded during the study. A page view alone cannot tell us whether they tried to pay. All 131 converters visited the page before upgrading.

## The conversion gap depends on the measure

I grouped users into thirds for each measure and subtracted the highest-exposure group's conversion rate from the lowest group's rate. I counted free activity before the first observed upgrade for converters.

![Conversion gaps in percentage points with 95% confidence intervals for five measures of ad exposure.](chart4.png)

Removing one listener at a time left the gap for ads per 100 songs between **27.2 and 29.2 percentage points**. Counting ads in the first 24 hours gave a gap of **3.6 points** with a 95% interval from −13.8 to 20.7. That comparison excludes early converters. Both the observation window and the population changed, so I cannot estimate what would happen if the service changed ad frequency.

## What I would test next

![Of the same 32 non-converters, 7 revisited within 3 days and 14 within 14 days.](chart6.png)

A second visit offers a chance to test clearer information without adding another prompt. In a proposed MiriCanvas experiment, I would randomize eligible free users when they reopen Pro details for the same document within 14 days.

| Design | Proposal |
| --- | --- |
| Control | Existing Pro screen |
| Treatment | Compare individual purchase and Pro terms for the selected design element |
| Primary metric | First Pro payment within 45 days of assignment |
| Guardrails | Download completion within 24 hours and individual purchase within 7 days |

This experiment has not been run. The analysis uses no MiriCanvas user data.

## Check the results

Run this from the repository root with Python 3.10 or later. The summary check requires only the standard library.

```bash
python check_summary.py
```

With a local copy of Udacity's Sparkify Mini JSON Lines file, run the funnel check.

```bash
python check_funnel.py /path/to/mini_sparkify_event_data.json
```

The [aggregate counts](exposure_groups.csv) were reconstructed from reported group sizes and rates. The AI-assisted verification scripts and notebook are separate from the original Colab analysis. Raw logs and the original notebook are excluded.

[Methods and limitations](METHODS.md) · [All eight figures](FIGURES.md)
