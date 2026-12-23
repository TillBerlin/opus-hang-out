# Is a Secret Santa hat fair?

Everyone's name goes in a hat. People draw in turn. If you draw yourself, you put it back and draw again. If the last person is left holding their own name, everybody starts over.

Nobody gets themselves, so it feels fair. It isn't quite, and the way it's unfair turned out tidy. `hat.py` computes everything exactly for small groups and `last_person.py` handles bigger ones. Together they run in a few seconds.

## What comes out

**The last person gets stuck a bit less often than 1 time in n.** It's 11% for six people, 7.6% for ten, 2.9% for thirty. The reason it's under 1/n: each time someone isn't allowed to take their own name, the other names, including the last person's, are a little more likely to go.

**The last person leans towards the person who drew just before them.** In a group of eight they get that name 1.56 times as often as is fair (22% instead of 14%). In a big group the factor goes to 2. For the person who drew k places before the last, it goes to (k+1)/k: 2, 3/2, 4/3, 5/4...

The argument: when that person draws, there are k+1 names in the hat, and theirs is one of them with chance about (k+1)/n. They aren't allowed to take it. That leaves k names for k people, so the last person ends up with it 1 time in k. Total (k+1)/(k·n), where fair is 1/n. So what helps your name reach the end is that you were the one person who couldn't remove it.

| places before the last | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 8 people | 1.56 | 1.10 | 0.96 | 0.89 | 0.85 |
| 100 people | 1.92 | 1.43 | 1.27 | 1.19 | 1.14 |
| 1000 people | 1.99 | 1.49 | 1.32 | 1.24 | 1.19 |
| limit | 2 | 1.5 | 1.33 | 1.25 | 1.2 |

**The likeliest complete result is one ring, and the unlikeliest is the same ring backwards.** Likeliest: everyone draws the person who went just before them (and the first draws the last). Unlikeliest: everyone draws the person who goes just after them. The first is exactly n−1 times as likely as the second.

That one has a short proof. With m names in the hat, you choose among m−1 if your own is there and among m if it's already gone. An outcome is likeliest when everybody's name is still in the hat at their turn, which gives 1/(n−1)!. It's unlikeliest when everybody's except the first person's (which can't be) is gone, which gives 1/((n−1)·(n−1)!). Working backwards through who can have taken what, only one ring does each. So the hat has a direction.

## If you wanted it fair

- **Start over the moment anyone draws themselves**, not only when the last person is stuck. Every allowed result is then equally likely. It takes about e ≈ 2.7 tries on average, which people will not enjoy.
- **Let the stuck person swap** with someone random instead of restarting. It's quicker and, for the groups of 3 to 8 I computed, even slightly fairer than restarting, but it keeps the same lean.
- **Shuffle the names and make a ring**, each giving to the next. Every pair is equally likely, but two people can never have each other. (Not my idea; it's a well-known fix.)

Or just use the hat. For eight people, the total distance from fair is 0.12 on a scale from 0 to 1, and nobody at the party will notice. If you draw last and want to guess who has you, that's a different column of the table: the first person is the best bet, but only by a hair (16% instead of 14%).
