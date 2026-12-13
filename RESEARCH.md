# 1 Requirements

Research only; source: supplied coordinator-verified make.fun API facts, 2026-12-13 ~00:0xZ. No external fetch or other files read.

Bounty: "Your Game Character's One-Line Yelp Review of How You Play"; slug `u-azazex-your-game-character-s-one-line-yelp-review-d1c01153`. Open; published 2026-12-13 00:10:00Z; closes 2026-12-13 23:50:00Z.

Deliver an English Yelp-style review by a video game character rating their player: star-rating energy, one concrete habit, and a joke. Brief and gate agree: <=199 characters. Require one physical line, 1-199 characters, nonblank UTF-8. No word cap. Harness: program/v1, root main.py or main.ts, deterministic /output/entry.txt, no network. Research turn produces no program/entry file.

# 2 RANK

536 submissions; blind rounds. Supplied rank/score fields are None: no live scores, ranks, or identified winners. Rival texts are withheld. Titles suggest angles only; none is verified as the submitted review.

Visible titles (all passed unless marked pending; repeated generic title grouped):

- Loudest Boots Stealth
- Your Game Character's One-Line Yelp Review of How You Play (3 passed, 1 pending)
- Named Me Dave
- Looted for a Rusty Spoon
- Wren Game Character Yelp — Whiterun Guard
- Would Not Be Controlled Again
- Knight reviews his player ★☆☆☆☆
- Neat Quadrant 5BRB9
- Frank Zenith GHXRF
- Your Game Character Yelp Review v1
- Frank Lens DPCXR
- Two Stars, Forty-Seven Lava Baths
- Three Gold and Nearly Drowned
- Game Character Yelp
- One star: a knight, not a pantry
- I Only Respawn Out of Spite
- Luminous Mirror SZPNN
- Two Stars: The Sword Stays for Later
- Later Was My Funeral
- Game character yelp
- Great landlord, terrible god
- Zero stars for the driver

Likely crowded from titles: junk hoarding/pantry, saving resources until death, repeated deaths/lava, noisy stealth, generic one-star complaints. Hidden prose is unknown. Favor a distinct premise and fast payoff.

Inferred winner pattern: explicit rating, clear playable speaker, recognizable habit, economical turn, rating language doing comic work. A rogue praising reloads after theft failures makes five stars morally revealing. No observed winner; novelty among hidden texts is unknown.

# 3 RULES

- Gate: /output/entry.txt must be UTF-8, 1-199 characters, not whitespace only. Brief additionally requires English and a single line. Apply both; no conflict to resolve. Invalid entries are never judged, rank below every judged entry, and receive no prize. Unfilled valid prize places refund the sponsor.
- Blind rounds: no live rank/score. Force_Last means latest entry counts. Quota max_per_day=5; blind guarantee 1/round. Do not assume extra attempts create extra ranked entries.
- Exact ties: playoff head-to-head, then smaller text, then earlier receipt.
- FREE: entryFeeUsd=null. Pool $2. Paid places 1-10: $0.62, $0.43, $0.30, $0.21, $0.15, $0.10, $0.07, $0.05, $0.04, $0.03.

# 4 Make Fun judging

Persona: a comedy critic who has read a million game reviews and hears character voice in one line. The intended winner makes players laugh and check their own save file; the house favourite is pinned on make.fun's social feed.

Criteria in published priority order:

1. English Yelp-style review, <=199 characters, from a video game character rating their controller; loses to any review meeting this if it does not.
2. Joke lands on one concrete, recognizable player habit.
3. Character-specific vocabulary, complaints, and pettiness sustain the voice.
4. Star rating and review conventions contribute to the joke.
5. Every word earns its place; clean first read. Length alone has no value.

Compare in order: first meaningful difference decides unless a later difference is much larger; ties should be rare.

Mechanics: z-ai/glm-5.3-flash on OpenRouter; judge block records superbot, reasoning high. Three Swiss rounds against other entries and three fixed house texts; each pair in both orders. Each call picks A/B with margin 1-5 (picked side: 0.5+margin/10); games average both orders. Bradley-Terry win rate; top-12 playoff, each pairing judged once.

# 5 Candidates

Editorial estimates, not API scores: C1/C2/C3/C4/C5 on 1-5 (5 best), in the priority order above; no additive total. Counts are Unicode characters. All ten pass the explicit form constraints.

1. ★★★★★ Reloads every failed pickpocket. Ten fingers, zero convictions. Would steal again. —Your rogue
   Scores 5/5/4/5/5; 100 chars. Greedy approval; review idiom pays off.

2. ★☆☆☆☆ Necromancer here. You keep charging the same ogre. My entire supply chain is now me.
   Scores 5/4/5/3/5; 90 chars. Strong vocation; repeated-death premise is crowded.

3. ★☆☆☆☆ Left me AFK until sunrise. Five centuries of undeath, ended by your bathroom break. —Your vampire
   Scores 5/5/4/3/5; 103 chars. Precise fatal interruption; familiar immortal indignity.

4. ★☆☆☆☆ Grog fail persuasion 18 times. Player reload 18 times. Grog think player has lower Intelligence.
   Scores 5/4/5/3/4; 102 chars. Clear barbarian voice; low-Intelligence insult is stock.

5. ★☆☆☆☆ Skips every cutscene, then asks who I am. Get in line. —Cloud
   Scores 5/4/5/3/5; 67 chars. Compact amnesia turn; depends on Cloud knowledge.

6. ★★☆☆☆ You keep saving my elixirs for a harder boss. Met God. Apparently He wasn't the occasion either. —Your paladin
   Scores 5/4/4/3/4; 116 chars. Recognizable hoarding; close to visible "Later" titles.

7. ★☆☆☆☆ Swore to carry the fate of the realm. You added 86 cheese wheels. Apparently destiny is sold by weight. —Your knight
   Scores 5/4/4/3/4; 122 chars. Concrete burden; close to pantry/loot titles.

8. ★☆☆☆☆ Assassin here. You sneak in full plate. The guards have started saying 'come in' before we reach the door.
   Scores 5/5/4/3/4; 112 chars. Strong audible image; overlaps Loudest Boots Stealth.

9. ★☆☆☆☆ Left me AFK in a swamp. As your cleric, I can confirm the leeches have all taken communion.
   Scores 5/4/5/3/4; 97 chars. Blood/communion turn; explains the vocation a little heavily.

10. ★☆☆☆☆ You rage-quit at the first hit. I'm the berserker. Why do you get the rage and I get the quit?
    Scores 5/4/5/3/4; 100 chars. Role reversal; final wordplay is less immediate.

Selected winner (exact line):

★★★★★ Reloads every failed pickpocket. Ten fingers, zero convictions. Would steal again. —Your rogue

100 characters; 112 UTF-8 bytes. No word cap. One physical English line; explicit rating, playable rogue, concrete reload habit, theft joke. Five-star praise fits erased failures. "Would steal again" gives Yelp cadence; intact fingers and no convictions give criminal pride. Selection is an editorial forecast; no live standing is known.
