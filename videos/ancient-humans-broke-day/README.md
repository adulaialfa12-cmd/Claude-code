# What Did Ancient Humans Eat on a Broke Day?

Channel: Why We Work

## Title ideas
1. What Did Ancient Humans Eat on a Broke Day?
2. What Poor People Really Ate in the Ancient World
3. The First Strike in History Was About Food

Angle: For most ancient people, a "broke day" meant falling back on cheap staples like barley, lentils, porridge and small fish. Wages were often paid in food, so a late ration meant hunger, and in one case it led to the first recorded strike.

## Files
- `script.txt`: the full narration script (clean text, ready for voiceover)
- `voiceover_part1.txt`, `voiceover_part2.txt`, `voiceover_part3.txt`: the text sent to ElevenLabs. It is the same as the script, except "Deir el-Medina" is spelled "Dare el-Meh-DEE-nah" so the voice says it correctly.

## Stats
- Word count: 2,158
- Estimated runtime: about 14.4 minutes at 150 words per minute
- Actual voiceover length: 14:21 (Part 1 5:00 + Part 2 4:45 + Part 3 4:35)

## Voiceover (ElevenLabs)
- Voice: BALDE 1 (voice_id `sp0M69jsB2DII2YW0cWt`)
- Model: eleven_v4, 1 take per part
- Flow: https://elevenlabs.io/app/flows/T2k8cmdthL4ILH7nCV5M
- File order: Part 1 → Part 2 → Part 3 (joined in `voiceover_full.mp3`)

## Sources
- Marlowe & Berbesque (2009), "Tubers as fallback foods and their impact on Hadza hunter-gatherers", *American Journal of Physical Anthropology*. https://carta.anthropogeny.org/node/308277
- Barley ration standards in Mesopotamia (60 litres a man, about 30 a woman, varying by period). https://encyclopedia.com/history/news-wires-white-papers-and-books/workforce
- Feeding the pyramid builders at Giza (AERA). https://artsandculture.google.com/story/wQWBeprJ5KFAhA
- Harvard Magazine, "Who Built the Pyramids?". https://www.harvardmagazine.com/2003/07/who-built-the-pyramids.html
- Museo Egizio, Turin Strike Papyrus. https://collezionepapiri.museoegizio.it/en-GB/section/Papyrus-Collection/History-and-content/Highlights-Turin-Strike-Papyrus/
- Deir el-Medina strikes. https://en.wikipedia.org/wiki/Deir_el-Medina_strikes
- Houses and Households in Ancient Greece, "Diet and Food Production". https://ecampusontario.pressbooks.pub/housesandhouseholdsancientgreece/chapter/diet-and-food-production/
- JSTOR Daily, "Everyone in Pompeii Got Takeout Too". https://daily.jstor.org/everyone-in-pompeii-got-takeout-too
- NPR (2020), Pompeii thermopolium finds. https://www.npr.org/2020/12/27/950645473/whats-on-the-menu-in-ancient-pompeii-duck-goat-snail-researchers-say
- Rowan (2017), Herculaneum Cardo V sewer, *Environmental Archaeology*. https://pure.royalholloway.ac.uk/en/publications/bioarchaeological-preservation-and-non-elite-diet-in-the-bay-of-n/
- National Geographic, Herculaneum sewer diet. https://www.nationalgeographic.com/history/article/110623-ancient-rome-human-waste-herculaneum-science-diet-excrement-italy
- Cura annonae (Roman grain dole). https://en.wikipedia.org/wiki/Cura_annonae
- Cato, *De Agri Cultura* (Loeb translation, LacusCurtius). https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cato/De_Agricultura/home.html
- Galen on famine foods (overview). https://exploregalen.com/project/diet
- Strabo, *Geography* 3.3.7 (LacusCurtius). https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Strabo/3C*.html
- EXARC Journal (2013), "Acorn Bread in Iron Age of North-western Iberia". https://exarc.net/ark:/88735/10133

## Images (Higgsfield)
- 140 MS Paint-style frames, one per timestamp, in `frames/img/` (named `NNN_M-SS.png`, e.g. `005_0-31.png`)
- Model: gpt_image_2_6, 16:9, 1344x752, 1 generation per frame (0.75 credits each, 105 total)
- Prompts: `frames/scenes.py` (style + one scene per timestamp); download log in `frames/jobs.log`
