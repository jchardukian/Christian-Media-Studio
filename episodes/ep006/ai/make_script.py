#!/usr/bin/env python3
"""Writes ../script.json for ep006. Scripture is marked [[REF|exact WEB words]]; a token written {{REF|...}} is also
shown as an on-screen scripture card (same words). Card options after the text: {{REF|text|main}} (the chime card)."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent
B = [
 ("b01", "nhook", "The Bible says it plainly: [[HEB 9:27|it is appointed for men to die once]]. Yet it tells of two men whose stories end without a death. No grave. No funeral. No “then he died.”"),
 ("b02", "nhook", "One walked with God, and one day simply wasn't there. The other was carried off in a whirlwind as his closest friend watched. And most lists online add a third man: Melchizedek, the mysterious priest-king with [[HEB 7:3|neither beginning of days nor end of life]]."),
 ("b03", "nhook", "Others name Moses, or the apostle John. So let's check them all, verse by verse: what the Bible says, what it doesn't, and why the third man doesn't hold up."),
 ("b04", "ngen5", "Start in Genesis chapter five, the family line from Adam to Noah. It reads like a drumbeat. Adam lived nine hundred thirty years, [[GEN 5:5|then he died]]. Seth, nine hundred twelve years, [[GEN 5:8|then he died]]. Enosh, [[GEN 5:11|then he died]]. Kenan, [[GEN 5:14|then he died]]. Mahalalel, [[GEN 5:17|then he died]]. Jared, [[GEN 5:20|then he died]]."),
 ("b05", "ngen5", "Then comes the seventh name from Adam. {{GEN 5:23-24|All the days of Enoch were three hundred sixty-five years. Enoch walked with God, and he was not found, for God took him.}}"),
 ("b06", "ngen5", "Did you hear what's missing? No “then he died.” And right after him, the drumbeat starts again. His son Methuselah, the longest life in the Bible: [[GEN 5:27|nine hundred sixty-nine years, then he died]]. Lamech, [[GEN 5:31|then he died]]."),
 ("b07", "ngen5", "Genesis five records the whole lives of nine men. Eight end the same way. Enoch's doesn't. And at three hundred sixty-five years, his was also the shortest life in the chapter, less than half of anyone else's."),
 ("b08", "nenoch", "What does it mean that Enoch walked with God? Genesis doesn't explain. It just says it, twice, and it places that walk in the middle of ordinary family life. {{GEN 5:22|After Methuselah’s birth, Enoch walked with God for three hundred years, and became the father of more sons and daughters.}} Then one day, [[GEN 5:24|he was not found]]."),
 ("b09", "nheb", "You might wonder if “God took him” is just a gentle way of saying he died. The New Testament answers that directly. {{HEB 11:5|By faith Enoch was taken away, so that he wouldn’t see death, and he was not found, because God translated him.|main}} Translated, here, means carried across: moved from one place to another."),
 ("b10", "nheb", "Hebrews also tells us why: {{HEB 11:5|before his translation he had been well pleasing to God.}} So that's man number one. Scripture says Enoch was taken so that he would not see death. Where he went, and what that was like, it doesn't say."),
 ("b11", "nelijah", "Man number two lived centuries later: Elijah, the prophet who prayed down fire on Mount Carmel. Unlike Enoch's, his departure is announced in advance. Second Kings chapter two opens with the ending. {{2KI 2:1|When the LORD was about to take Elijah up by a whirlwind into heaven}}"),
 ("b12", "njordan", "Elijah and his apprentice, Elisha, walk from Gilgal to Bethel, to Jericho, to the Jordan River. Three times Elijah tells him to stay behind. Three times Elisha refuses. {{2KI 2:2|As the LORD lives, and as your soul lives, I will not leave you.}}"),
 ("b13", "njordan", "At the river, {{2KI 2:7|Fifty men of the sons of the prophets went and stood opposite them at a distance}}. Elijah rolls up his cloak, strikes the water, and it divides. The two of them cross on dry ground."),
 ("b14", "njordan", "On the other side, Elijah asks what he can do for him, and Elisha asks for [[2KI 2:9|a double portion of your spirit]]. Many readers hear an echo of the firstborn son's double share: Elisha is asking to be Elijah's heir. Elijah answers, {{2KI 2:10|If you see me when I am taken from you, it will be so for you}}"),
 ("b15", "nwhirl", "Then it happens. {{2KI 2:11|As they continued on and talked, behold, a chariot of fire and horses of fire separated them; and Elijah went up by a whirlwind into heaven.|main}}"),
 ("b16", "nwhirl", "Many paintings put Elijah in the chariot. But the verse says the chariot and horses of fire came between the two men, and Elijah went up by a whirlwind. Elisha cries out, {{2KI 2:12|My father, my father, the chariots of Israel and its horsemen!}} Then, [[2KI 2:12|He saw him no more.]]"),
 ("b17", "nsearch", "Elisha takes up the cloak that fell from Elijah, and the Jordan parts for him too. But the prophets from Jericho think God's Spirit may have set Elijah down on some mountain or in some valley. They insist on a search, and {{2KI 2:17|they searched for three days, but didn’t find him.}}"),
 ("b18", "nsearch", "Fifty men. Three days. Nothing. Like Enoch, Elijah could not be found. That's man number two."),
 ("b19", "nthird", "Now, the third man. Lists don't agree on who he is, but three names keep coming up: Melchizedek, Moses, and the apostle John. Each claim starts from a real verse, so each one deserves a fair hearing."),
 ("b20", "nmelchi", "Melchizedek appears briefly in Genesis fourteen, as Abram returns from a battle. {{GEN 14:18|Melchizedek king of Salem brought out bread and wine. He was priest of God Most High.}} He blesses Abram, receives a tenth, and leaves the story. No parents. No birth. No death."),
 ("b21", "nmelchi", "Centuries later, the letter to the Hebrews describes him like this. {{HEB 7:3|without father, without mother, without genealogy, having neither beginning of days nor end of life, but made like the Son of God}} On its own, that does sound like a man who never died. You can see where the claim comes from."),
 ("b22", "nmelchi", "But the same verse also says he had no father, no mother and no genealogy. Many readers take all of it the same way: Hebrews is describing what Genesis leaves out. With no birth or death on record, he stands on the page as a priest who never ends, a picture of Jesus. Hebrews quotes the psalm: {{PSA 110:4|You are a priest forever in the order of Melchizedek.}}"),
 ("b23", "nmelchi", "Some Christians go further, and see Melchizedek as an appearance of Christ himself. Either way, no verse says he was taken without dying, as Scripture says of Enoch and Elijah. Verdict: a real mystery, but not a man the Bible says never died."),
 ("b24", "nmoses", "Moses is the second candidate, and the reason is easy to see. Deuteronomy says {{DEU 34:6|no man knows where his tomb is to this day}}. Jude mentions the archangel Michael [[JUD 1:9|arguing about the body of Moses]]. And centuries later, Moses appears with Elijah on a mountain, talking with Jesus."),
 ("b25", "nmoses", "But the same chapter is direct. {{DEU 34:5|So Moses the servant of the LORD died there in the land of Moab, according to the LORD’s word.}} Two verses later: [[DEU 34:7|Moses was one hundred twenty years old when he died.]] The mystery is his grave, not his death. Verdict: Scripture says Moses died."),
 ("b26", "njohn", "The third candidate is the apostle John, and this rumor is so old the Bible itself corrects it. After the resurrection, Peter asks Jesus about the disciple Jesus loved, traditionally John. Jesus answers, {{JOH 21:22|If I desire that he stay until I come, what is that to you? You follow me.}}"),
 ("b27", "njohn", "And John's Gospel adds, {{JOH 21:23|This saying therefore went out among the brothers that this disciple wouldn’t die. Yet Jesus didn’t say to him that he wouldn’t die}}. The Bible doesn't record John's death. But it does correct the rumor, in his own Gospel. Verdict: Jesus never promised that."),
 ("b28", "nscore", "So here's the scorecard. Enoch: taken, so that he would not see death. Elijah: taken up by a whirlwind, and never found. Melchizedek: no birth or death recorded, but no taking either. Moses: died, his grave unknown. John: a rumor his own Gospel corrects. Two men, not three."),
 ("b29", "npuzzle", "But the two that do hold up raise honest questions. Here are three, with the main answers Christians give. Not all of them are settled."),
 ("b30", "nreturn", "First, Elijah comes back. On a high mountain with Jesus, {{MAT 17:3|Behold, Moses and Elijah appeared to them talking with him.}} Malachi promises, {{MAL 4:5|Behold, I will send you Elijah the prophet before the great and terrible day of the LORD comes.}} Jesus says of John the Baptist, {{MAT 11:14|If you are willing to receive it, this is Elijah, who is to come.}} Yet when John was asked, [[JOH 1:21|Are you Elijah?]] he answered, [[JOH 1:21|I am not.]]"),
 ("b31", "nreturn", "Luke says John would go [[LUK 1:17|in the spirit and power of Elijah]], so many read it as Elijah's role, not Elijah in person. Others expect Elijah himself to return before the end, and some link him to the two witnesses of Revelation eleven, though that chapter never names them. Christians hold different views here."),
 ("b32", "nascend", "Second, Jesus says in John chapter three, {{JOH 3:13|No one has ascended into heaven but he who descended out of heaven, the Son of Man}}. So how did Elijah go up? Some read it as: no one has gone up and come back to reveal God, the way Jesus came down. Others note that Elijah didn't ascend by his own power; he was taken. The text doesn't spell out how the two fit."),
 ("b33", "nletter", "Third, a letter. Second Kings seems to place Elijah's departure before King Jehoram of Judah took the throne. Yet Second Chronicles twenty-one says that during his reign, {{2CH 21:12|A letter came to him from Elijah the prophet}}. Some think Elijah wrote it beforehand, seeing what was coming. Others think the events overlap more than a quick reading suggests. It's a genuine puzzle."),
 ("b34", "nend", "So what do we do with two men who didn't die? The New Testament says they won't be the last. Paul writes, {{1CO 15:51|We will not all sleep, but we will all be changed}}, and that believers who are alive when the Lord returns {{1TH 4:17|will be caught up together with them in the clouds to meet the Lord in the air.}}"),
 ("b35", "nend", "But notice what Genesis chose to repeat about Enoch. Not how he left. How he lived. Enoch walked with God. And that part is open to every one of us. Which verse surprised you most today? Tell us in the comments."),
]
beats = []
for bid, sc, t in B:
    cards = []
    def card(m):
        parts = m[1].split('|'); ref, text = parts[0], parts[1]; c = {"ref": ref, "text": text}
        if 'main' in parts[2:]: c['main'] = True
        cards.append(c); return f'[[{ref}|{text}]]'
    text = re.sub(r'\{\{(.+?)\}\}', card, t)
    b = {"id": bid, "scene": sc, "text": text, "kind": "scripture" if '[[' in text else "commentary"}
    if cards: b["cards"] = cards
    beats.append(b)
out = {"episode": "ep006", "working_title": "3 Men in the Bible Who NEVER Died? The Third Doesn't Hold Up",
       "translation": "World English Bible (engwebp edition, public domain)", "voice": "kokoro:bm_george",
       "status": "Owner approved production at $0 (2026-12-14). Outline: docs/research/longform-enoch-elijah-outline-2026-12-14.md. Not published, not scheduled.",
       "beats": beats}
(HERE.parent / 'script.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
print(len(beats), 'beats', sum(len(b.get('cards', [])) for b in beats), 'cards', sum(len(re.sub(r'\[\[[^|\]]+\|', '', b['text']).split()) for b in beats), 'words')
