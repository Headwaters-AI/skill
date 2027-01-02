# Account, keys and cost

```bash
npm install -g @headwaters-ai/cli@latest   # install or update hwai
hwai account:register --email … --username … [--plan connect|pro]   # the user runs it; see references/QUICKSTART.md first
hwai account:login                                 # a sign-in page in the user's browser, served by hwai on this computer (0.3.46+), going on into Headwaters Local (0.3.48+): you may run it
hwai account:login <username or email>             # or the user runs it: it asks for the password, hidden
hwai account:login --device                        # or the user approves a code on the website: allowance only, no billing or keys
hwai account:logout                                # ends the sign-in, on the server too for --device
hwai account:whoami
hwai account:balance                               # credit; account:topup adds more
hwai account:usage                                 # what has been spent, and on what
hwai account:subscription                          # the plan you are on (read only)
hwai account:activate --plan connect               # subscribe from Free (charges the card)
hwai account:plan pro                              # switch a subscription (charges the difference)
hwai key:create --name "my-key"                    # a key for programs and agents, used as HEADWATERS_API_KEY
hwai key:create --name "app" --face home-cook      # limited to one face: it can use, read and delete only that face, and write its owner's states
hwai key:list
hwai key:edit <id> --budget 5                      # a cap on the key's credit spend, in USD
hwai key:revoke <id>
hwai config:set api_key <key>                      # save a key for hwai on this machine
```

Never put a password on a command line, and never ask the user for one: you run `account:login` with no account, which opens a sign-in page in their browser where they log in or create an account (the password never passes through you); or they run `account:login <name>` or `account:register` themselves, approve a code from `account:login --device`, or give you an API key (`hwai config:set api_key <key>`, or `HEADWATERS_API_KEY`).

A `--device` sign-in is a connected app: it spends only the plan's allowance, never credits, and waits for the reset when that runs out (`429`). Billing, API keys and closing the account refuse it; for those the user signs in with the password.

**Ask before you act for good.** `account:topup`, `account:activate` and `account:plan` charge the card, and `key:revoke` breaks anything using the key: ask the user first, every time.

**A key's budget** caps what the key spends from credit. Use covered by a plan's allowance does not count against it, so on Connect or Pro a capped key can make many calls before its spend moves. Past the cap, paid calls return `402`; free state reads and writes still work. The smallest cap is one cent.

`hwai <topic> --help` lists every command. Every command takes `--json` for machine-readable output.

Every account has a face of its own, aliased **`me`**. Compile the user's own writing into it rather than creating another.

**Plans.** Free pays as you go, with no monthly fee. Connect and Pro add monthly allowances for compiling and for Maestro. Eligible chat models run on a linked ChatGPT plan (`hwai account:connect openai`).

**Cost.** Choices, decisions and chat are billed per token the encoder processes, plus the decoder's own price for decisions and chat. Compiling is billed per source token. Building, refining and reading a causal state is free; asking a face (choices, decisions) is billed. For current prices, plans and limits, use `GET /v1/rates` and `GET /v1/models`.
