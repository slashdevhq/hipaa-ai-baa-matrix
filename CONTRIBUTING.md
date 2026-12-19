# Suggest a change

Corrections and new vendors are welcome, including from the vendors themselves.

## What we need

Open an issue with:

1. The product and the exact plan
2. What should change
3. A link to an **official** page that says so: the vendor's help center, legal terms, pricing page or trust center

We don't use blog roundups, sales emails or screenshots as proof. If the only source is private, we'll mark the row "unclear" until something is public.

**Never post patient data, signed contracts or account details in an issue.**

## Editing the list yourself

1. Edit `data/vendors.json`. Copy an existing entry to get the fields right, and set `last_checked` to today. Put the wording for anything the BAA leaves out in `exclusions`, with its page in `sources` too.
2. Run `python3 scripts/build_readme.py` to rebuild the tables in the README. Don't edit the tables by hand.
3. Run `python3 scripts/check_sources.py` to confirm the quotes are still on the vendors' pages. It can't spot a new exclusion, so reread the page yourself.
4. Open a pull request.

`baa` is one of:

| Value | Meaning |
|---|---|
| `yes` | Offers a BAA, with no higher plan stated as a requirement |
| `some-plans` | Needs a certain plan, a paid add-on or specific settings |
| `no` | No BAA for this plan or product, or the vendor's terms ban patient data |
| `unclear` | No clear official answer. Never read silence as a "no" |

Both scripts use only Python's standard library, so there's nothing to install.
