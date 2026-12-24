# Animated pages for the owner: the pattern

**When:** the owner asks to be shown, says they don't understand, or has to choose between two behaviors.

**How:** the chat writes a storyboard of a few lines (the cases, the steps, what each ends in), checked against the source; a subagent builds one page from it in `topics/visuals/<short name>/index.html`, no outside files, and looks at it once at the size of the owner's screen. The chat looks at it, then gives the owner the link to a private page. Made before? Copy that one and change the scenes.

**What makes it work:**
- **Side by side:** two small panels, "Without the change" and "With the change" (or the two choices by name), playing the same steps at the same time.
- **One scene a case,** about 10 seconds. What a person does is shown (a click, a key, a message arriving), with one short caption a step.
- **Real-looking content** with everyday names, never A, B, C.
- **Each scene ends on one word and a mark:** ✓ Kept, ✗ Lost.
- **It stops on a still card** with every result at a glance.
- **It starts by itself;** play, replay, and a button per scene. It fits one screen of the device the owner reads on, light and dark. With reduced motion set, it shows the card.
- **Almost no words:** no ids, no advice, no question on the page. The advice and the question go in the chat.
- **What it shows is true:** measured or read from the product, not imagined.
