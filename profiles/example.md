# Profile: example (made up)

An invented project, to show what a set of setup answers looks like: "Recipe Box", an ordinary web app with a server, a database and a browser front end. No real project's answers belong in this folder or anywhere else in the kit: setup writes them only to `fleet.md` on that project's own state branch.

| Question | Answer |
|---|---|
| What comes first | Quality, then speed, then usage |
| Usage | All of the week, spread to the reset, 10% kept spare |
| Topics | Recipes and search · Accounts and sharing · Tests |
| Must never break | Saving and importing recipes, sign-in → two reviewers apart |
| Risky too | Database migrations |
| Checks | Fast: `npm test` (20 s). Full: types, unit and API tests, build (4 min). Smoke: sign in, save a recipe (1 min). Slow: browser tests, 50 min, in 3 shares |
| Landing | Check first |
| Whole-product check | Yes: find a recipe, add one, edit one, share one, sign in on a second device, … |
| Workers at once | 4–6 in Normal |
| Only the owner releases | `main`, deploys, the public site |

Modules that follow from it: `topics health usage holder starter slow-checks product-check breaking-cases phone visuals`.
