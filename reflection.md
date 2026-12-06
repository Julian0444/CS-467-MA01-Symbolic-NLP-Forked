# MA01 Reflection

Required for graduate students. Optional for undergraduates, and considered
toward an Exceptional grade.

Roughly 300 words total. Answers that cite your own results are worth more
than general ones.

---

## 1. Describe one case where a small change in input broke a rule you wrote. What would it take to handle it properly?

`resolve_identities` reduces a display name to its sorted parts of two or more letters. In `data/part3/addresses.json`, `mona.petrochko@enron.com` and `l..petrochko@enron.com` both reduce to `mona petrochko` and share a group. A third address, `mona.l.petrochko@enron.com`, has the address itself as its display name. The rule reads `enron` and `com` as name parts, so one person ends up in two groups. Cutting the name at `@` would repair this case, but a spelled-out middle name would split her again. A proper fix needs evidence beyond the name, such as a directory that ties each address to an employee ID.

## 2. Which normalization strategy collapsed the vocabulary most, and did that help or hurt your searches? Cite your numbers.

Porter stemming collapsed it most: 7,162 terms from 10,017 lowercase forms, against 9,113 for noun lemmatization. It both helped and hurt. For `meetings` it found 83 messages where exact matching found 14. One addition, `msg004`, is an invitation to a brainstorming session that only says `meeting`. For `willing` it produced `will` and returned 224 of the 300 messages, among them `msg000`, a weather forecast in which Chicago "will freeze." Lemmatization collapsed less and stayed on topic, with 76 and 8 messages.

Each cell gives the number of messages at maximum edit distances 0, 1 and 2.

| Query | Lowercase | Porter stem | Noun lemma |
|---|---:|---:|---:|
| `willing` | 8 / 17 / 63 | 224 / 236 / 284 | 8 / 17 / 67 |
| `meetings` | 14 / 77 / 80 | 83 / 93 / 281 | 76 / 77 / 120 |
| `markets` | 32 / 85 / 98 | 95 / 98 / 168 | 85 / 89 / 160 |
| `vacattion` | 1 / 7 / 7 | 1 / 7 / 7 | 1 / 7 / 7 |
| `transmission` | 36 / 36 / 36 | 36 / 36 / 36 | 36 / 36 / 36 |

`msg002` contains the typo `vacattion` itself, so distance 0 already finds it, and one edit adds six messages through `vacation`. For `markets`, one edit reaches `market` and returns the same 85 messages as the lemma index. For `meetings` it returns 77, one more than the lemma: `msg079` says `meetimgs`, which no dictionary can fix. Edit distance cannot link `go` and `went`, though, and at distance two the stem `meet` matches `get` and `feet`, flooding the search to 281 messages. The control, `transmission`, always returned the same 36 messages, because no other index term lies within two edits of it.

## 3. Pick any one part of this assignment. In two or three sentences, describe what learning it from data instead would look like.

A model could learn the preterite from the 834 training triples by predicting the spelling change (add `d`, add `ed`, change `y` to `ied`, or double the last letter) from a verb's final letters and its stress. Testing on verbs held out by infinitive would show whether it had learned when to double a consonant or had only memorized the list.
