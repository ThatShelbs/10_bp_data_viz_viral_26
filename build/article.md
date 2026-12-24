# The 10 Best Data Visualizations of 2026 Barely Used a Chart

::dek A match became a mountain range, a subway became a jazz band, and a revenue forecast very nearly became a trombone solo. Then I asked Claude to recreate all ten in Python.

::figure 00_hero.jpg | Author: Shelby Temple; made with GPT-6.2 Sol | A neon skyline made of glowing bar-chart columns, reflected in dark water

Can a World Cup match be a mountain range? Can the New York subway play jazz? Can your coding agents clock in at a tiny pixel office and look busy?

In 2026 the answer to all three was yes, and millions of people hit share.

My verdict up front: the best data visualization of the year barely used a chart. No tidy legend in the top-right corner, no axis title in 9-point gray. One of them doesn't even have pixels. It has a trombone.

For each project I also had Claude recreate the idea in Python: one prompt to start, then a few rounds of polish. Did that beat something a person obsessed over for months? It did not. Our versions are the store-brand cereal next to the real box: same shape, noticeably different crunch. So the real link always comes first.

## How I Picked These

I scored every candidate on originality, visual execution, technical innovation and demonstrated popularity, then nudged the order so the list didn't turn into ten maps. The scores are my editorial call, not science. If you'd rank them differently, the comments are open and I fully expect a recount.

::figure leaderboard.png | The full leaderboard. Reach comes in five different units, so every project keeps its own. Author: Shelby Temple; made with Claude Fable 5.2 | Table of the ten ranked projects with creator, idea, reach in its own unit, and a score from 9.3 to 10

Before anybody crowns a winner off that reach column: the numbers come in different units (32M video plays, 2M visitors, 199K installs, 398 Hacker News points). Is one HN upvote worth ten YouTube views? A thousand? I have no idea, and neither does anyone else, so nothing got squashed onto one scale.

Now count the normal charts. I'll save you the trouble: almost none. Position on an axis is the channel that [Cleveland and McGill's classic 1984 graphical perception research](https://vis.pku.edu.cn/course/visclass_f25/material/Graphical_perception.pdf) ranked as the most accurate to read, and these creators mostly walked past it for six others: **time you sit through, sound, play, behavior, participation and generative AI**. I'll point each one out as we go.

Every section has the real link, why it's special, my opening prompt, the Python we ended up with after a few rounds of polish and the chart it drew. To run along at home:

```bash
pip install matplotlib seaborn plotly pandas scipy scikit-learn vega_datasets
```

### One style brief, used ten times

Before the countdown I gave Claude a style brief, once, so the ten charts would read as one series instead of ten strangers at a bus stop:

::prompt
House style for every chart in this session. Dark background (#191919), one
sans-serif font, no top or right spines, faint gridlines. The title states the
takeaway, a gray subtitle explains the encoding, and the data source sits
bottom-left. Prefer direct labels to legends. Give me one setup cell with those
rcParams, four named accent colors and a frame(fig, title, subtitle, source) helper.
::end

::code 00_style

Every snippet below assumes that cell has run. Counting down from #10.

## 10. Timelapse of the Universe by melodysheep

**See the real thing:** [Timelapse of the Universe (2026 remaster)](https://www.youtube.com/watch?v=QTQVZuBV9oA)

The remaster dropped June 16, 2026 and has pulled in more than 1.9 million YouTube views and 67,000 likes, which is wild for ten minutes of gas clouds slowly getting organized.

melodysheep squeezes 13.8 billion years (about the age of the universe [according to Planck's data](https://www.esa.int/Science_Exploration/Space_Science/Planck/Planck_reveals_an_almost_perfect_Universe)) into those ten minutes, so millions of years vanish every second. The trick is that real time *is* the encoding. You don't read how long the dinosaurs lasted off an axis. You sit there and feel it pass. That's our first channel: **time you experience instead of time you read**.

The dinosaurs get a decent run, about seven seconds. We get 13 milliseconds, which feels right for the species that invented reply-all.

My opening prompt:

::prompt
Draw the same nine cosmic milestones twice, stacked. Top: where each one lands if
13.8 billion years is cut to a 10-minute video (linear, m:ss.xx timestamps).
Bottom: years ago on a log axis, past on the left. Use consensus dates from the
Big Bang to farming, stagger the labels so none collide, and put the human share
of the runtime in the title.
::end

A few rounds of polish later, here's where it landed:

::code 10_universe | Matplotlib

A log axis is the poor man's version of making your viewer sit through nine minutes where nothing much happens.

## 9. Artemis II Photo Timeline by Hank Green

**See the real thing:** [artemistimeline.com](https://artemistimeline.com/)

It picked up 370 Hacker News points and a lot of love from space nerds, myself very much included.

Hank Green joined NASA's Artemis II mission photos with their Flickr descriptions and trajectory data from the [JPL Horizons API](https://ssd-api.jpl.nasa.gov/doc/horizons.html), so every photo lands at a point in time *and* in space. Click one and it tells you where the spacecraft was relative to Earth and the Moon at that exact moment, down to which camera took it. He built it with Claude Code, which made me feel a little less weird about this whole recreation bit.

Here's what I asked for:

::prompt
Using seaborn's "planets" dataset, pin every exoplanet to when and where we found
it: discovery year on x (jittered), distance from Earth in light-years on a log y.
Color the three biggest detection methods, gray out the rest, mark Kepler's 2009
launch, and annotate why the transit cluster sits so much farther away.
::end

And the reply:

::code 09_planets | Matplotlib

We swapped a lunar photo archive for exoplanets. Still store-brand, but at least it's the store-brand that stayed in space.

## 8. World Monitor by Elie Habib

**See the real thing:** [worldmonitor.app](https://www.worldmonitor.app/)

According to [WIRED](https://www.wired.com/story/world-monitor-elie-habib/), it passed two million unique visitors by March 3, 2026.

World Monitor puts news, shipping, aviation, markets, infrastructure outages and geopolitical events onto one live map. The magic is connecting unrelated signals through place and time, so instead of flipping through 40 browser tabs you notice a shipping delay and a power outage converging on the same port on the same Tuesday.

It is intentionally dense. That's a choice for situational awareness, not a design mistake, and the right audience is a newsroom watching the planet. Bring this layout to a quarterly business review and somebody will spend the whole meeting asking which layer is revenue.

> "Computer-based visualization systems provide visual representations of datasets designed to help people carry out tasks more effectively."
> — Tamara Munzner, [Visualization Analysis and Design](https://www.routledge.com/Visualization-Analysis-and-Design/Munzner/p/book/9781466508910) (non-affiliate link)

For this one I wanted a feed that actually moves:

::prompt
Pull the live USGS CSV feed of M2.5+ earthquakes from the past week and map it
with plotly's scatter_geo, centered on the Pacific. Dot size doubles with each
magnitude step, color darkens with depth, the strongest quake gets a label, and
the count and date range go in the title. No borders, no coastline clutter.
::end

Claude kept it tight:

::code 08_quakes | Plotly

The chart changes every time you run it, which is about as real-time as the store-brand aisle gets.

## 7. Isometric NYC by Andy Coenen

**See the real thing:** [isometric.nyc](https://isometric.nyc/)

It hit 1,325 points on Show HN, and I lost a solid twenty minutes trying to find a bagel place I used to walk to.

Coenen turned all of New York City into explorable, SimCity-style pixel art, built from Google's 3D map tiles plus generative imagery. That's the **generative AI** channel doing real work. The hard part was consistency: thousands of independently generated tiles all had to agree on what a Manhattan street looks like, and [his write-up on that problem](https://cannoneyed.com/projects/isometric-nyc) is worth the read.

One caveat, because it matters. An HN score shows strong community love, but 1,325 points is not millions of verified visitors, and generated details can be flat-out wrong. Treat it as a vibe map, not a survey.

I pitched Claude a city made out of airline passengers:

::prompt
Build an isometric city from seaborn's "flights" dataset without mplot3d: project
the 12x12 year-by-month grid yourself and paint the towers back to front. Height
is passengers, a single blue ramp gets brighter with height, and every 100,000
passengers gets a floor line so readers can count stories. Label the tallest tower.
::end

It went full city planner:

::code 07_flight_city | Matplotlib

Coenen's city has the Chrysler Building. Ours has July.

## 6. Pixel Agents

**See the real thing:** [pixel-agents.com](https://pixel-agents.com/)

The project's site reports about 199,000 installs and 10,600 GitHub stars.

Pixel Agents turns your running AI coding agents into little office workers. When an agent is editing a file its little guy types away, and when it needs you, it stands up and waves like it's flagging down a waiter. That's **behavior** doing the job a status dot usually does. It works because you don't read it. You notice it out of the corner of your eye, the same way you notice a coworker pacing near your desk.

Watching three agents look this busy gave me a new appreciation for whoever had to supervise me during my first internship.

There's no "agent activity" dataset lying around, so I borrowed 30 people from an exercise study and gave them desk jobs:

::prompt
Using seaborn's "exercise" dataset, draw a pixel office. Define three 8x8 sprites
as strings: rest is asleep at a desk, walking is wandering to the coffee machine,
running is typing furiously. One row per behavior, one worker per person, sorted
by pulse, with a video-game health bar overhead showing pulse after 30 minutes.
::end

Claude's take:

::code 06_pixel_office | Matplotlib

No animation in the store-brand version, so the office is frozen mid-step like everybody at 4:59 on a Friday. A third of the staff is asleep. I'm told this is realistic.

## 5. Why Some People Mow a Lawn Better Than Others (The Pudding)

**See the real thing:** [pudding.cool/2026/06/mow](https://pudding.cool/2026/06/mow/)

This one comes from The Pudding team of Russell Samora, Florina Sutanto, Arjun Kakkar and Sushant Karki. As of their July 31, 2026 data snapshot, 30,954 people had finished the two required levels and 7,235 had finished every lawn.

You mow virtual lawns, and your path becomes the dataset. Under the hood this is coverage path planning, a cousin of the Traveling Salesman Problem, and on a single 49-square lawn players found 14,589 distinct solutions. Fourteen thousand ways to mow 49 squares!?!?

This is the **participation** channel. You're the audience and you're also the data, whether you signed up for that or not. I'd love to see a research team recruit 30,000 people that fast with a consent form instead of a lawnmower.

This one needed a lawn, so I grew one out of a handwritten digit and held a race:

::prompt
Turn the first handwritten 8 in sklearn's load_digits into a lawn (bright pixels
are grass). Race three mowing plans in small multiples: snake the rows, snake the
columns, and always-mow-the-nearest-square. Draw each path, dash the wasted trips
in orange, and score every plan by squares walked. The title names the winner.
::end

Here is the mowing plan Claude came back with:

::code 05_lawn | Matplotlib

Yes, we are mowing the number 8. Lazy beats tidy by exactly one square, and "boustrophedon" (snake-pattern rows, like an ox plowing a field) is now a word you know. The Pudding had 30,000 humans. We had one handwritten digit from the '90s.

## 4. God's Eye View by Bilawal Sidhu

**See the real thing:** [Palm Beach Learjet reconstruction](https://godseyeview.ai/reconstructions/florida-learjet-crash/) and the [video walkthrough](https://www.youtube.com/watch?v=W-XeARkcGrw)

It has more than 32 million combined views and plays across platforms, including 8.6 million on YouTube.

This project reconstructs the fatal Palm Beach Learjet crash, so a quick note first. Sidhu stitched publicly available ADS-B telemetry, weather radar and air traffic control audio, along with satellite imagery and ground footage, into his own interpretation of what happened. It is not an official investigative finding.

All of those sources are synced to one timeline in 3D space, and the result feels like a documentary built inside a geographic simulation. Getting a transponder feed that updates every second or so, radar scans that refresh every few minutes and an audio recording to agree on *when* and *where* is serious data engineering. It lets a viewer walk through the evidence in order instead of piecing it together from five browser tabs.

For the recreation I stayed well away from the subject matter and used a much tamer dataset:

::prompt
Using plotly's built-in gapminder data, draw a matplotlib 3D space-time cube for
the United States, Germany, Brazil, China, India and Nigeria. The floor is GDP per
person (log, dollar ticks) vs life expectancy, and height is the year. Give each
path a faint shadow on the floor and a plumb line, and label the lines directly.
::end

Here is the Python:

::code 04_cube | Matplotlib

Stacking time as a third axis is the classic space-time cube from time geography. Think of it as Sidhu's idea with the training wheels on: no sensor fusion, no radar, no audio to sync. Just six lines climbing through a box.

## 3. Train.Jazz by Joshua Wolk

**See the real thing:** [trainjazz.com](https://www.trainjazz.com/)

It earned 398 Hacker News points plus national coverage from [NPR](https://www.npr.org/transcripts/nx-s1-5917185).

Every subway line gets an instrument and live train positions become notes. The A train plays a jazz trombone, a wink at "Take the A Train," the Duke Ellington Orchestra classic (Billy Strayhorn actually wrote it, in case you ever need to win a bar trivia night). At rush hour about 1,000 trains are playing versus roughly 400 late at night, so 8 AM sounds noticeably busier than 2 AM.

This is the **sound** channel. Close your eyes and you can still tell 8 AM from 2 AM. (Does the 2 AM version land in a minor key? I have a strong hunch it does. Please send me that dataset.)

And here's where the reach caveat pays off. HN points alone are a community signal, but pair them with NPR and you've got reach well beyond data viz circles. It's still a different unit than views, which is exactly why I didn't convert it.

I asked for a duet made out of taxi pickups, one instrument per cab color, the way Wolk gives every line its own:

::prompt
Sonify seaborn's "taxis" dataset as a duet. Count pickups per hour for yellow and
green cabs, map each cab's hours onto two octaves of C major pentatonic (yellow is
the melody from C4, green the bass from C2), draw both as a piano roll with the
voices labeled directly, and write the mix to a WAV with numpy and scipy.
::end

Claude's version writes the WAV too:

::code 03_taxi_jazz | Matplotlib

::audio taxi_jazz.wav | Press play: 24 hours of New York taxi pickups in about seven seconds.

It sounds like a toddler found a xylophone, but it's your toddler and every note is a real pickup count.

## 2. USA Civ by Andrej Karpathy

**See the real thing:** [karpathy.ai/usaciv](https://karpathy.ai/usaciv/)

[The launch post on X](https://x.com/karpathy/status/2125779541952246039) drew millions of views and more than 30,000 likes.

Karpathy put 31 public datasets onto a hex map of the US styled like Civilization, so GDP shows up as gold and universities and national parks show up as wonders. There are 19 analytical lenses and 524 metro areas to poke at, and I poked at most of them on a weeknight when I should have been asleep.

This is the **play** channel. It borrows a visual language millions of people already know, and nobody needs a dashboard tutorial when the dashboard is a game they've sunk 400 hours into. If you work in enterprise BI, that should make you a little uncomfortable, in a good way.

I described the Civ look as best I could:

::prompt
Make a Civilization-style hex map of lower-48 airports from vega_datasets. Project
with a hand-written Albers equal-area function so every tile covers the same land,
color tiles on a dark-to-gold log ramp, and crown the eight busiest hubs (from
flights_airport) as capitals with a star and a city label. Small colorbar, no axes.
::end

Back came a hex map with capitals:

::code 02_civ | Matplotlib

One more turn? Just one more turn.

## 1. Football Data Portraits by Alexander Bogachev

**See the real thing:** [wc26.bogachev.fr](https://wc26.bogachev.fr/)

Bogachev reports about 9 million social views, 130,000 likes and comments, and 167,000 site views, and [Fast Company](https://www.fastcompany.com/91577156/world-cup-soccer-visualization-data) covered it too.

All 104 matches of the 2026 World Cup became 3D, fabric-like landscapes built from roughly 1,500 events each. Shot attempts rise as peaks scaled by xG (expected goals, the probability a shot ends up in the net), and momentum shapes the terrain around them.

Then there's "dramatic time." Bogachev squishes the dull midfield spells and stretches the big chances, so a goalless half hour shrinks into a narrow plain while a late equalizer gets room to tower. Remember time as a channel back at #10? Here it is again, except now it's been edited for drama like a Netflix sports doc.

Why #1? It's the most original encoding on the list, and it shows how a match *felt* using nothing but event data. I lost most of a Saturday morning clicking through group-stage matches looking for the bumpiest one.

Last prompt of the countdown, and the most ambitious:

::prompt
From StatsBomb's free open data on GitHub, load the 2022 World Cup final and keep
the shots (no shootout). Give each shot a Gaussian hill as tall as its xG, one lane
per team, and render the pitch as 64 sheared ridgelines painted back to front so it
reads as fabric, not a surface plot. Label the goals and merge any scored minutes apart.
::end

And the code that turned a final into terrain:

::code 01_final | Matplotlib

The final is all in there. France's near ridge is flat for 67 minutes, then Mbappé scores twice in about a minute and a half. Dramatic time would give that stretch the whole stage. Mine gives it the same width as a throw-in. This is the store-brand box where the mascot on the front is slightly off-model, and his looks like a sculpture you'd pay to stand next to.

## Honorable Mentions

These three just missed the cut:

- [Searching for Birds](https://searchingforbirds.visualcinnamon.com/) by Nadieh Bremer with Google Trends. Maybe the best handcrafted design of the year, across nearly 700 bird species. Left out only because I couldn't find solid virality numbers.
- [Lost Science](https://lost-science.kimalbrecht.com/) by Kim Albrecht for Nature. Shattered glass as a metaphor for cut research funding, and artistically bold.
- [US Job Market Visualizer](https://karpathy.ai/jobs/) by Andrej Karpathy. LLM-generated dimensions on classic charts. Left out so one person didn't grab two spots.

No recreations for these. Even the store-brand factory needs a day off.

## Final Thoughts

So, did the best data viz of 2026 use normal charts? Mostly no. The exciting work happened outside the usual chart catalog, in six channels:

::figure channels.png | The six channels from the top of the post, each with the project that leaned on it hardest. Author: Shelby Temple; made with Claude Fable 5.2 | Six tiles: time, sound, play, behavior, participation and generative AI, each naming the project that used it

I don't think classic charts are going anywhere. In a stakeholder review where someone has to make a call by Friday, clarity still wins, and nobody wants to hear the revenue forecast as a trombone solo. But these ten projects show where clear and beautiful can go next.

> "Creativity is very important to make your visualization more memorable, but always in an effective way."
> — Nadieh Bremer, in [Built In](https://builtin.com/data-science/data-sketches)

As for the recreations, each took one prompt and a few rounds of polish, while each real project took months of craft. That gap is the point. Store-brand gets you fed. The real box is why you walk down the aisle, so go click the real links.

A big thank you to Alexander Bogachev, Andrej Karpathy, Joshua Wolk, Bilawal Sidhu, Russell Samora, Florina Sutanto, Arjun Kakkar, Sushant Karki, Andy Coenen, Elie Habib, Hank Green, melodysheep and the Pixel Agents crew for making 2026 a fun year to look at data. I appreciate the read!

## Where to Go From Here

- [The Python Graph Gallery](https://python-graph-gallery.com/). Hundreds of matplotlib, seaborn and plotly examples with code, and the best starting point I know for making your own store-brand versions.
- [The Sonification Handbook](https://sonification.de/handbook/). Train.Jazz got you curious about turning data into sound? It's free, open access, and comes with sound examples.
- [A layered grammar of graphics](https://vita.had.co.nz/papers/layered-grammar.html) by Hadley Wickham. The paper behind a lot of modern charting libraries. After reading it you can tell which parts of these viral projects are new encodings and which are a fresh coat of paint.

One last thing. I said nobody wants to hear the revenue forecast as a trombone solo. I went ahead and wrote it anyway.

::figure closer.png | Finance asked for a bar chart. Technically, they got four. Author: Shelby Temple; made with Claude Fable 5.2 | Sheet music titled "Q4 Revenue Forecast, arranged for solo trombone": four bars labeled Q1 to Q4 whose notes rise like a revenue line, then slide off the staff in Q4 with the caption "wah wah waaaaah"
