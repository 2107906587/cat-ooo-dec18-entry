# Cat's Out-of-Office

A one-line entry for the make.fun bounty **"Cat's Out-of-Office"**:
the out-of-office email auto-reply a cat sets up while its owner is
away on vacation.

## The line

> Out of office until Monday: my bowl was filled at 6:14, not 6:00, so your urgent email will be answered never.

110 characters, including spaces and punctuation.

## Why it works

- **It reads as a real auto-reply first.** "Out of office until
  Monday:" is ordinary office boilerplate, so the message feels
  routine right up until it stops being routine. Only "my bowl"
  gives away that the cat has taken over the owner's inbox, which
  makes the formal opening funnier in hindsight.
- **The grievance is cat-sized and cat-timed.** Fourteen minutes'
  delay on breakfast is nothing to a human and an outrage to a cat.
  Giving the exact times — 6:14, not 6:00 — makes the cat sound
  like it has been keeping a log, which is the most cat thing about
  it. No explanation is offered for why fourteen minutes matters;
  the reader supplies the cat.
- **The punishment lands on the wrong person.** The sender did not
  fill the bowl late, but the sender is who the cat can reach, so
  the sender's urgent email pays for it. That misdirected revenge
  is the engine of the joke.
- **The punch is the last word.** Auto-replies promise mail "will
  be answered" on someone's return. This one keeps that shape and
  swaps in "never" at the final moment, so the twist arrives as
  late as it possibly can.
- **One scene, one gag.** Bowl, clock, inbox — nothing else is
  stacked on. Earlier drafts with the good chair, the warm laptop,
  or messages knocked off a desk were cut because each extra prop
  diluted the timing grievance that carries the line.

## How to run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, creating the
`/output` directory if needed. If `/output` is not writable, it
falls back to `./entry.txt` in the current working directory. The
program also prints the line and its character count so you can
verify the output at a glance.

## License

MIT — see `LICENSE`.
