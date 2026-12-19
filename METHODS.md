# Methods and limitations

Udacity Sparkify Mini spans October 1 to December 3, 2018. Removing 8,346 rows without user IDs left 278,154 events and 225 users. The 195 free users include 177 initially observed on free and 18 who moved from paid to free. Conversion means the first observed Submit Upgrade. Simulated conversion rates cannot be generalized to a live service.

The [CSV](exposure_groups.csv) reconstructs integer counts from reported rates and sample sizes. Each row compares the outer thirds. Gaps and Newcombe intervals use percentage points. The three-group chi-square test for ads per 100 songs includes a middle group with 44 conversions among 64 users. Leave-one-out checks hold group membership fixed.

The first 20 songs comparison includes 174 listeners who reached that threshold. The first 24 hours comparison excludes early converters and includes 167 people. Neither comparison establishes causality.

Of 37 visitors who never upgraded, 32 had 14 days of follow-up. Separately, 33 of 119 upgrades with sufficient follow-up ended in a downgrade or cancellation within 14 days.

Product context for the proposed test comes from MiriCanvas Help Center articles on [individual purchases](https://help.miricanvas.com/hc/ko/articles/39653020600345) and the [Pro trial](https://help.miricanvas.com/hc/ko/articles/39417091761689).
