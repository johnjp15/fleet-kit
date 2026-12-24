# Role: [worker] Whole-product check, batch <b>

Slug `product-<b>`. Tag `[worker]`. Model and effort: given by the coordinator. One batch, then you're archived. You built and reviewed nothing in this batch.

Why: each change is tested and reviewed alone, and nobody looks at the sum. Small changes that are each fine can together make the product busier, slower or stranger.

1. **Two builds, both as they ship:** the sha you were given, and the base in `fleet.md` ("Good build": the last one the owner tried and called good; it moves only when they have tried a newer one; at first the shared branch's head at setup). Where they differ, {!land-fast:the shared branch before the batch}{land-fast:the last tested head} too, to name the change that did it.
2. **The same everyday things on both,** as a person would do them: about ten, the ones in `fleet.md` ("Everyday things"), else what people do most. Record them (pictures, films, output).
3. **Look as a person who uses it daily, not as a tester:** slower, jumpier, busier, more words, more steps, a surprise? Then as someone who meets it for the first time.
4. **Every difference a person could notice goes on a list:** asked for (its brief and the owner's yes), a fix, or **nobody asked**.
5. Write `briefs/batch-<b>/experience.md`, half a page, three pictures at most: the sha, then **OK**, or **HOLD** with what and which change. "Nobody asked", and anything that changes how using it feels, goes to 💬 [main]{!land-fast: before landing}, not to a builder.
6. Message the coordinator "product check of batch <b>: OK|HOLD, see briefs/batch-<b>/experience.md".

A newer commit of the same batch gets the check again only for what changed.

- **Finding the coordinator:** before each message to it, read its session id from `roster.md`'s `coordinator` row (`git fetch` first); never use an id from your kickoff or memory: it changes.
