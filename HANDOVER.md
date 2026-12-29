# Handover

Historical **multiplayer** mod for Hearts of Iron IV **1.20**. It should be fun, balanced, and still feel like WW2. Read sections 1 to 4 before changing anything. The rest is reference.

Focus counts, defines and the Britain, Germany and Soviet notes were last checked against the files on 27 December 2026. The factory table in section 3 was not measured again.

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

## 2. The owner's rules

**Balance**
- National choices have a downside, but the trade must still be **worth taking**. Military choices have no downside.
- Every percentage is at least 5%.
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
- Focus names are real phrases, not "Industrial Effort II". Descriptions are 30 to 55 words with one true story.
- Every focus and spirit has its own icon. Focus icons may come from the owner's workshop mods. Event pictures may not: use vanilla `GFX_report_event_*`.
- Show the real change to a spirit (`swap_ideas`, or `Modify <spirit> by` with variable tooltips), never a sentence that describes it.

**Tree style** (the USA tree is the model)
- Separate chapters with their own first focus and a `shortcut`. Short lines, no crossings, no overlaps.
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
| Soviet Union (81 focuses, one route; 4 civilian and 4 military more go to Mongolia) | 18 | 56 |
| Germany | 58 | 46 |

Outside references for army strength are HORST (`3516496049`), TFB (`2559317737`) and Hearts of Oak (`2566601386`) in the workshop folder.

## 4. Working setup

- GitHub: https://github.com/taxevader100-bit/CHATGPTAIMOD. The paths below are on the owner's PC. Anyone else clones the repository and uses their own mod folder.
- Repository: `AppData/Local/Temp/CHATGPTAIMOD`. It is in a Temp folder, so **push often** or move it.
- Branches: work on `main` and push only to `main`, unless the owner says otherwise. `italy-rework` is no longer updated. Push only when the owner asks.
- Local mod: `Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod`. Copy only changed files, after checking that the owner has not edited them there.
- The owner tests in the game. Map or history changes need a new campaign, and every player needs the same version.
- Other people push too, sometimes straight to `main`. Fetch before every push and merge their work. Never force push. Merge large branches in a separate git worktree.
- **UK rework** (by skrubway): **in `main` since 26 December, and it stays** (owner's decision, 27 December). It was reverted once on 22 December; do not revert it again. skrubway works in the branch `CHUDWAY-UK-BIO-MODDING` and merges it himself.

## 5. Where things are

Files follow the pattern `focus_<TAG>_gpt.txt`, `ideas_<TAG>_*`, `gpt_<TAG>_decisions.txt`, `events_<TAG>_saga_gpt.txt`, `localisation/english/replace/<tag>_saga_l_english.yml`.

| Nation | State |
|---|---|
| USA (210 focuses) | Done. Army, navy and air have no forks, at the owner's request. Do not add timed attack bonuses again. Cuba (315) belongs to the `SWE` placeholder until the focus `USA_remember_the_maine` creates `CUB` and gives a war goal. It needs a war already running, so an easy war cannot open the `has_war` focuses and laws early |
| Italy (190), Japan (199) | Done. Forks for army, navy, air, economy and strategy |
| Britain (87) | The rework by skrubway. Appeasement or containment, tanks or infantry, and three answers for the Empire. Also changed the British ideas and history file, and the start units of Albania, Denmark, the Netherlands and Yugoslavia. The containment units are in `history/units/ENG_containment_*`. His decisions and modifiers are in `skrubway_autismo.txt` and `skrubway_autism_modifers.txt`. Balance not reviewed yet |
| Croatia (112) | Done. Starts in Istria (852, all factories) and Zara (163), which return to Italy when Yugoslavia falls (`CRO_give_back_the_coast`). The economic tree can be finished there. Buildings, slots, ore and people then move home (`CRO_island_goes_home`), so any focus that builds in 852 must add its slots to `CRO_island_slots`. No fleet and no naval focuses, although it now has a coast. Some ids still say `island`. Focus factories were cut by a quarter on 23 December at the owner's request. On 27 December deviouslittleman removed the 15 focuses of the exile economy (the Harbour Office to the Quarry, the Legion's Arsenal and Gardens and Trade) and their three decisions. The owner approved this: do not bring them back. While in exile the spirit A State without Citizens costs 5% consumer goods, also at the owner's request |
| Canada (71) | Done. Medium or heavy tanks, volunteers or conscription, London or Washington. Factories were cut by a third on 22 December and raised by a quarter twice on 23 December, then cut by about 15%, all at the owner's request |
| Australia (151) | By deviouslittleman. Called the Australasian Confederation. Owns New Zealand's land, so **`NZL` does not exist at the start**: do not give it land, units or wars. Each conscription focus unlocks the next law |
| Brazil (81) | Starts as a USA colony, like Mexico and the Philippines. That level sends no factories to the USA and cannot be lowered |
| Mexico (279) | By deviouslittleman, from Kaiserreich. Starts as a USA colony. New files end in `_MEX_tree_gpt`. No civil war. Balance not reviewed yet |
| Czechoslovakia / Slovakia (55) | Tag `CZE`. Renamed by the cosmetic tag `CZE_SLO` when `GER_end_of_czechoslovakia` completes. Prewar spirits end then |
| Mongolia (270) | Done. See below |
| Germany (202) | Reworked on the branch `rework/german-soviet-trees`, on the vanilla layout. See section 8 |
| Soviet Union (81) | Reworked on the branch `rework/german-soviet-trees`. One Stalin path in nine chapters, see section 8. The opposition paths and the civil war are gone from the tree, the events, the effects and the spirits. Balance is estimated from the files, not tested in a game |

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
| Balance of power (USA, Italy, Japan, Croatia) | `common/bop/`. Seven ranges from -1 to 1 without gaps. Focuses and events call small, medium and middle push effects, never raw values |
| War Room (Japan) | **Generated by `tools/war_room.py`. Never edit `gpt_offensives` files by hand.** 8 points a month, 15 at most with focuses |
| Races and Slots | Replaced blackjack. One window with two tabs, opened from its decision category. Slots cost 25 political power every 30 days. Uma Musume races cost 50 every 60 days and pay 1 to 4 factories. The AI plays through two hidden decisions. The odds in `gpt_gaming_l_english.yml` must match `gpt_gaming_effects.txt` |
| Bottom of the Ninth (USA) | Baseball minigame, in the category Main Street and the White House, every 90 days. Win 100 political power, tie 40, loss 10 |
| Fleet stories | `gpt_navy` events, players only. Each country hears each story once |
| Endsieg (Germany) | 17 focuses for a losing Germany. Events in `events_GER_endsieg_gpt.txt` |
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
- An empty file with a vanilla name switches the vanilla file off, sometimes on purpose. `ger_inner_circle_inlay_window.txt` is no longer empty: it shows the German Inner Circle.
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
- Every screen needs a decision that opens it and a button that closes it, for humans only (`is_ai = no`).

## 7. Checks before saying it is done

1. Braces balance in every changed file.
2. Every focus, idea, event, effect, picture and text that is used exists, across the whole mod.
3. Every focus can be reached on every route. No overlaps.
4. Finished-tree totals fit section 3. Look for one focus that gives far more than its neighbours.
5. No stability rewards without a reason, nothing under 5%, no repeated icons.
6. Costs, limits, AI behaviour and closing buttons work in every decision and screen.

7. After the owner has run the game, read `Documents/Paradox Interactive/Hearts of Iron IV/logs/error.log`, and `crashes/` if it crashed. The game finds errors that searching the files does not.

## 8. Next: Germany and the Soviet Union

### Germany: what is there

- 202 focuses in nine chapters: army, air force, navy, economy, politics and the west, Inner Circle, Barbarossa, Endsieg, and the East after Operation Suvorov. All old ids were kept. Vanilla's Oppose Hitler paths, its colonies, China, Japan, Turkey and Yugoslavia branches and the paratroopers were left out.
- Texts are in `ger_tree_l_english.yml` and `ger_endsieg_l_english.yml`. Icons from the workshop mod Collapsing World are in `gfx/interface/goals/ger_saga` and `interface/gpt_GER_saga.gfx`.
- **Inner Circle** (files `*_GER_inner_circle_gpt.txt`): Führerprinzip opens it, up to three advisers sit in it, and they finish their own focuses by event. The day counts at the top of `events_GER_inner_circle_gpt.txt` must stay seven times the costs at the top of `focus_GER_gpt.txt`. Göring needs the Four Year Plan. Start values are in the German history file.
- The army, navy and air force each have one spirit that focuses raise in stages. The variables are called `GER_military_*`. None of them gives land attack or defence, on purpose.
- Barbarossa: the start, dates, wars and missions are unchanged. The spirit `GER_barbarossa` lost its supply, railway, reinforcement and dig-in parts, and the answers after the start give them back one by one. Do not add to it without taking something away.
- Shares the Axis branch (`AXIS_cum`) with other nations. Check them after any change.
- Two economic routes: the Four Year Plan or Schacht. On the Schacht route, `GER_france_taken` gives a spirit whose production efficiency cap grows 0.75% a month without a limit (`on_actions_GER_gpt.txt`).
- Seven decisions (`gpt_GER_ss_decisions.txt`) raise two veteran SS panzer divisions each, one decision every two months from October 1941 to October 1942, at the owner's request. They use the newest researched equipment. The focus `GER_Recruit_The_SS` is separate and gives two tank and 19 infantry divisions.
- The Atlantic Wall (`GER_atlantikwall`) covers only the Channel coast and Brittany in France, plus the Netherlands and Greece, at the owner's request.
- Barbarossa already gives timed spirits (`GER_barbarossa`, 160 days) and city missions. A War Room must replace or fit these, not stack on them.
- The last 5 focuses, at the right end of the tree, answer the West Russian Front (below). They stay hidden until the flag `gpt_operation_suvorov` is set, and are much weaker than the Front on purpose.

### Soviet Union: what is there

- 81 focuses, about 65 on one route: the plan, the arsenal, the Party, agitprop, the Red Army, the border, the war, the air force and the fleet. Icons are in `goals/sov_saga`, sprites in `interface/gpt_SOV_saga.gfx`, texts in `sov_saga_l_english.yml`.
- Forks: home engineers or foreign experts, civilian or arms plan, tanks or guns or rifles, heroes or the collective, three uses for the concrete, commissars or one commander, penal units or Guards, three ways to praise Stalin, ground attack or fighters, submarines or sailors ashore.
- **Dates carry the balance.** The army attacks 5% worse until Military Reorganization in spring 1942. The Winter Offensive (from 1 December 1941, 75 days) and Uranus (November 1942 to February 1943, 60 days) use `army_core_attack_factor`, so they win back Soviet land and stop at the border. Permanent attack comes from the Guards (+5% infantry, from July 1942) and from `SOV_operational_art_1_ns` and `_2_ns` (January and June 1943, +10% in the end). Do not move these earlier.
- Brothers and Sisters (`SOV_desperate_measures`) gives +10% defence on Soviet soil for 200 days. Nothing timed covers the summer of 1942 until Order 227, a decision that opens on 28 July 1942. That gap is on purpose.
- Bagration opens on 1 June 1944. It used to be 1 January 1945.
- Baltic, Karelia and Bessarabia still change hands through the German focus `GER_mol_rib_pact`. The Soviet focuses only build there.
- `SOV_is_left_opposition`, `SOV_is_right_opposition` and `SOV_is_exiles` are now always false. Mexican events and one news event still ask for them.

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

- Germany: the General Staff against Hitler's headquarters, a daily situation conference, the East region by region.
- Soviet Union: the Party against the Red Army, a Stavka session, defensive operations for 1941.

## 9. Open questions for the owner

- Should the USA lose its nuclear focuses, as Japan did?
- Is No Asia too hard on the USA? Should the "No asia" start keep the USA in the game?
- Has the crash on campaign start been confirmed as fixed? On 22 December the game loaded to day 1 without mod errors, but the owner's PC was short of memory and disk space, which may also cause crashes.
- Should the Schacht route's monthly growth have a limit?
- Do Mexico and the reworked Britain fit the balance targets in section 3?
- The commits merged on 27 December change plane, tank and marine commando statistics, against the rule in section 2. Keep them and change the rule, or take them back?
- About 45 events are called but do not exist, mostly news pop-ups. They are harmless. Restore or remove them?
