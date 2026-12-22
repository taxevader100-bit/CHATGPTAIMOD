# Handover: how to rework a nation in this mod

Read this first. It records what the owner asked for in the USA, Italy, Croatia and Japan reworks, how each system was built, and how to do the same for **Germany** and the **Soviet Union**, which are next.

To start a rework, the owner can say: *"Read HANDOVER.md and rework Germany the same way."*

## 1. The mod

- Historical **multiplayer** mod for Hearts of Iron IV **1.20**. It should be fun and balanced, and still feel like WW2.
- Work happens on branch `italy-rework`. Nothing is pushed to GitHub unless the owner asks.
- Local mod: `Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod`. Copy only the changed files there, and first check that the owner has not edited them locally.
- The owner tests in the game. The assistant does not launch it, and says plainly what has not been tested.
- Every player needs the same version, and map or history changes need a new campaign.

## 2. The owner's rules

### Balance
- **National choices have a downside. Military choices never do.**
- Every percentage buff or penalty is **at least 5%**. No 1 to 3% filler.
- Prefer **real factories, each with its own building slot**, over percentage buffs.
- **No stability rewards.** Nations sit at 100% anyway, so the reward does nothing. Use factories, manpower, experience, convoys, research, equipment, political power or war support.
- Mini games and screens give **slight buffs only**.
- No permanent USA combat buffs aimed at Italy or Japan.
- Japan's war with China starts only with the focus Marco Polo Bridge. There is no decision for it.
- Keep the pacing of the war: do not move the dates of wars and big milestones without asking.
- A rework should leave **more** to do than before. Older additions may be removed if they get in the way.

### Content
- Keep the historical sides. No leaving, switching or creating factions and no wars on historical allies, unless the owner asks.
- Japan has no spy or nuclear focuses, at the owner's order. Ask before adding spies elsewhere. The USA still has both chapters until he decides. No changes to equipment statistics.
- Do not glorify fascism, Stalinism or atrocities. Irony, consequences and ordinary people carry the story.

### Writing
- "Larpy": it should feel like living in the period. Dry, human, a little funny, with **true details**.
- Plain English. No em dashes in game text.
- Mechanics must **make sense for that nation**. The owner rejected literal games (a card game, a car race) and asked for real institutions and rivalries instead.

### Pictures
- Focus icons may come from the owner's installed workshop mods.
- Event pictures from those mods are **not** cleared. Use the existing `GFX_report_event_*` pictures.
- Every focus and every new spirit gets its **own** icon. No repeats.

### Choices (the owner's strongest rule)
In the owner's words: *"you are just making the focuses look prettier without actually adding any difference to gameplay."*
- A choice only counts if the player **does something different afterwards**: another army or fleet, another place to fight, another economy, decisions that only that path has, or a price to manage.
- "+5% this or +5% that" is not a choice.
- Each big choice has 2 to 4 answers with 3 or 4 focuses of their own, and then the paths meet again.
- Do not reshuffle the old tree and rename it. Start from the big questions the nation faced.
- Compare military strength with HORST (`3516496049`), TFB (`2559317737`) and Hearts of Oak (`2566601386`) in the workshop folder. A finished army path should end near +10 to 15% army attack for everyone, plus about +15% in its speciality.
- One spirit per path, raised in three stages, instead of many small ones.
- **Focuses do not hand out divisions.** The owner found that they do little. Unlock the division design and give arms factories, manpower or equipment instead.
- **Show the real change to a spirit**, never a sentence that describes it: first the line `Modify <spirit> by`, then `add_to_variable` with its `tooltip`. Written descriptions drift from the real numbers.

## 3. The focus tree style

The owner called the USA tree "really good" and wanted Italy and Japan "in the same fashion". What makes it work:

- **8 to 11 separate chapters**, each its own block with its own starting focus. No single tangled web.
- **Short lines.** No crossings, no lines running through other focuses, no overlaps, no long jumps.
- **Forks that rejoin**, so a choice changes the route and does not cut off half the tree.
- **Names are real phrases**: things people said, titles, nicknames, places. Not "Industrial Effort II".
- **Descriptions of 30 to 55 words**, each telling one true story.
- A **shortcut** at the top of the tree for each chapter.
- About 25 to 45 **events**, tied to the focuses, with short human scenes.

| Nation | Focuses | Chapters | File |
|---|---|---|---|
| USA (the model) | 209 | see file | `common/national_focus/focus_USA_gpt.txt` |
| Italy | 204 | 9 | `common/national_focus/focus_ITA_gpt.txt` |
| Croatia | 127 | see file | `common/national_focus/focus_CRO_gpt.txt` |
| Canada | 71 | see file | `common/national_focus/focus_CAN_gpt.txt` |
| Japan | 199 | 10 | `common/national_focus/focus_JAP_gpt.txt` |

When rebuilding, keep the **old focus ids** wherever decisions, events or AI plans use them, and give them new names, texts, positions and icons. Compare the reward totals before and after (factories, slots, research, manpower).

Where things live, with Japan as the example:

- Icons: `gfx/interface/goals/jap_saga/<focus id>.dds`, registered in `interface/gpt_jap_saga.gfx` as `GFX_goal_saga_<focus id>` plus a `_shine` version
- Spirit icons: `gfx/interface/ideas/war_saga/`, registered in `interface/gpt_war_saga.gfx`
- Texts: `localisation/english/replace/jap_saga_l_english.yml`
- Spirits: `common/ideas/ideas_JAP_saga_gpt.txt` and, for the paths, `common/ideas/ideas_JAP_routes_gpt.txt`
- Orders that belong to one path: `common/decisions/gpt_JAP_route_decisions.txt`

## 4. The systems

### Paths (the best example is Japan)
Every large chapter opens with one decision. Japan has six:

| Question | Answers |
|---|---|
| How will the Army win? | Night infantry, tanks, big guns, jungle troops |
| What is the Navy for? | Carriers, battleships, the night fleet, submarines |
| What is the air force for? | Long range, home defence, torpedo bombers |
| Who owns the economy? | Mitsui, Mitsubishi, Sumitomo, Yasuda |
| Where does the war start? | Pearl Harbor, Luzon, the oil |
| What comes after victory? | Midway, Australia, India, dig in |

Italy has the same for army, navy, air, strategy, economy and empire. Croatia has it for the camp economy, the exile army and the fork between Berlin and Zagreb, with letters from Berlin that ask for men and rifles.

The USA is the exception: the owner had the choices in its army, navy and air chapters **removed**, along with the artillery path. Everything there can be taken in one game, so the spirits end lower (about +10% in each speciality). Its choices are political, plus Germany or Japan first and Bataan. Timed attack bonuses for each historical campaign were tried and **removed at his request: too railroaded**. Do not add them again. The army spirits can be finished before the war (1938 to 1940).

Canada is the tank nation of the Allies: medium tanks (The Ram) or heavy tanks (The Churchill), volunteers or conscription, London or Washington, France or Italy. The owner found its first military numbers too high, so keep its spirits at about +5% each.

**Croatia starts inland**, in state 921, Val Trompia (one tile, `11568`, cut out of Lombardy). The owner did not want it on Rhodes. The valley returns to Italy when Yugoslavia falls, and the factories go home. Some ids still say `island` or `lindos`. It has no fleet: the owner had it deleted.

**A new state needs** its own file in `history/states`, lines in `map/buildings.txt` for every building type, and lines in `map/airports.txt` and `map/rocketsites.txt`. State numbers may not have gaps. Splitting a tile also needs `provinces.bmp`, `definition.csv`, `unitstacks.txt` and the strategic region. Brazil's border was restored that way (tiles 13287 to 13291, states 922 and 923).

`common/countries/colors.txt` replaces the base game's file. A nation with the wrong colour is probably missing from it.

**Minors get no navy, no air force and no special forces** in focuses, decisions, spirits or events. Canada's starting fleet was left alone.

### Balance of power
A tug of war inside the nation. Each side gives buffs and costs the other side something. The middle is mild.

| | Japan | Italy | USA |
|---|---|---|---|
| Sides | Army against Navy | The Duce against the King | Main Street against the White House |
| Definition | `common/bop/gpt_JAP_bop.txt` | `common/bop/bop_ITA_gpt.txt` | `common/bop/gpt_USA_bop.txt` |
| Effects | `scripted_effects_JAP_liaison_gpt.txt` | `gpt_ITA_crown_effects.txt` | `scripted_effects_USA_home_gpt.txt` |
| Screen | The Liaison Conference, every 120 days: divide steel, oil and men | The Audience: real matters brought to the King, with two or three answers | Divide the Steel, every 120 days: tanks, ships, crates for friends or Main Street |

How it is built:

1. The balance has seven ranges from -1 to 1. Ranges must touch without gaps.
2. A setup effect creates it in `on_startup`, and a weekly check creates it for older saves.
3. Small and medium push effects (`JAP_service_army_small`, `JAP_service_navy_medium` and so on). Focuses, events and decisions call these and never the raw values.
4. An effect that pulls back to the middle (`JAP_service_middle`).
5. The AI gets a simple automatic version.

### The War Room
A map where the player buys offensives **region by region**. Japan has 28 regions; 51 were too many. The owner's requests: regions must not be whole countries, and the map should cover the ground that is really fought over.

| Rule | Value |
|---|---|
| Points per month | 8 base, **15 at most in total**, army focuses included |
| Bank | 100 |
| Limited offensive | 10 points, +15% army attack |
| Major offensive | 20 points, +25% army attack, +10% speed |
| Timing | 10 days of preparation, then 60 days |
| Running at once | 3 |
| Where nothing is planned | -10% army attack while at war |

A region opens when a neighbour is held. Some regions also open by sea or after a certain focus.

**All of it is written by `tools/war_room.py`.** Never edit the `gpt_offensives` files by hand, because the next run overwrites them. To add a nation:

1. Add a table of regions like `JAP_SECTORS`: number, name, states, flags, neighbours over water. Regions that touch are linked automatically.
2. Add an entry to `NATIONS` with its own `ev` (200, 400 and so on) and its own `art` prefix (`"ger_"`, `"sov_"`), plus `crop`, the part of the map to show.
3. Run `python tools/war_room.py --out some/test/folder` and look at the map picture. Then run it without `--out`.
4. By hand: set `GER_op_points = 20` and `GER_op_income = 0` in the history file, define the idea `GER_op_fronts_idea` with an icon, and give `add_to_variable = { GER_op_income = 1 }` to **no more than seven** army focuses, all on parts of the tree that every path reaches.

Tested with Japan (the output is identical to the files in the mod) and with a throwaway German map of 18 regions beside it. The German one was only checked as files, and it is not in the mod.

### State Lottery
**Germany and the Soviets already have this.** Every nation can stake 50 or 100 political power on civilian or military factories, every 60 days for each ticket.

| Stake | Nothing | Prizes | Average |
|---|---|---|---|
| 50 | 60% | 1 (30%), 2 (10%) | 0.5 |
| 100 | 50% | 1 (25%), 2 (18%), 3 (7%) | 0.82 |

Files: `gpt_lottery_decisions.txt`, `gpt_lottery_effects.txt`, `gpt_lottery_events.txt`.

### No Asia

Two lobby settings mean the same thing: the game rule "SR No Asia" and the start "No asia". Ask for either with the trigger `gpt_no_asia = yes`. `gpt_no_asia_setup` runs once at the start: Japan, China and Manchuria (`JAP`, `CHI`, `MIN`) go to inactive Sweden, and the USA, Britain, India and Italy are rebalanced.

- A focus that waits for a war with Japan needs a way out with `gpt_no_asia`.
- Never hand land to Japan without checking `country_exists = JAP`, or it comes back to life.
- The "No asia" start also takes the USA, Mexico, Australia and New Zealand out of the game. The rule does not.

### Paratroopers

They need their own equipment, `paratrooper_equipment` ("Airborne Equipment", 100 per battalion, `common/units/equipment/gpt_paratrooper_equipment.txt`), which the technology Paratroopers I unlocks. Transport planes can be built by everyone from the start.

### Pacific map
USA and Japan only. It shows who holds the islands. Germany and the Soviets do not need it. The island terrains have combat width 80.

## 5. Germany

**Today:** 103 focuses in `focus_GER_gpt.txt`, plus the shared Axis branch (`AXIS_cum`), which other nations use too. No balance of power. Two focus rewards still give stability.

**Watch out for:**
- Barbarossa already gives timed spirits to Germany and its allies (`GER_barbarossa`, 160 days) and starts missions for Moscow, Kiev and Leningrad. Decide whether the War Room replaces or adds to them, or the attack bonuses stack.
- `ger_inner_circle_inlay_window.txt` is empty **on purpose**. It switches off the vanilla Inner Circle. Do not delete it.
- Croatia, Italy and other Axis members depend on the shared branch and on German focuses. Check them after any change.

**Suggestions, not yet approved by the owner:**
- *Paths:* what kind of army (armour, infantry, air support), which front comes first, what the factories build.
- *Balance:* the General Staff against the Führer's headquarters. The Army side gives planning and organisation. The other side gives political power, war support and factory output, and costs officers and planning.
- *Screen:* the daily situation conference, with real arguments such as Kiev or Moscow in August 1941.
- *War Room:* the East, region by region: Minsk, Smolensk, Kiev, Kharkov, Rostov, Stalingrad and so on. France and the Balkans could come first.

## 6. The Soviet Union

**Today:** 151 focuses in `focus_SOV_gpt.txt`, and a second tree in `focus_SOV_post_cap_gpt.txt`. No balance of power. Fourteen focus rewards still give stability.

**Watch out for:**
- It already has working systems: the paranoia system, propaganda campaigns, industry relocation and the Great Patriotic War decisions. Build on them. A second system doing the same job would confuse players.
- Some focuses **take** stability, and the purges use it. Check whether the Soviets really sit at 100% before removing every stability reward. This may be the one nation where it matters.

**Suggestions, not yet approved by the owner:**
- *Paths:* deep battle or defence in depth, where the factories go, how much Lend-Lease to rely on.
- *Balance:* the Party against the Red Army. Unit commissars lost their equal command in 1940, got it back in July 1941 and lost it again in October 1942. The Party side gives political power, war support and recruitment. The Army side gives planning, organisation and cheaper doctrine.
- *Screen:* a Stavka session: divide tanks, guns and trains between fronts.
- *War Room:* the same eastern regions as Germany, taken back from the other side. Defensive operations would suit 1941 and would be new work.

## 7. Technical lessons

- The mod **replaces** many vanilla folders (see `replace_path` in the `.mod` file), including focuses, events, history, ideas, decisions, characters, scripted effects and triggers. Anything borrowed from vanilla needs every idea, effect and event it refers to.
- An empty file that shares a vanilla file's name switches the vanilla file off. Sometimes that is deliberate.
- **Crash on starting a campaign:** it came from ports placed one map row off. In `map/buildings.txt` and `map/unitstacks.txt`, picture row = 2047 minus the z value.
- `modifier_army_sub_unit_<unit>_attack_factor` only exists for infantry, marines, cavalry, militia, mountaineers and a few others. There is none for medium or heavy tanks: use the `army_armor_*` modifiers and a lower `build_cost_ic`.
- Every focus tree needs `continuous_focus_position` below its lowest focus on the left. Without it the panel sits at x 50, y 1000 and hides what is there. One row is 130 high.
- Script files are UTF-8 without BOM. Localisation `.yml` files need the BOM.
- In triggers write `command_power > 20`. `has_command_power` does not work.
- Do not use `dirty` in scripted windows.
- Screens share one variable per nation (`JAP_mg_open`, `USA_mg_open`), so only one is open at a time.
- Give every screen a decision that opens it and a button that closes it. Windows are for human players only (`is_ai = no`).

## 8. Checks before saying it is done

1. Braces balance in every changed file.
2. Every focus, idea, event, effect, picture and text that is used also exists.
3. Every focus can be reached, whichever choices are taken.
4. Draw the tree and look at it: no overlaps, crossings or long lines.
5. Simulate the screens: costs, limits, the AI, and that the window always closes.
6. No stability rewards, no buffs under 5%, no repeated icons.
7. Say what was checked, and that the game itself was not run.

## 9. Open questions for the owner

- Should the USA lose its spy and nuclear focuses, as Japan did?
- Is the No Asia balancing too hard on the USA? It loses 2 civilian factories and 2 dockyards in each home state.
- Should the "No asia" start keep the USA in the game?
- Push `italy-rework` to GitHub after the test campaign loads?
- May event pictures from other mods be used?
- Has the crash on campaign start been confirmed as fixed?
