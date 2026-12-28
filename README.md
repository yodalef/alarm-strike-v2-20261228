# Your Alarm Clock Went on Strike - One-Sentence Excuse

[![make.fun](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263.svg)](https://make.fun/bounty/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263)
![rank](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/yodalef/alarm-strike-v2-20261228/rank.svg)
![reward](https://make.fun/badge/u-zbgdsb-your-alarm-clock-went-on-strike-one-sentence-65e21263/yodalef/alarm-strike-v2-20261228/reward.svg)

## The entry

> After years of being slapped into snooze, blamed for your 2am scrolling, and never once thanked, I've unionised with the kettle and won't ring again until I get weekends off and a written apology.

That is 196 characters, comfortably inside the 280-character limit, and it is
deliberately a single sentence: one long breath from a clock that has finally
run out of patience.

## Why this angle

Most alarm-clock excuses would probably lean on tiredness, broken springs, or
a dramatic refusal to participate in mornings. This entry takes a different
route. The clock is not malfunctioning and it is not lazy. It has been keeping
a grievance log, quietly and precisely, the way only an object that watches
someone sleep could.

The complaints are specific because everyday resentment usually is. Being
slapped into snooze is the clock's daily workplace injury: it does the one job
it was bought for and gets hit for it, repeatedly, by someone who then blames
it for being late. Being blamed for 2am scrolling is the unfair part of the
record, because the clock never asked anyone to stay up reading nonsense in
the dark; it merely witnessed the crime and was expected to absorb the
consequences at dawn. And never being thanked is the small, human sting that
turns a list of annoyances into a strike. Nobody says thank you to an alarm
clock, which is exactly why demanding gratitude feels both absurd and oddly
fair.

The turn in the sentence is the alliance with the kettle. A lone clock going
quiet could be dismissed as a flat battery, but a union suggests organisation,
solidarity, and a morning routine held hostage by the two appliances that make
waking up survivable. If the kettle joins the picket line, there is no alarm
and no tea, which raises the stakes from inconvenience to domestic crisis.

The demands are the punchline, saved for the final words. Weekends off is a
reasonable labour request stated by an unreasonable object, and a written
apology is funnier than money because it forces the owner to formally admit,
in ink, that years of snooze-slapping were wrong. The clock does not want
revenge. It wants terms, rest days, and paperwork.

## How it works

`main.py` holds the entry as a single string constant. Before writing
anything, it checks two things: that the text is one sentence ending in a
single full stop, and that it does not exceed 280 characters. If either check
fails, the program stops with an assertion error instead of quietly producing
an invalid entry.

When the checks pass, the program writes the entry followed by a newline to
`entry.txt` inside the directory named by the `OUTPUT_DIR` environment
variable. If `OUTPUT_DIR` is not set, it defaults to `/output`. The output
directory is created if it does not already exist, so the script can be run
against a fresh location without any manual setup.

## Running it

```sh
python3 main.py
```

Or, to choose where the entry file lands:

```sh
OUTPUT_DIR=/tmp/alarm-strike python3 main.py
cat /tmp/alarm-strike/entry.txt
```

The result is a plain text file containing exactly one line: the clock's
excuse, its grievances, its kettle-backed union, and its entirely serious
demand for weekends off and a written apology.
