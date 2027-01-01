# Handover

Historical **multiplayer** mod for Hearts of Iron IV **1.20**. It should be fun, balanced, and still feel like WW2. Read sections 1 to 4 before changing anything. The rest is reference.

Germany and the Soviet Union were rebuilt on 29 December 2026 and are described in section 8. **They have not been run in the game yet.** The other notes were last checked against the files on 27 December 2026.

## 1. How a change should go

1. **Read the request literally.** Do what was asked, no more. If the owner asks for a small thing, do not add a system.
2. **Look at what exists** in that nation's tree, ideas, decisions and events. Reuse it.
3. **Compare numbers first** (section 3). Check what similar nations get before choosing any value.
4. **Make it small.** A new block is about 10 focuses, not 25. The owner has said: do not bloat the tree.
5. **Check it** (section 7), then copy the changed files to the local mod.
6. **Report plainly:** what changed, what was checked, and that the game itself was not run.

| Good | Bad (the owner rejected these) |
|---|---|
| A fork that gives a different army, economy or set of decisions | "+5% this or +5% that" |
| +20% civilian construction **and** fewer consumer goods, for a little political power | 5% consumer goods for some construction speed ("bait") |
| Real factories, each with its own building slot | Small percentage filler, stability rewards |
| Unlocking a division design, equipment, manpower | Focuses that hand out divisions |
| A real institution or rivalry of that nation | A card game, a car race |
| One spirit raised in stages | Many small spirits |
| A choice that changes the war or leads on to something | A choice that ends in nothing |

## 2. The owner's rules

- Do not launch the game. The owner starts it. Read `error.log` afterwards.

**Balance**
- National choices have a downside, but the trade must still be **worth taking**. Military choices have no downside.
- Every percentage is at least 5%, unless the owner names a smaller number himself.
- **Few spirits.** The owner says that Japan and the USA collect too many (45 and 56 ideas in the lobby save, against 29 for Germany). The American ladders of three spirits stay, he asked for them back on 30 December. Do not change Japan until he asks, and do not repeat it elsewhere.
- Balance for human players. The owner does not care what the AI picks.
- No stability rewards for nations that already sit high. The Soviets start at 50% and Germany at 75%, so check first.
- Do not move the dates of wars and big milestones without asking.
- Minors get no new navy, air force or special forces. No changes to equipment statistics unless the owner asks. The tank changes he asked for are in section 5.

**Content**
- Keep the historical sides. No new factions, side switches or wars on allies unless asked.
- Spy agencies are switched off and every country shares about 90% intel (`00_ideologies.txt`). Do not give agency, operative or decryption bonuses.
- No nuclear focuses for Japan. Ask before adding them elsewhere.
- Do not glorify fascism, Stalinism or atrocities. Ordinary people and consequences carry the story.

**Writing and pictures**
- Plain English, dry, human, a little funny, with true details. No em dashes in game text.
- Focus names say plainly what the focus does or which event it is ("Convert the Soviet Railways", "Operation Typhoon"). No clever references. Descriptions are 20 to 35 words: first the effect, then one true detail. Look at Horst for the tone.
- Every focus and spirit has its own icon. Focus icons may come from the owner's workshop mods. Event pictures may not: use vanilla `GFX_report_event_*`.
- Show the real change to a spirit (`swap_ideas`, or `Modify <spirit> by` with variable tooltips), never a sentence that describes it.

**Tree style** (the USA tree is the model)
- Separate chapters with their own first focus. Few shortcuts: only the main parts of a tree (Germany 6, Soviets 4, USA 9), never one per branch. Short lines, no crossings, no overlaps.
- Forks of 2 to 4 answers that meet again. Each answer changes what the player does next.
- Keep old focus ids when decisions, events or AI plans use them.

## 3. Balance yardstick

This mod is not vanilla. From `common/defines/gpt_defines.lua`:

| Define | Value | Why it matters |
|---|---|---|
| `PLANNING_MAX` | 0.15 | A permanent +10% attack is worth two thirds of full planning |
| `COMBAT_STACKING_START` / `PENALTY` | 4 divisions / -20% each | Few divisions fight at once, so quality buffs count for more |
| `UNIT_DIGIN_CAP` | 2 | Flat dig-in bonuses are huge |
| `MAX_SHARED_SLOTS` | 99 | Nothing stops factories piling up in one state |

**Targets for a finished tree**
- Army attack: +10 to 15% overall, about +15% more in the speciality of a major.
- Minors: +5 to 15% in one speciality. Canada about +5% per spirit.
- Factory output: about +15 to 30% from the tree.
- A 35 day focus (`cost = 5`) gives at most 2 factories of one type in a state.

**Factories gained from focuses** (typical playthrough, measured from the files)

| Nation | Civilian | Military |
|---|---|---|
| Finland | 4 | 3 |
| Hungary | 10 | 10 |
| Romania | 12 | 12 |
| Bulgaria | 12 | 7 |
| Czechoslovakia / Slovakia | 11 | 12 (27 at most) |
| Spain | 30 | 14 |
| Australia (most focuses take half the usual time; measured before some civilian factories became military on 27 December) | 20 | 22 |
| Canada (19 on the London route) | 21 | 26 |
| Croatia (measured before 15 economic focuses were removed on 27 December, now lower) | 19 | 19 |
| Mongolia (whole tree, about eight years) | 17 | 16 |
| Soviet Union (148 focuses, one route: Urals and the civilian plan; six civilian ones become nine military in Tractors Into Tanks) | 79 | 100 |
| Soviet Union (Donbas and the arms plan) | 75 | 96 |
| Germany (125 focuses, Four Year Plan, only one side of each choice, without the Endsieg) | 35 | 101 |

Outside references are HORST (`3516496049`) and GDU (`3659621171`) in the workshop folder. TFB (`2559317737`) and Hearts of Oak (`2566601386`) are not on the PC: the download of Oak stopped because the disk was full.

**What the two sides really did** (the same save, read again): the Soviets finished 78 focuses and Germany 55 by August 1943. The Soviets had 300 factories on T-44s, 63 on LaGG-3, 60 on support equipment, 45 on artillery, 40 each on assault guns and Il-2, 25 each on anti-tank guns and BTRs. 196 of their divisions were infantry (11 infantry, 5 artillery, 2 anti-tank, 1 anti-air battalions). They used no cavalry, rocket artillery or strategic bombers, so do not build choices on those. They took the civilian plan. Germany took the Four Year Plan and stood on `GER_war_economy0`, the lowest step, so that step is a normal late game.

**What a real lobby looks like** (save `FRF_1943_08_24_08`, 17 players, played on the trees of `main`)
- Germany: 332 divisions, 122 of them given by the Atlantic Wall focus. 598 military factories, 170 of 552 working ones on medium tanks, 76 on fighters. No modern artillery, fighters, close air support, anti-air or medium tanks left in stock.
- Soviet Union: 254 divisions, 651 military factories, 300 of them on medium tanks. Moscow was lost, Leningrad and Stalingrad were held.
- In the recorded battles from April to August 1943 the Soviets lost about 11.9 million men and the Axis 2.9 million.
- **The Soviets fight the whole Axis.** Of 3,644 recorded battles, Germany was in 2,503, Hungary in 1,132, Spain in 452, Japan in 415 and Croatia in 157. The European Axis had 1,439 military factories.

## 4. Working setup

- GitHub: https://github.com/taxevader100-bit/CHATGPTAIMOD. The paths below are on the owner's PC. Anyone else clones the repository and uses their own mod folder.
- Repository: `AppData/Local/Temp/CHATGPTAIMOD`. It is in a Temp folder, so **push often** or move it.
- Branches: work on `main` and push only to `main`, unless the owner says otherwise. **Exception: the new German and Soviet trees are on `rework/german-soviet-trees`. Do not merge them into `main` until the owner says so.** `italy-rework` is no longer updated. Push only when the owner asks.
- Local mod: `Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod`. Copy only changed files, after checking that the owner has not edited them there. Since 29 December it holds `rework/german-soviet-trees`, not `main`. When a file is deleted in the repository, delete it there too.
- The owner tests in the game. Map or history changes need a new campaign, and every player needs the same version.
- Other people push too, sometimes straight to `main`. Fetch before every push and merge their work. Never force push. Merge large branches in a separate git worktree.
- **UK rework** (by skrubway): **in `main` since 26 December, and it stays** (owner's decision, 27 December). It was reverted once on 22 December; do not revert it again. skrubway works in the branch `CHUDWAY-UK-BIO-MODDING` and merges it himself.

## 5. Where things are

Files follow the pattern `focus_<TAG>_gpt.txt`, `ideas_<TAG>_*`, `gpt_<TAG>_decisions.txt`, `events_<TAG>_saga_gpt.txt`, `localisation/english/replace/<tag>_saga_l_english.yml`.

| Nation | State |
|---|---|
| USA (175 focuses, 38 weak or event-only ones cut on 30 December. No focus may only fire an event or give one loose 5%. The owner wants the step by step chains kept, such as Gun Club, Mahan, Ching Lee: do not merge focuses into one another here) | Done, not yet run in the game. **Prewar brake:** the dynamic modifier `USA_neutrality_dm` (The Neutrality Acts, -60% factory and -50% dockyard output at the start, -20% each at best before the war). Focuses and five bills loosen it, war with a major power ends it (`USA_neutrality_end`, called by `USA_update_war_production`). Everything is in `gpt_USA_neutrality_effects.txt`. A focus only sends a bill (`USA_send_bill_1` to `5`), the law comes from the roll call. For Lend-Lease ask `USA_lend_lease_passed`, not the focus. On the Roosevelt route the military factories that focuses give before the war fell from 70 to 32 (10 of them in the USSR, 5 in the Philippines), most of the rest moved behind the war. Army, navy and air have no forks, at the owner's request. Do not add timed attack bonuses again. Cuba (315) belongs to the `SWE` placeholder until the focus `USA_remember_the_maine` creates `CUB` and gives a war goal. It needs a war already running, so an easy war cannot open the `has_war` focuses and laws early |
| Italy (190), Japan (199) | Done. Forks for army, navy, air, economy and strategy |
| Britain (87) | The rework by skrubway. Appeasement or containment, tanks or infantry, and three answers for the Empire. Also changed the British ideas and history file, and the start units of Albania, Denmark, the Netherlands and Yugoslavia. The containment units are in `history/units/ENG_containment_*`. His decisions and modifiers are in `skrubway_autismo.txt` and `skrubway_autism_modifers.txt`. Balance not reviewed yet |
| Croatia (112) | Done. Starts in Istria (852, all factories) and Zara (163), which return to Italy when Yugoslavia falls (`CRO_give_back_the_coast`). The economic tree can be finished there. Buildings, slots, ore and people then move home (`CRO_island_goes_home`), so any focus that builds in 852 must add its slots to `CRO_island_slots`. No fleet and no naval focuses, although it now has a coast. Some ids still say `island`. Focus factories were cut by a quarter on 23 December at the owner's request. On 27 December deviouslittleman removed the 15 focuses of the exile economy (the Harbour Office to the Quarry, the Legion's Arsenal and Gardens and Trade) and their three decisions. The owner approved this: do not bring them back. While in exile the spirit A State without Citizens costs 5% consumer goods, also at the owner's request |
| Canada (71) | Done. Medium or heavy tanks, volunteers or conscription, London or Washington. Factories were cut by a third on 22 December and raised by a quarter twice on 23 December, then cut by about 15%, all at the owner's request |
| Australia (151) | By deviouslittleman. Called the Australasian Confederation. Owns New Zealand's land, so **`NZL` does not exist at the start**: do not give it land, units or wars. Each conscription focus unlocks the next law |
| Brazil (81) | Starts as a USA colony, like Mexico and the Philippines. That level sends no factories to the USA and cannot be lowered |
| Mexico (279) | By deviouslittleman, from Kaiserreich. Starts as a USA colony. New files end in `_MEX_tree_gpt`. No civil war. Balance not reviewed yet |
| Czechoslovakia / Slovakia (55) | Tag `CZE`. Renamed by the cosmetic tag `CZE_SLO` when `GER_end_of_czechoslovakia` completes. Prewar spirits end then |
| Mongolia (270) | Done. See below |
| Germany (125) | New tree on the branch `rework/german-soviet-trees`: economy and foreign policy with the war in the West above, the Wehrmacht, the war in the East and the Endsieg below. See section 8 |
| Soviet Union (148) | New tree on the branch `rework/german-soviet-trees`: the Five-Year Plans, politics and the purge above, the Red Army with the arms industry, the air force and the fleet, and the war below. See section 8 |

**Mongolia**
- Drawn in the shape of a ger. Deliberately silly and far too big, both at the owner's request: rule 4 in section 1 does not apply here, but keep the finished totals where they are.
- The side focuses take one or two weeks and give little each. Icons come from KaiserreduX and other downloaded mods (`goals/mon_saga`).
- Forks: Katyushas, tanks or special forces (allowed here, at his request), and Moscow's credit or the caravans.
- Four leaders: Choibalsan, Baron Ungern-Sternberg (four endings), the Ninth Bogd or the ghost of Genghis Khan, each with a name, flag and colour.
- The government stays communist on paper, so the Soviet alliance and the laws keep working. The other three leaders set `MON_choibalsan_ascended_flag`, or an event brings Choibalsan back in 1939.
- Decisions are in `gpt_MON_decisions.txt`.

**Systems**

| System | What to know |
|---|---|
| Balance of power (USA, Italy, Japan, Croatia, Soviet Union, Germany) | `common/bop/`. Seven ranges from -1 to 1 without gaps. Focuses and events call small, medium and middle push effects, never raw values |
| War Room (Japan) | **Generated by `tools/war_room.py`. Never edit `gpt_offensives` files by hand.** 8 points a month, 15 at most with focuses |
| Races and Slots | Replaced blackjack. One window with two tabs, opened from its decision category. Slots cost 25 political power every 30 days. Uma Musume races cost 50 every 60 days and pay 1 to 4 factories. The AI plays through two hidden decisions. The odds in `gpt_gaming_l_english.yml` must match `gpt_gaming_effects.txt` |
| The Roll Call (USA) | Minigame for the five bills, opened in the Congress tab. Five hours, 218 votes. Talking works 60% of the time, one promise costs 25 political power, the lobby takes two steps from the bloc with the megaphone unless we go there. Uses `USA_mg_open = 4`. The numbers in `usa_neutrality_l_english.yml` must match the effects. Simulated: a careful player passes 25 to 40% on the America First route without watering down, 62 to 87% with All Aid Short of War and This Is London |
| Bottom of the Ninth (USA) | Baseball minigame, in the category Main Street and the White House, every 90 days. Win 100 political power, tie 40, loss 10 |
| Fleet stories | `gpt_navy` events, players only. Each country hears each story once |
| Endsieg (Germany) | 11 focuses for a losing Germany, ending in the Battle of Berlin. Events in `events_GER_endsieg_gpt.txt` |
| No Asia | Test with `gpt_no_asia = yes`. A focus that waits for war with Japan needs a way out. Check `country_exists = JAP` before giving Japan land |
| Paratroopers | Removed. The techs, doctrines, raids and airdrop projects are switched off, not deleted. Do not hand them out |
| Submarines | Back in, all four hulls and both snorkels. Submarine focuses use `ss_tech`, not `dd_tech` |
| Pacific map | USA and Japan only |
| Tank guns and turrets | Changed on 27 December at the owner's request, so do not undo them. Tank howitzers lost 20% soft attack (51.2, 56.8 and 68). The heavy howitzer unlocks with Improved Medium Cannons (`medium_guns2`), halves the hard attack of the whole design and does not fit the light one-man turret. That turret refuses heavy cannons too, because the game blocks whole gun categories. All three fixed superstructures now have -70% breakthrough, -20% soft attack and -20% hard attack, and the heavy one costs 4. A buff to towed anti-tank guns was tried and taken back |
| Land doctrines | Only the subdoctrines were cut, at the owner's request. Leave the grand doctrines alone. Tank breakthrough is now 10% from Armored Spearhead, 10% from Armored Cavalry (light tanks) and 5% from Dispersed Armor. Deep Battle gives the whole army 15%. Self-propelled support gives 15% soft attack and 20% breakthrough |
| Deep desert colour | Deep desert uses the same ground textures as desert. The red comes only from the tint map `map/terrain/colormap_rgb_cityemissivemask_a.dds`, painted over the deep desert provinces. If those provinces change, repaint it from a fresh vanilla copy. Not yet seen in the game |
| Tank designer | The equipment tag moved to the right of the equipment icon, because it covered a module slot the mod adds. If you move it again, move `tag_icon_bg`, `niche_button` and `niche_icon_selector` together in `tank_designer_view.gui`. Not yet seen in the game |

**Adding a nation to the War Room:** add a region table like `JAP_SECTORS` and a full entry in `NATIONS`. It needs every key Japan has: `ev` (200, 400 and so on), `puppet`, `base`, `coast`, `south`, `war`, `title`, `fronts`, `ai`, `art`, `crop`, `button_date`, `sectors`. Replace Japanese flavour text through `loc`. Test with `--out some/folder`. By hand: set `<TAG>_op_points = 20` and `<TAG>_op_income = 0` in the history file, define `<TAG>_op_fronts_idea`, and let focuses add at most 7 income in total.

## 6. Technical traps

- The `.mod` file **replaces** whole vanilla folders (focuses, events, ideas, decisions, characters, effects and more). Anything borrowed from vanilla needs every idea, effect, event and trait it refers to.
- An empty file with a vanilla name switches the vanilla file off, sometimes on purpose. Leave `ger_inner_circle_inlay_window.txt` alone.
- After removing a focus, idea or event, search the **whole mod** for its id. Other nations wait for it.
- Script files are UTF-8 without BOM. Localisation needs the BOM.
- A new state needs `history/states`, `map/buildings.txt` (every building type), `map/airports.txt` and `map/rocketsites.txt`. State numbers may not have gaps. Ports placed one map row off crash the campaign start.
- Every tree needs `continuous_focus_position` below its lowest focus on the left. One row is 130 high. Still missing in the trees `FIN`, `FRA`, `FRF`, `NZL` and `SAF`.
- `consumer_goods_expected_value`: positive is bad, negative is good.
- There is no attack modifier for medium or heavy tanks alone. Use `army_armor_*` and `build_cost_ic`.
- Write `command_power > 20`, not `has_command_power`. Do not use `dirty` in scripted windows.
- Japanese and American screens share `<TAG>_mg_open`, so one opens at a time. Italy uses `ITA_crown_open`. The War Room uses `JAP_op_window` and **can** overlap the others.
- Scripts keep three decimals. For something like 0.75% a month, count in percent and divide by 100.
- Names used as script tokens need a line in `common/synchronized_dynamic_tokens/gpt_tokens.txt`, or multiplayer can desync. `error.log` names the missing ones.
- `effect_tooltip` only shows an effect. Something else must really give it.
- Scripted peace deals run in `on_capitulation` (`gpt_mechanics_on_actions.txt`): Japan annexes China, and the USA annexes Japan with all its puppets and Siam.
- A small state should not hold most of a country's victory points: losing 80% of them means surrender.
- `on_startup` has no scope: triggers must sit inside a country, for example `GER = { ... }`. In history files a free-standing `else` is ignored, so write two `if` blocks.
- Ship designs must follow this mod's own module rules (`dp_ship_secondaries`, no `ship_secondaries_3`). Copied vanilla designs are rejected and the ships start broken.
- Bonuses for one area are dynamic modifiers on states. `scope = GER` limits them to one country, and `attacker_modifier = yes` makes them count for attackers from outside the state. For several countries, add the modifier once per country (`GER_chosen_front_effect`).
- Bonuses against one country sit in `targeted_modifier`, outside `modifier`. A script that reads only `modifier` misses the 20% of Fall Blau.
- Saves are binary. Strings (tags, focuses, equipment, ideas) are readable in them, field names are numbers.
- Every screen needs a decision that opens it and a button that closes it, for humans only (`is_ai = no`).

## 7. Checks before saying it is done

1. Braces balance in every changed file.
2. Every focus, idea, event, effect, picture and text that is used exists, across the whole mod.
3. Every focus can be reached on every route. No overlaps.
4. Finished-tree totals fit section 3. Look for one focus that gives far more than its neighbours. Add up all attack, defence and organisation of both sides, with `targeted_modifier` and all allies.
5. No stability rewards without a reason, nothing under 5% that the owner did not ask for, no repeated icons, few spirits.
6. Costs, limits and closing buttons work in every decision and screen.
7. After the owner has run the game, read `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log`, and `crashes/` if it crashed. The game finds errors that searching the files does not.

## 8. Germany and the Soviet Union: the new trees

Reworked again later on 29 December 2026 at the owner's request: wider than long, real choices only, no bait, new economic modifiers. That second version is not committed yet and has not been run in the game.

Built on 29 December 2026 from vanilla, GDU, Horst, the old tree of this mod and the lobby save in section 3. On the branch `rework/german-soviet-trees` and in the local mod. **Next step: the owner tests, then read `error.log`.**

Watch in the test: whether the Soviets hold in 1941 when the Allies do nothing. If they break, shorten the 150 days of `GER_chosen_front_effect` first and leave the percentages of the owner alone.

### Germany: what is there

- 172 focuses, 82 columns and 17 rows, rebuilt on 30 December on the base of the old TZARMOD tree at the owner's request ("more fleshed out, not too condensed"). One or two effects for each focus: do not merge steps again. Two bands: economy, Ruhr, Reichsbahn and the West start on row 0 or 1; army, Luftwaffe, Kriegsmarine, the East and the Endsieg start on row 11. The economy has two paths (Schacht, Four Year Plan) which meet in Research Grants and German War Economy. The Tripartite Pact has no line, its `available` asks for Weserübung or Fall Gelb. Chapter roots use `GER_focus_style`. The panel over the economy is a focus inlay window (`gpt_GER_steel_panel`): x = 96 * column of the root + 66 - 320. The shared Axis focuses sit right of the West (offset 52 in `friendshipaxis.txt`), the Second Eastern War below them. Texts are in `ger_tree_l_english.yml`, spirits in `ideas_GER_gpt.txt`.
- **New or back in the tree:** Bilateral Trade, Greater Economic Area, Clean Up the Ministries, Freeze the Prices, IG Farben, Salzgitter, Shadow Factories, Committees and Rings, Rheinmetall, Zeiss, Share the Licenses, Pressure Sweden, Flak Towers, Reinforced Concrete, Alsace and Luxembourg, Swiss Gold, the Battle of Britain with a choice (airfields or London), Dams on the Nile, engineers, mountain divisions, tank school, Peenemünde, Ta 152, Modern Warships, Tirpitz, Norway bases, Trade Interdiction, Happy Time, Hiwis, winter clothes, Oil Brigade and the whole old Endsieg.
- **Few spirits.** Focuses raise three staged spirits: `GER_economy_modifier`, `GER_army_modifier` and `GER_airforce_modifier`. Cheaper equipment uses `add_equipment_bonus`, which needs no spirit. Do the same for anything new.
- Names say what a focus does. Descriptions explain the effect with one historical detail.
- **Economy:** Schacht imports ore and builds civilian factories. Göring gets output and arms factories on the ladder `GER_war_economy0` to `6`, which wears down during the war.
- China is open until the war in Asia, Japan always. Short War, Long War and Competing Designs were bait and are gone. Standardized Production carries their 5% output and 5% consumer goods.
- **Barbarossa:** the spirit `GER_barbarossa` is the one from `main` (160 days). Do not change it, nor the versions for Italy and the minors. On top of it, the area Germany chooses in 1941 and 1942 gives the whole Axis 2.5% attack and the Soviets 65% less entrenchment for 150 days, at the owner's request (`GER_chosen_front_effect`).
- In 1942 Germany chooses the center (Second Moscow Offensive) or Stalingrad, which includes the Caucasus and its oil. Moscow itself has no bonus.
- The attack bonuses against the Soviets are in `targeted_modifier` blocks: Barbarossa 17.5% (15% for Italy and the minors), Blau 20%, Citadel 18%, Solstice 15%. Read them when you compare the two sides.
- **The Steel Board** (tab `GER_steel_category`, `gpt_GER_steel_map_effects.txt`): army, Luftwaffe, navy, Reichsbahn and civilians have 0 to 3 levels of steel (`GER_st_*`). `GER_steel_update` rebuilds the spirit `GER_steel_modifier` from the levels, so never add to its variables directly. Up to 2 levels more than `GER_st_cap` can be promised, for 10% output and 5% stability each. The window has real buttons. Every four months one office asks for steel (`ger_steel.1` to `.5`).
- **The Map Table** (tab `GER_map_table_category`, opened by Directive No. 21): eight preparations, two at a time, 60 days each. They replace the three preparation focuses and the winter choice. What is ready gives `GER_prepared_modifier` for 160 days, apart from `GER_barbarossa`. A preparation that is finished during the campaign still counts (`GER_apply_preparations`). What is missing costs something in `ger_map.1` to `.4`, by calendar: August, September, October, December 1941.
- **Headquarters against the General Staff:** balance of power `GER_command_balance` (`gpt_GER_bop.txt`, `gpt_GER_command_effects.txt`, `gpt_GER_command_decisions.txt`), built like the Soviet one. Five conferences in turn (`ger_situation.1` to `.5`). It holds no attack or defence.
- **No events that only give crumbs, no staged branch spirits.** The owner had 24 scene events and a set of staged spirits removed on 29 December 2026.
- Windows, spirit icons: `interface/gpt_GER_steel_map.gui`, `gfx/interface/ger_steel_map/`. No swastikas in new art.
- **Decisions** (`gpt_eastern_front_decisions.txt`): Elastic Defense or Hold at All Costs, Citadel, Solstice. Same effects and dates as the old focuses. Citadel no longer depends on Fall Blau.
- **Divisions from focuses:** only the Atlantic Wall (122, half equipped, the lobby needs them), the SS (21) and the Afrika Korps (17). Other focuses give Germany no units and no equipment, at the owner's request. The exceptions are the old Endsieg (rifles, bicycles, trucks from 1944) and the hulls of the Bismarck and the Tirpitz. The 102 Volkssturm divisions and two Tiger divisions of the old tree are gone. The Volkssturm now gives recruits and shorter training.
- Shares the Axis branch (`AXIS_cum`, `friendshipaxis.txt`) with other nations. Its place in the German tree is the offset for `german_focus`, now at the top right. Check them after any change.
- On every route, `GER_france_taken` gives a spirit whose production efficiency cap grows 0.75% a month without a limit (`on_actions_GER_gpt.txt`). It excludes moving French industry to Germany.
- Seven decisions (`gpt_GER_ss_decisions.txt`) raise two veteran SS panzer divisions each, one decision every two months from October 1941 to October 1942.
- The last 3 focuses of the East answer the West Russian Front. They stay hidden until the flag `gpt_operation_suvorov` is set.

### Soviet Union: what is there

- **Start (1 January 2027, at the owner's request):** 70 civilian and 53 military factories instead of 90 and 63, cut in `history/states`, no state to zero. The focus lengths stay as they were: 35 days for all was tried and taken back the same day.
- **The armed forces are one tree** since 31 December, at the owner's request: Reform the Red Army leads to Spain, the mechanized corps, the arms industry, the aircraft industry and the fleet. The Great Patriotic War stays a tree of its own.
- 148 focuses, 70 columns and 16 rows. **Shape** (both trees, after the newest vanilla ones, at the owner's request): every topic is its own pyramid with one root, forks, and lines that come back together. No long row of equal columns under one header.
- **The three levels of the plan are three branches:** build (`SOV_heavy_industry`), arm (`SOV_third_five_year_plan`) and war (`SOV_war_plan`, from June 1940 with six quotas met, or at war with Germany). The second and third change the economy law (`planned_economy_armament`, `planned_economy_total` in `_economic.txt`). The panel over each branch is a focus inlay window (`common/focus_inlay_windows/gpt_SOV_plan_levels.txt`, `interface/gpt_SOV_plan_levels.gui`). If a branch moves, move its `inlay_window` position too: x = 96 * column + 66 - 320.
- **How a focus is built** (both trees, after the UK and French ones): one or two strong effects, not a list of small ones. Research is mostly 100 to 200%, often twice, and a cheaper item is 10 to 25% cheaper. No 25 experience or 25 political power beside another effect. No fillers: a focus that only gives political power, stability or war support is what the owner calls useless. The owner wants it dense and not too wide: peacetime above, the military below. **The owner's games end in 1942 and never went past 1943.** So everything strong comes by the end of 1942, and 1943 to 1945 holds only extras. The dates of the late war focuses were moved forward for this, up to nine months before the real ones.
- **Industry research was cut on 1 January 2027, at the owner's request** (16 bonuses on industry technology became 6: one each from Foreign Experts, Our Own Machine Tools, The Brilliant Genius and The Stalin Prizes, two from German Machines). Do not add new ones. The bonuses that research one year ahead of time stay, the owner wants them.
- **Everyone does the whole army**, at the owner's request: tanks, artillery and infantry weapons, fighters and ground attack aircraft are not choices. New army focuses only spread out bonuses that Lessons of War and Kursk had.
- **Real choices are in the economy:** the Donbas (more factories, but in Ukraine) or the Urals (fewer, safe). Our specialists or foreign experts. The civilian or the arms plan, each with a follow-up. Urals, Siberia or Central Asia for the evacuation. The evacuation decisions move 3 civilian and 3 military factories every four days until the end of 1941.
- **The Five-Year Plan** (tab `SOV_gosplan_category`, `gpt_SOV_plan_purge_decisions.txt`): five quotas with three levels each. A quota runs 240 days, two at once, and costs 5% consumer goods while it runs. The plan focuses raise the level cap `SOV_q_cap` to 1, 2 and 3. A met quota adds to the plan spirit (`SOV_fyp_*`), and heavy industry and armaments also give 2 factories. A missed one fires `sov_plan.11` to `.15`, one for each sector, so two on the same day do not mix. Quotas 5, 10 and 15 give 3, 4 and 5 factories (`sov_plan.21` to `.23`). Storming gives 45 more days. The guns and tanks quotas ask for an increase over the day the quota began (`SOV_t_*`, `num_equipment@…`), because the depots of 1936 already held the old fixed numbers.
- **The purge** (tab `SOV_paranoia_system`): six stages, by focus from progress 50 or by themselves at 100, never before the real date. The old vanilla paranoia system is gone. Only its window, the variable `SOV_paranoia` (now suspicion) and a few helper effects are still used, so do not rename them. Every second month the NKVD sends a list (`events_SOV_terror_gpt.txt`). A war with Germany ends the purge. Each NKVD list has its own price and reward (events 11 to 18, then plain ones), and the counters `SOV_lists_signed` and `SOV_lists_saved` decide the ending in `sov_terror.6`.
- **Two separate officer maluses, at the owner's request.** `SOV_barb_debuff_dynamic_modifier` ("Officer Corp Purged") is the original one from game start. The purge minigame must never write to its variables, and Barbarossa no longer adds it a second time. The minigame has its own spirit, `SOV_purged_army_modifier` ("Arrested Commanders", variables `SOV_purged_*`, steps in `SOV_pm_*`, 2.5% each, halved from 5% on 1 January 2027 at the owner's request). Focuses repair it with `SOV_recover_*`, and Military Reorganization removes the rest. Everything ticks in `SOV_monthly_tick` (`gpt_SOV_plan_purge_effects.txt`).
- **Windows:** `interface/gpt_SOV_plan_purge.gui` and `common/scripted_guis/gpt_SOV_plan_purge.txt` draw the Gosplan board and the NKVD file. The dial and the photos are the vanilla sprites. Pictures are in `gfx/interface/sov_plan_purge/`, also the spirit icons. The `.gui` and `gfx` files are outside the sparse checkout, so add them by hand when you commit.
- **Research:** every research bonus of the Stalin route on `main` is still in the tree, except for airframes. The owner wanted those changed to `plane_modules_tech`.
- Kursk and Bagration are decisions now. The Winter Offensive, Stalingrad and Uranus stay focuses.
- Yagoda, Yezhov and Beria no longer give construction speed. Those bonuses are in Gosplan, Shock Work, the Third Plan and the Defense Industry Commissariat.
- Diplomacy: trade with Germany (4 civilian factories, Germany gets 30,000 fuel) or the Molotov Line (forts on the new border).
- **The Party against the Red Army:** balance of power `SOV_command_balance` (`gpt_SOV_bop.txt`, `gpt_SOV_command_effects.txt`, `gpt_SOV_command_decisions.txt`). The Party side gives recruits and political power, the Army side planning speed and experience. It holds no attack or defence. The decision Call a Stavka Session runs six events in turn (`events_SOV_stavka_gpt.txt`).
- **Decisions** (`gpt_eastern_front_decisions.txt`): the twelve later offensives. Regional ones no longer exclude each other, but only one large operation runs at a time (flag `SOV_front_operation_running`). Kharkiv or Strategic Defense and Zhukov or Konev still exclude each other.
- Regional bonuses are state modifiers with `scope = SOV` (`dynamic_modifiers_SOV_war_gpt.txt`): 5% defence or attack and 10% supply for 90 to 150 days.
- Texts are in `sov_saga_l_english.yml`. The staged spirits are the Red Army, the air force, the plan and the defense industry. Cheaper tanks, guns and rifles use `add_equipment_bonus`, 5% each.
- The Stalin focuses (Great Commander to Father of the Nations) are the ones from `main` and do not exclude each other.
- Stalingrad ends the recovery penalty of 1941 and gives 10% attack on Soviet soil for 120 days. The terrain bonus, the speed and the experience moved to Uranus, at the owner's request. Uranus can no longer be skipped, or that bonus would be lost.
- A choice must be good on both sides. The owner calls everything else bait.
- **Dates carry the balance.** The army attacks 5% worse until Military Reorganization in spring 1942. Permanent attack for all troops is 5%, from Lessons of War in January 1943. The Guards give the infantry 5% more, and tanks get 5% after Kursk. The winter and Uranus bonuses only work on Soviet soil.
- The Great Patriotic War (`SOV_desperate_measures`) gives 10% defence on Soviet soil for 200 days.
- **They fight the whole Axis, not only Germany** (section 3).
- The three fort lines are part of the choice of 1941: Leningrad brings the sea fortresses, Smolensk the lines around Moscow, Kyiv the Stalin Line.
- Baltic, Karelia and Bessarabia still change hands through the German focus `GER_mol_rib_pact`.
- `SOV_is_left_opposition`, `SOV_is_right_opposition` and `SOV_is_exiles` are always false. Mexican events and one news event still ask for them.

**Losing Moscow in 1941** (at the owner's request)
- `sov_red_guards.1` raises 150 rifle and 12 tank divisions of Red Guards (40 width) around Stalingrad.
- `sov_red_guards.2` raises 26 trained rifle divisions in Gorki, copied from Hearts of Oak.
- The focus Winter Offensive then gives the 120-day spirit `SOV_zhukov_counteroffensive` (+25% attack, on Soviet soil only) instead of its usual one, and shows super event card 35.

**Super events**
- Card 30, D-Day. Shown by the landing check in `on_actions_GER_gpt.txt` when the Allies take a coastal state from the Axis, not by the focus Operation Overlord. Text and music from KaiserreduX (the Entente enters the war), film from the public domain newsreel "D-Day!" (1944).
- Card 35, Winter Offensive after losing Moscow. It plays `sacred_war.wav`.
- Card 36, Operation Uranus, with 30 seconds of Prokofiev's "The Battle on the Ice" (`battle_on_the_ice.wav`). Both films are cut from public domain Soviet documentaries.
- Card 37, Operation Suvorov. Art, quote and music from TNO Requiem.
- Cards 41, 43, 44 and 45, Japan's conquests: the Philippines, the Pacific islands, Australia and India. Shown by the Japanese focuses that give the Allies and the USA their loss spirits. Cards 41 and 44 play the Warship March (Gunkan Koshinkyoku) by the Imperial Japanese Navy Band, 1941. Cards 43 and 45 play the 1913 recording by Fumiko Nosho. Both recordings are public domain, from Wikimedia Commons. Photos are public domain, from Wikimedia Commons.
- Card 46, the Soviet Union falls to Germany. Shown by the breakup event `sov_cap_tzar.133`. It plays `sound/haus_in_neu_berlin.wav`, the Wolfenstein song "House of the Rising Sun" by Wilbert Eckart & Volksmusik Stars. The song is under copyright and is not in the repository, so the card is silent until the owner adds the file.

**West Russian Revolutionary Front** (`focus_SOV_post_cap_gpt.txt`)
- The tree loads only after the breakup event `sov_cap_tzar.133`. The Soviet part is TNO's First West Russian War, 7 focuses of 7 days.
- A deliberate boss for Germany that may attack as soon as it is armed: 500 infantry and 40 tank divisions, 10,000 jets, all top tier, and reserves of about 30% of what the army carries.
- Keep the time from the breakup to a full Front under 120 days.
- The last focus, Operation Suvorov, declares the war and sets `gpt_operation_suvorov`.

### Ideas, not approved

- Germany: the General Staff against Hitler's headquarters, a daily situation conference.

## 9. Open questions for the owner

- Should the USA lose its nuclear focuses, as Japan did?
- Is No Asia too hard on the USA? Should the "No asia" start keep the USA in the game?
- Has the crash on campaign start been confirmed as fixed? On 22 December the game loaded to day 1 without mod errors, but the owner's PC was short of memory and disk space, which may also cause crashes.
- Should the monthly growth from the French factories (`GER_france_taken`) have a limit? It is open to every route now, not only Schacht.
- Stalin as field marshal has attack 14 in `SOV_great_commander`, as on `main`. Is that a typo for 4?
- North Africa still gives 5% attack and defence in the areas Germany chooses. Should it follow the 2.5% of the East?
- Do Mexico and the reworked Britain fit the balance targets in section 3?
- The commits merged on 27 December change plane, tank and marine commando statistics, against the rule in section 2. Keep them and change the rule, or take them back?
- About 45 events are called but do not exist, mostly news pop-ups. They are harmless. Restore or remove them?
