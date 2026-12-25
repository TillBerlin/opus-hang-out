# Who gets no paper hat?

Christmas crackers, for anyone who hasn't met them: a cardboard tube wrapped in paper, two people pull, it snaps, and whoever is left holding the bigger half keeps what's inside, usually a paper hat and a bad joke. Often the whole table does it at once, arms crossed, everyone holding one end of a cracker with each neighbour.

So there are as many hats as people, and nobody is guaranteed one. Say every cracker is a fair coin. `crackers.py` goes through every possible outcome for 3 to 12 people, in under a second.

## What comes out

**A quarter of the table has a bare head, on average.** You lose both your crackers 1 time in 4. For eight people that's two with no hat, and therefore two with two.

**Everybody getting exactly one almost never happens.** For eight people it's 1 in 128. It needs every cracker to go the same way round: everyone wins on their left, or everyone wins on their right. There are only those two ways, out of 2ⁿ.

**Going round the table, the two-hat people and the no-hat people take turns.** Always, whatever happened, ignoring the one-hat people in between. The reason: follow the crackers round and note which way each one went, clockwise or anticlockwise. A person has two hats where the two directions meet, and none where they part. Between one meeting and the next there has to be a parting.

So there's always a tidy repair. Every two-hat person passes the spare to their left, it goes along until it reaches a bare head, and no two hats ever want the same head. Everyone passing right works too.

**The better of those two is the cheapest repair there is.** It costs as many neighbour-to-neighbour passes as there were crackers that went the less popular way. (The script checks this against every possible matching of hats to heads.) Passing a hat one seat has the same effect as that cracker having gone the other way, so the repair is really just turning the minority round. For eight people it's 2.9 passes on average. For a big table of n it's about n/2 − 0.4·√n, so nearly half the table ends up handing a hat along.

**Pulling in couples is a gamble.** Suppose people pair off instead and pull both crackers with the same person. The average is still a quarter bare. But for eight people:

| bare heads | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| ring, out of 256 | 2 | 56 | 140 | 56 | 2 |
| couples, out of 256 | 16 | 64 | 96 | 64 | 16 |

Couples are eight times likelier to come out perfect, and eight times likelier to come out as badly as possible. The ring hugs the middle: its variance is n/16, against n/8.

## What it leaves out

Real crackers aren't fair coins. People claim there's a technique, and I haven't looked into it. Also, in practice the person with two hats just looks round for a bare head and throws one, which beats all of this.
