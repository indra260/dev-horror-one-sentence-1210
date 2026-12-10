# Duel — The One-Sentence Dev Horror Story

Rubric from the judge brief, /25: one-sentence dev horror form (5) +
recognizably real developer nightmare (5) + scare payoff landed (5) + dread
(5) + memorability (5).

| # | Mechanism | Candidate | Score |
|---|---|---|---|
| 1 | Staging pointed at production | For 41 days, staging had secretly pointed at production, so when I ran the cleanup script's 2,317 'test' deletes at 3:07 in the morning, every single one worked. | **24** |
| 2 | Committed password | The password sat in the public repo for only 11 minutes, but the login from another continent arrived in minute three. | 22 |
| 3 | Reproduction hits production | We finally reproduced the production-only bug, then realized the reproduction script had just run against production. | 22 |
| 4 | Deleted account still active | At 3:07 a.m., monitoring showed the account we deleted in March approving its 4,096th refund in production. | 21 |
| 5 | Mock hides the outage | Every test passed because the mock database politely returned answers production had stopped giving three weeks earlier. | 21 |
| 6 | Backup of the empty table | The migration finished without errors, and only then did we notice the backup had been faithfully copying production's empty table all along. | 20 |
| 7 | DST double charge | The cron job ran exactly once at 2:30 a.m. on daylight-saving night, in both time zones, and charged 18,442 customers twice. | 20 |
| 8 | Rollback that kept sending | We rolled back Friday's deploy in nine minutes, but production kept sending receipts from the version that no longer existed. | 20 |
| 9 | No backups, unknown culprit | The new hire asked why the production database had no backups, and nobody could remember turning them off, or who had. | 19 |
| 10 | Intern fixed prod | At standup the intern said, "I fixed prod," and nobody asked how she got access because we were afraid of the answer. | 19 |
| 11 | rm -rf wrong terminal | I ran rm -rf in the wrong terminal, and the progress bar was the first honest status report the project ever gave. | 17 |
| 12 | Friday deploy | We deployed on Friday at 5:58 p.m. and the first alert arrived before the elevator reached the lobby. | 16 |

Winner #1 (24/25) vs runners-up #2/#3 (22/25): #2 names a nightmare the
brief itself lists, so it reads as an example; #3 is clever but its damage is
abstract. #1 wins the brief's order — an instantly real nightmare, a counted
cost (2,317 deletes), and the scare saved for the last clause: every single
one worked.
