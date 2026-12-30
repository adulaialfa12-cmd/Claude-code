import json, re
# Note: make_prompts.py regenerates the original prompts; 00-28, 00-53 and 05-05 were reworded afterwards.
STYLE = ("Horizontal 16:9 intentionally bad amateur MS Paint drawing, childish stick figures with round heads and line bodies, dot eyes, "
         "wobbly thick uneven black outlines, flat colors only, pure white background, lots of empty space, centered, nothing cropped, no shading. ")
# K knight, U Usama, J Ibn Jubayr, D local doctor, F Frankish doctor
WHO = {"{K}": "crusader stick knight (gray bucket helmet, white tunic with red cross)",
       "{U}": "Usama, a stick man with a green turban and short black beard",
       "{J}": "Ibn Jubayr, a stick traveler with a blue turban, walking stick and brown bag",
       "{D}": "local doctor stick man with a white cap",
       "{F}": "Frankish doctor stick man with a red apron and gray hair"}
SCENES = """
0:00|{K} wearing a small yellow crown, looking surprised, red question mark
0:08|a big hand-drawn gold coin with simple wavy lines on it, the crowned knight staring at it
0:14|a gold coin next to a calendar sheet showing text "100 YEARS"
0:19|a stick worker hammering coins on an anvil, pile of yellow coins, small house labeled "MINT"
0:23|{K} holding a sword in one hand and copying a coin onto paper with the other, red question mark
0:28|several stick people in turbans laughing, text "HA HA"
0:35|two stick villagers with jaws dropped staring at {K}
0:39|a big eye and an arrow pointing from laughing faces to thinking faces
0:43|four simple icons in a row: hammer, scales, coin bag, handshake
0:48|a modern stick person at an office desk with a computer, red arrow to an old coin
0:53|{U} waving, name sign "USAMA"
1:01|calendar showing "1095", a stick preacher on a box talking to a small crowd with a cross flag
1:05|{U} four times in a row holding a sword, a bow, a letter, and a feather pen
1:11|{U} very old with a long white beard writing in a book, candle, text "90+"
1:16|{U} pointing at a group of three stick knights, label "FRANKS"
1:20|{U} with a frowning face, arms crossed, a knight looking sad
1:27|{K} flexing with a sword next to a cartoon lion, thumbs up only for courage, text "COURAGE"
1:34|a newspaper crossed out with a red X next to a story book
1:39|{U} telling a story to a small group sitting on the floor, one story with sparkles
1:44|{U} and {K} sitting at a simple table eating and shaking hands
1:49|a magnifying glass held over a stick knight
1:54|a simple medicine box with a red plus sign and a big red question mark
1:59|{D} standing next to two sick stick patients lying on beds
2:04|{F} pushing the local doctor aside, arms wide, confident grin
2:10|{F} holding a big axe next to a patient pointing at a bandaged leg, patient scared, no blood
2:14|{D} walking home, head down, speech bubble "I LEARNED A LOT"
2:19|a group of stick people in turbans laughing hard, holding their bellies
2:24|a simple old street with square houses and arches, sign "NABLUS"
2:30|a stick wine seller with a brown barrel and a stick town crier shouting with hand by mouth
2:35|a signpost with an arrow and a barrel, stick people walking toward it
2:40|the town crier happily receiving one bottle from the wine seller, big red arrow to bottle
2:46|four labeled boxes: barrel "PRODUCT", seller "SELLER", shouting man "AD", bottle "PAY"
2:53|{U} shaking his head at the wine seller outside a small house
2:57|the wine seller counting coins next to many empty barrels, smiling
3:02|{U} giving a thumbs up to a different Frankish healer, red exclamation mark
3:08|a craftsman stick man with hammer and a small boy with red bumps on his neck, sad faces
3:14|a Frank stick man pointing at the boy, city gate sign "ANTIOCH"
3:20|a burned green plant, a bottle of oil, a bottle of vinegar, plus signs between them, a bowl
3:26|the Frank raising one finger, the father with hand on heart, a coin with a red X
3:31|the boy jumping happily, no bumps, father cheering
3:36|{U} holding the bowl of remedy, big green check mark
3:40|two hands passing a small jar, a heart between them
3:46|a knight with a question mark, two signs "FOOLS" and "NOT FOOLS"
3:53|a big hourglass and a calendar next to a knight
3:58|a relaxed knight wearing a turban drinking tea with a local, both smiling
4:04|a new knight with chest puffed out and nose up
4:09|the new knight holding a map upside down, confused locals, he ignores them
4:15|a stick priest with a cross, name sign "FULCHER", walking on a road with an arrow pointing east
4:22|the priest writing a letter, arrow from "WEST" to "EAST"
4:28|a man moving from a small French house to a house with a dome and palm tree
4:36|a stick wedding couple, and a man with a small coin then a huge pile of coins
4:43|a job poster on a wall with text "COME EAST", stick people reading it
4:49|a poster with a huge gold pile beside a real tiny coin pile, red arrow to the tiny one
4:54|a stick family walking with bags, thought bubbles showing a cross and a coin
4:59|a knight trying to plant a sword in a field, big red question mark, empty plate
5:05|{J} waving, name sign "IBN JUBAYR", small flag "SPAIN"
5:12|{J} walking from a desert with a simple black cube far behind, sign "1184", map arrow
5:19|{J} frowning with a scribble cloud over his head, angry at a knight on a castle
5:25|{J} looking surprised, big red exclamation mark
5:31|green farm fields with stick farmers, a small village, a knight's castle far away
5:37|a basket of wheat split in two halves, one half moving to a knight with a red arrow
5:44|a farmer handing one gold coin and a few small coins to a clerk
5:50|a simple fruit tree with one small coin, farmer standing happily by his own house
5:55|farmer looking tired holding a half empty sack, text "HALF"
6:01|{J} worried, a farmer comparing two lords: one calm knight, one shouting rich man in turban
6:07|a smiley face sign crossed out with a red X over farm fields
6:12|a small farmer standing below a tall knight with a spear, farmer sad
6:19|a book and two stick historians arguing with question marks
6:26|an empty brown field with weeds, a knight alone with an empty coin bag
6:33|a knight giving a farmer a house key and a handshake
6:39|two stick armies facing each other with flags
6:46|a camel caravan carrying boxes walking past fighting soldiers toward a harbor with a ship
6:52|left side soldiers fighting with swords, right side merchants calmly walking
6:56|a big gold coin with legs and a red arrow, footprints, text "FOLLOW"
7:02|a road toll gate, travelers paying one coin each, sign "TIBNIN"
7:08|a walled port city with a ship and blue water, sign "ACRE", traveler looking nervous
7:14|a simple office room with a desk, papers and a stamp, traveler surprised
7:23|stick clerks with cross necklaces sitting on stone benches with red carpets
7:29|black inkwells with yellow decoration on a table and a paper with wavy writing lines
7:35|a chief clerk paying a king a coin bag, arrow showing coins coming back to him
7:41|merchants writing in a big register book, a clerk checking an open bag
7:48|a traveler smiling calmly while a clerk politely hands back his bag, green check mark
7:55|a gold coin cut into many slices with one slice highlighted, text "ABOUT 4%"
8:01|a customs house with a circular arrow of merchants coming back again and again
8:07|left: a robber grabbing one box once; right: many boxes in a row with smiles
8:14|three small flags and shops labeled "VENICE", "GENOA", "PISA" by the harbor
8:20|a map of a city shaped like a circle with one third colored blue, sign "TYRE"
8:26|a church, a market stall and a pair of scales, all with a small blue flag
8:34|tall green sugar cane, a sack labeled "SUGAR" loaded on a ship sailing left
8:41|a merchant handing a bundle of iron bars to a soldier in a turban
8:49|the pope stick man with a tall white hat holding a red X sign, a ship sails past him anyway
8:55|one stick man praying, another one behind him selling to the enemy, shifty eyes
9:03|a handshake drawing with a big crack through it
9:10|a knight walking off with three fluffy white sheep, {U} shouting
9:18|{U} speaking to a king with a crown on a chair
9:24|a group of knights as judges at a table, gavel, {U} smiling with a coin bag
9:30|a family on a small ship holding a paper labeled "SAFE PASSAGE"
9:38|a broken ship on rocks, men carrying away boxes
9:46|books floating in blue water and {U} very sad, text "4000 BOOKS"
9:52|a promise paper with a green check on the left and torn in half on the right
9:59|a single big shiny gold coin, red question mark, small text "REMEMBER?"
10:05|a merchant happily accepting a familiar coin and refusing a strange one
10:12|a buyer paying a merchant at a stall with a coin, both smiling
10:19|two nearly identical gold coins side by side, one labeled "COPY", smaller gold pile inside it
10:26|a calendar "1250" and a stick papal envoy arriving on a horse
10:33|the envoy with mouth wide open and wide eyes, holding up a coin with wavy lines
10:39|the pope pointing to a church door, a stick man standing outside it, mint workers scared
10:46|a mint worker thinking with a lightbulb, holding a coin
10:52|a new gold coin with a simple cross in the middle and wavy lines around the edge
10:59|a coin with a cross flipping over, arrow, a merchant still smiling
11:04|a knight and laughing locals, big red question mark
11:09|{F} with the axe while the local doctor waves "stop", no patient harmed
11:17|a knight working at a market stall with apron over armor, sweating, learning
11:24|a modern stick person entering an office door for the first day, sign "NEW"
11:30|the new person asking coworkers, speech bubble "WHY?"
11:36|a happy customer returning through a shop door with a circular arrow
11:41|a gold coin with a smiley face labeled "REPUTATION", people looking at it
11:46|a knight with a sword next to the same knight with scales and a book, arrow between
11:52|a stick viewer at a desk with a big question mark, speech bubble
11:58|a comment box drawing and a red button shaped rectangle with text "SUBSCRIBE", sign "WHY WE WORK"
"""
out = []
for line in SCENES.strip().split("\n"):
    t, s = line.split("|", 1)
    for k, v in WHO.items():
        s = s.replace(k, v)
    m, sec = map(int, t.split(":"))
    out.append({"index": len(out), "time": t, "file": f"{m:02d}-{sec:02d}.jpg",
                "prompt": STYLE + "Scene: " + s + ". No other text or letters unless quoted."})
json.dump(out, open("image_prompts.json", "w"), indent=1)
print(len(out))
