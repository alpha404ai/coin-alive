# Is your coin alive?

![5 pages: is your coin alive](cover.png)

A coin can be worth billions while almost nobody uses it. This shows both numbers next to each other, live.

## Run it

You need Python. Nothing else to install, no account, no key.

```
$ python alive.py

coin    paid to use it, 30 days     worth  years of fees  coins already out  end of new coins
TRX                      $19.5M    $27.2B            116               100%          no limit
ETH                      $14.8M   $194.1B          1,090               100%          no limit
SOL                       $9.7M    $36.5B            315                93%          no limit
AVAX                    $397.3K     $2.6B            553                62%               yes
SUI                     $120.6K     $2.4B          1,681                42%               yes
ADA                      $34.5K     $4.9B         11,757                84%               yes
XRP                      $24.3K    $52.0B        178,615                64%               yes
DOGE                     $18.1K     $7.9B         36,251               100%          no limit

years of fees = how many years of today's fees the whole coin costs. Smaller is better.
```

*(25 Dec 2026. Run it and you get today.)*

## How to read it

- **paid to use it**: what people paid the network in 30 days. Nobody pays for a dead place.
- **years of fees**: how many years of these fees the whole coin costs. 116 is a lot. 178,575 is a story.
- **coins already out**: 42% means 58% of all coins are still to come.

Bitcoin is a special case: people hold it, they don't use it as an app.

Then ask Claude: *"Coin: [COIN]. In 4 short lines: what does it sell and who pays, what does a holder get, what must be true for the price to double, what is left if nobody talks about it for a year. If you don't know, say so."*

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
