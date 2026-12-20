# Day 2: Fraud types and their clues

## 1. Account takeover
What it is: someone gets into your account, changes the password, and moves money out.
Clue in data: login from a new device or country, password change, then a payout.

## 2. Card fraud
What it is: someone uses your card details, starting with small amounts and then spending up to the limit. It can happen in a shop (card present) or online (card not present).
Clue in data: many tiny test charges followed by a big one; billing and shipping addresses that don't match.

## 3. Fake accounts
What it is: bots create many accounts with made-up or throwaway details to grab bonuses or spam.
Clue in data: many accounts linked to the same device, IP address, or similar email patterns.

## 4. Synthetic identity
What it is: a new person who doesn't exist, built from real pieces (like an ID number) and fake pieces (name, address). It builds good credit, then borrows a lot and disappears.
Clue in data: a new identity with no history that behaves perfectly, then suddenly maxes out all credit.

## 5. Money mules
What it is: money comes into an account and never stays; it is quickly sent out to hide where it came from.
Clue in data: money in and out within hours, often to many other accounts.

## 6. AI-powered fraud
What it is: criminals use AI to create fake documents, fake ID photos, or fake accounts.
Clue in data: ID images that look too perfect, or many profiles with very similar AI-written text.


## Feature ideas for my Day 1 card data
1. Tiny test charge: flag transactions under $2, because fraudsters test stolen cards with small amounts first.
2. Night-time spending: turn Time into hour of day, because fraud often happens while the owner is asleep.
3. Big amount at night (my idea): flag large transactions made late at night, combining amount and time.
4. Big charge right after a tiny one: a test charge followed quickly by a large purchase.
