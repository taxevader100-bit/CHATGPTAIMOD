# CHATGPTAICLUBMOD — Handover & Design Philosophy

Read this first in every new session. It records the rules the owner has set for this mod and the current state of the work, so the next session can continue without re-asking.

## 1. What this mod is

- A **historical multiplayer** HOI4 mod for game version **1.20**, built on top of **TZARMOD** (legacy workshop item `3644158643`).
- Goal: a fun, balanced multiplayer campaign that still plays like a recognizable WW2. Keep the broad sides and flow of the war; favor meaningful choices and enjoyable rewards over strict historical detail.
- Paths:
  - Mod: `C:/Users/Jim Jacobe/Documents/Paradox Interactive/Hearts of Iron IV/mod/chatgptaiclubmod`
  - Descriptor: `.../mod/chatgptaiclubmod.mod`
  - Vanilla: `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV`
  - Legacy TZARMOD: `C:/Program Files (x86)/Steam/steamapps/workshop/content/394360/3644158643`

## 2. Design philosophy (the owner's standing rules)

### Keep the shape of WW2, not every historical detail
- No country may **leave its faction, switch factions, join the enemy, or create a new faction** through content. Romania stays in the Axis; Japan's alliances follow history.
- No **war goals, declarations of war, puppeting, annexation or land transfers** against historical allies. Romania gets none of these at all.
- No bonuses targeted **against Axis allies** (e.g. no attack bonus vs Germany, Hungary or Bulgaria for Romania).
- Repurpose ahistorical branches by default, preserving meaningful choices. Remove branches when the owner explicitly wants them gone, as with the Philippines' non-democratic routes.

### Balance rules
- **Every buff or nerf that is added must be at least 5% (0.05)** in magnitude. Do not add 1–3% bonuses. Fixed amounts such as factories, manpower points or recruitable-population points may stay at vanilla values.
- **No trade-offs or downsides on choices.** Each option in a fork must be a pure positive with a different flavour, unless the owner explicitly asks for a downside (example the owner asked for: Japan's Soviet war gives −5% arms factory construction).
- Prefer **real factories over percentage buffs** for economy trees. Spread them across both sides of a fork; agriculture/civilian sides get more in total, industrial sides get more military factories than civilian ones.
- **Shortening a tree means lowering completion time only.** Never remove focuses to shorten it.
- Penalties caused by conquest focuses (e.g. Japan taking the Philippines or Pacific) are **permanent ideas** on the victims, not timed ones.

### Things that do NOT exist in this mod (never add them)
- **No spies, intelligence agencies, operatives or intel-based focuses or effects.** Spy-themed focuses were reworked into other rewards.
- **No changes to equipment**: no stat changes, equipment definitions or starting stockpiles.

### Content that must not be changed (Japan)
- The Kwantung Army Growing Impatient mission was removed (its activation in Japan's history and in the Kodoha focus, and the event options that lengthened or shortened it). Its reward, the Surprise Invasion spirit for 245 days (+12.5% army attack, organization regain and morale, +30% planning speed, +20% max planning, +5% recon, +5% mobilization speed) plus +5% war support, now comes from Reinforce the Beijing Garrison (Marco Polo Bridge Incident) and from the Declare War on China decision.
- Settle the China War sets compliance to 100% in every Japan-controlled Chinese core state (owned by Japan or China, excluding Japanese cores), after the optional annexation; previously it only raised it to 15% and only if China was gone or capitulated.
- The Marco Polo Bridge Incident debuff (`JAP_intervene_in_china_1`–`_5`) is 10 percentage points weaker at every tier: attack against China −40/−30/−20/−10/0% (was −50/−40/−30/−20/−10%), defense −15/−10/−5/0/0% (was −25/−20/−15/−10/−5%).
- Restructuring the Industrial Conglomerates (timed spirit that blocks three later economy focuses while active) lasts 180 days instead of 360.
- Form the Central Economic Council gives its spirit permanently (was 365 days): +10% factory output (was +5% construction speed) and −5% consumer goods.
- Japan can declare war on China at any time: the decision Declare War on China (`common/decisions/tz_japan_china_war_decisions.txt`, category `tz_JAP_china_war_category`, free, human-only since the AI weight is 0) declares an annex war and brings a subject Manchukuo in. Reinforce the Beijing Garrison no longer waits for 1 May 1937.
- China war chain: `JAP_revisit_the_thirteen_demands`, `JAP_reinforce_the_beijing_garrison`, `JAP_strategic_offensives`, `JAP_reorganized_national_government`, `JAP_develop_the_chinese_resources`, `JAP_mongol_autonomous_state`.
- The free Zero from `JAP_develop_new_fighters`.

### Working rules for the assistant
- **Do not launch HOI4.** The owner tests in game; the assistant uses static checks only (parsing, reference audits, graph and layout checks).
- Report which checks were run after every change.
- Before editing, read the vanilla 1.20 version of the content you are porting. Copy only what this mod actually loads; anything the mod removed or replaced must be rebuilt or cut out.

## 3. How the mod loads files (important for every change)

`chatgptaiclubmod.mod` **replaces** these folders, so vanilla content in them does NOT load:
`national_focus, events, history/*, units, units/equipment, ai_strategy, ai_strategy_plans, scripted_effects, scripted_triggers, scripted_localisation, dynamic_modifiers, technologies (+tags, sharing), decisions (+categories), characters, ideas, military_industrial_organization, state_category, difficulty_settings, peace_conference, gfx/loadingscreens, map/strategicregions`.

These are **not** replaced: vanilla loads, and a mod file with the same relative path shadows the vanilla one:
`on_actions, scripted_guis, interface, country_leader, modifiers, buildings, localisation`.

Consequences:
- Any vanilla focus, event or decision that is ported must have **every** referenced idea, effect, trigger, character, trait, decision, event and dynamic modifier present in the mod.
- `common/country_leader/00_traits.txt` in the mod shadows vanilla's file. Vanilla traits needed by ported content must be copied (see `tz_restored_vanilla_traits.txt`).
- A vanilla `on_actions` or `scripted_guis` file can be overridden by a mod file with the same name. `common/on_actions/17_ttbe_on_actions.txt` is such an override (a cleaned copy).
- Never leave an **empty shadow file**. That is what silently broke Romania's diplomacy GUI.

## 4. Current state (end of this session)

### Japan (`common/national_focus/japan.txt`, 165 focuses)
- Monarchist and historical routes balanced. The full vanilla Greater East Asia (SEA) economy is restored, plus a colonial rework.
- After Nanshin-ron, Japan can develop either Bangkok (2 civilian factories, 1 military) or Khorat (1 civilian factory, 2 military) if it owns and controls the chosen state. Neither focus requires an independent Siam.
- Pacific conquest focuses: `TZ_JAP_sever_the_manila_line`, `TZ_JAP_break_the_pacific_chain`, `TZ_JAP_take_the_papuan_anchorages`, `TZ_JAP_cut_the_australian_lifeline`, `TZ_JAP_capture_the_delhi_depots`. They give permanent penalties to the USA (`The_loss_of_the_Philippines/Pacific/Papua`) and to the Western Allies via `TZ_JAP_is_opposing_allied_country` (`common/scripted_triggers/tz_vanilla_focus_triggers.txt`).
- Break the Pacific Chain gives the USA The Loss of the Pacific with −5% factory output and +2.5% consumer goods instead of −10% dockyard output (naval coordination −8% and war support −5% unchanged; `common/ideas/usa.txt`).
- Cut the Australian Lifeline gives the opposing Allies −7.5% factory output instead of −7.5% dockyard output. Its −5% war support penalty is unchanged.
- `JAP_attack_SOV` is restored. Its `TZ_JAP_northern_offensive` idea gives +5% army attack and −5% arms factory construction (the requested downside). It also unlocks the Siberian resource decisions (North Sakhalin, Tunguska, Irkutsk).
- Strike the Southern Road automatically declares war on the Allies from January 1, 1941 on the fascist route, or June 1, 1941 on the monarchist route. Fascist Japan's opening Tora! Tora! Tora! spirit lasts 225 days and gives +5% army attack, +55% sortie efficiency, and +17% naval strike attack. The monarchist opening spirit uses the original TZARMOD values for 180 days. The repeat operation waits for the opening spirit to expire and then grants the original buff for 180 days if the southern war continues.
- The late fascist focuses (Senjinkun, Greater East Asia Co-Prosperity Sphere, and the Tōjō / Yamamoto / Emperor premierships) require only Imperial Rule Assistance Association and no longer accept Empower the Emperor. The premierships require a fascist government. Tōjō gives +5% factory output while in office.
- National Defense State grants Total Mobilization after Reinforce the Beijing Garrison, without requiring a war against a major.
- Integrate the Kenkokukai gives +5% army attack against any opponent instead of bonus attack against the USSR. Its Soviet-specific defense bonus is unchanged.
- Choosing the monarchist route hides the fascist political branch regardless of obsolete-branch visibility settings. The shared China, southern, and economic routes remain accessible.
- National Spiritual Mobilization Movement no longer has The Showa Restoration (monarchist) as a prerequisite; it follows Imperial Headquarters Liaison Conference or Konoe's First Cabinet only.
- Establish the Gunbatsu, the second monarchist focus, upgrades Militarism with +27.5% civilian factory construction (was +15%), +20% building slots, +10% production efficiency growth, and +5% production efficiency cap. Empower the Emperor keeps its leader changes but no longer upgrades Militarism.
- Coordinate the Kwantung Army retains the +5% stability reward and adds +5% planning speed to the Imperial Army instead of retiring generals. A Worthy Successor of Meiji gives the emperor a trait with +5% construction speed.
- 23 vanilla military focuses restored. Advisor unlocks were turned into permanent buffs.
- Adopt New Assault Doctrine gives +10% infantry attack (up from +5%); The Ultimate Tank gives +15% tank attack (up from +10%).
- Adopt New Air Doctrine accepts either Sturdy Aircraft or Long Operational Range and still requires war with a major.
- Rethink Armor Doctrine and The Ultimate Tank grant Germany’s exact tank chassis and gun research bonuses, including ahead-of-time reductions. The generic research bonuses on the two modernization forks were removed.
- The carrier, balanced, and battleship naval routes give fleet-wide bonuses instead of random admiral traits: +10% detection, +5% detection and +5% organization, or +10% organization, respectively.
- Puppet leaders for Burma and Azad Hind restored (`common/characters/tz_sea_puppet_characters.txt`). Japan's Philippine occupation decision improves local compliance without changing Philippine allegiance.
- The Sakurakai focus icon, state 979 (removed) and Hirota's trait were fixed.
- Both Japanese political openings unlock Last Stand. The fascist path adds +5% army organization at the Kōdōha purge and +5% planning speed and army defense at Imperial Rule Assistance Association.
- Continue Takahashi Korekiyo's Policies gives 7 civilian factories and +10% civilian factory construction speed. The mutually exclusive armament focus still gives 10 military factories.

### Siam and the Philippines
- Siam starts with four core states and a 142-focus tree. Only the fascist (Phibun) political route remains: the civilian wing, monarchist, democratic and Seri Thai branches were removed, and AI plans, startup flags and history were updated to match. Khana Ratsadon coup missions now give only the wing-unrest spirit instead of starting a civil war. Its only faction entry is the Siam–Japan Alliance under Phibun from 1941. Either main economy path grants 7 factories plus 4 shared civilian factories, before optional Japanese aid.
- Siam's land-army branch was condensed from 18 to 10 focuses with every reward kept: Specialized Warfare includes Night-Time Training and Steel Arteries; Artillery Reigns Supreme includes Thunder at the Gates and Steel Arteries; Unconventional Tank Construction includes Jungle Armor, Mountain Tanks and Tankettes; Conventional Tank Construction includes Reverse-Engineer Allied Tanks and Tankettes; Yield the Air War includes Camouflage.
- Siam's and the Philippines' starting divisions are fully experienced (`start_experience_factor = 1.0`).
- Siam starts with 8 civilian and 3 military factories (Siam 7/2, Khorat 1 civilian, Lanna 1 military; was 5/1). Industrialization Drive and Siam Cement Group give 2 civilian factories and Domestic Arms Industry and Royal Thai Ordnance Factory give 2 military factories (+2/+2 over before).
- Indochina decisions (`common/decisions/tz_siam_indochina_decisions.txt`, category `tz_SIA_indochina_category`, events `events/tz_siam_indochina.txt`):
  - Request Indochina from Japan (50 PP, 60-day cooldown) is visible while Japan owns any of Laos (670), Annam (671), Indochina (286) or Cambodia (741). Japan's event transfers and cores those states for Siam; the AI always accepts if it shares a faction with Siam. On a refusal, Siam can take a wargoal for the four states.
  - Integrate Indochina cores all four once Siam owns and controls them.
  - Proclaim the Great Thai Empire (vanilla's Siam formable name, cosmetic tag `SIA_great_thai_empire`, colour added to the mod's `common/countries/cosmetic.txt`) needs the four states owned, controlled and cored and no war. It gives +10% stability, +5% war support, 150 PP and the Great Thai Empire spirit (+5% stability, +10% political power, +5% factory output, +5% core defense; `common/ideas/tz_siam_indochina_ideas.txt`).
- Every Siam and Philippines focus takes at most 35 days (cost 5).
- Siam (114 focuses) and the Philippines (102 focuses) have no air or naval focuses. The air, navy, Pacific-expansion and naval-base branches were removed; economy focuses that gave navy experience now give army experience. Each has a land-army expansion; Siam's has a mutually exclusive choice between **tanks** and **special forces**:
  - Siam: Royal Thai Armored Corps (+5% armor attack/defense, armor mastery; the two existing tank-construction focuses follow it; Armored Spearhead raises it to +10% and +5% armor speed; Lopburi Tank Crew School) or Thahan Phran (special forces +10% cap, +5% attack/defense, −10% training time, extra special forces doctrine tree; Jungle and Hill Rangers, Royal Thai Marine Corps, Ranger Regiments raise it to +20% cap and +10% attack/defense; Commando School). Shared: Modernize the Infantry, Military Service Act, Jungle Logistics (−10% supply consumption), Reform the Officer Corps, Fortify the Frontiers, The Nation in Arms. Ideas in `common/ideas/tz_siam_military_ideas.txt`.
  - Philippines: **no military choice.** The tanks/rangers fork and the War Plan Orange/Beach Defense exclusivity were removed. Instead, 17 military focuses each add a general army stat to the `tz_PHI_armed_forces` dynamic modifier ("Armed Forces of the Philippines", `common/dynamic_modifiers/tz_philippines_dynamic_modifiers.txt`, variables `tz_PHI_af_<modifier>`, created by `tz_PHI_af_ensure` in `common/scripted_effects/tz_philippines.txt`). Values follow vanilla's Philippine Army dynamic modifier and vanilla focus sizes, slightly increased: War Plan Orange max entrenchment +3 (vanilla +2); Beach Defense Strategy entrenchment speed +25%; Coastal Artillery, Commonwealth Artillery, Small Arms and Artillery Requisition and Alamo Scouts +3% division attack each (+12%); Defense Self-Reliance, Battle-Ready Divisions and Jungle Warfare School +3% division defense each (+9%); Philippine Scouts −12% training time and −12% heat attrition (vanilla −10%); Field Maneuvers in Luzon +25% army experience gain (vanilla +20%); Battalion Combat Teams +12% max planning (vanilla +10%); Combined Arms Command +12% command power gain (vanilla +10%); Marine Corps and Commonwealth Staff College +5% and Esprit de Corps +8% organization (+18%, vanilla +15%); Trucks and Transport Requisition +3% recovery rate. The tech bonuses for specific equipment, armor and special-forces items they replaced were removed. The Army of the Philippines spirit gives +5% organization and +5% attack (was infantry attack). Also kept: Reserve Officers' Training Corps, Provincial Reserve Divisions, Jungle Logistics, The Defense of Luzon, Defend Every Island and USAFFE Reinforcements. The descriptions of the changed focuses use internet slang ("based", "cope", "gigachad") as the owner requested. The pre-change file is at `%TEMP%/tz_removed_duplicates/philippines_before_general_military.txt`.
  - The Philippine air chief Edwin Andrews now unlocks with the National Defense Act; Thomas Hart is visible after Appoint MacArthur. Siam's army-to-navy funding decision is disabled.
- The Philippines starts as a US Commonwealth in seven home states and Puerto Rico. Only democratic politics and the shared economy and military branches remain. The defense and exile branches share wartime rewards and lead into liberation.
- Puerto Rico (686) has 4,000,000 population (was 1,543,913) and is a city (9 building slots, was rural with 3).
- When the Philippines goes to war with Japan, its home factories and dockyards evacuate to Puerto Rico. During capitulation it gains +10,000 weekly manpower until liberation. The first exile focus can be started immediately after capitulation and grants 400,000 manpower once.
- Human Japan can annex AI Siam and human USA can annex the AI Philippines through decisions. Both transfer troops and set compliance in the annexed cores; neither is available against a human player.
- Australia and New Zealand receive their original Papua home-defense spirit when they go to war with Japan and lose it when Japan or its subjects fully control both Papua objectives.

### Romania (`common/national_focus/romania.txt`, 145 focuses)
- All war goals, faction creation/leaving, puppets, land transfers and the Balkan union are removed or repurposed. Missions point at Romanian states.
- **Hold the Line** (`ROM_the_turn_of_the_tide`): not mutually exclusive with `ROM_envelop_the_black_sea`. Available from **1 Jan 1942 while the USSR controls Kharkiv** (state 221).
- Economy factories (real buildings, each with its own building slot):
  - Left (agricultural): 8 civilian + 1 military.
  - Right (industrial): Reșița 3 civilian + 4 military, or Cugir 1 civilian + 6 military.
  - Shared: tariffs +1 civilian, foreign investment +1 civilian, Hunedoara +1 military.
- Encourage Local Development: `ROM_local_development_idea` is now **permanent** (was 720 days), nerfed to −10% train cost, −5% motorized cost, +10% factory efficiency growth, +5% max factory efficiency; its −20% political power penalty was removed (no-downside rule).
- Divert to the Army (`ROM_divert_to_the_army`): no war requirement; can be completed in peace or war.
- Political paths: **monarchist (Carol II) gives more general stats** (political power, stability, war support) and is left unchanged; **fascist (Iron Guard) gives better economy plus extra military buffs**: Demand a Referendum +2 civilian factories; Restoration of Order +5% army organization; Sideline Codreanu +2 military factories, +5% factory output, +5% army attack; Codreanu Ascendant +2 military factories, +5% factory output, +5% conscription.
- The Bucharest Security Convention (`ROM_the_bucharest_security_convention`) is Romania-only. It no longer sends an event or spirit to faction members, its spirits (`ROM_bucharest_pact_spirit`, `_2`, `_3`) can only be held by Romania, and the spirit is renamed "Bucharest Security Convention".
- Army specialization is a choice between **armored forces** (`ROM_look_to_the_past`: Armored Forces Doctrine +5% armor attack/defense, upgraded to +10% by Armored Division Maneuvers, plus armor mastery and medium-tank research) and **special forces** (`ROM_learn_from_the_past`). Recall Constantin Prezan is now unlocked by Funding for the Academies, so both specializations keep it. Marines +5%, urban infantry +5% (`common/technologies/tz_romania_techs.txt`).
- **International cooperation decisions**: the partner actions (labour contracts, industrial exports, border infrastructure, asset seizures, Czech, French and Polish deals, tax exemptions, royal visits, joint maneuvers, economic integration, trade treaties, Axis tank purchases and licences, investments) are restored in `common/decisions/tz_romania_cooperation_decisions.txt`. They had not loaded because the mod replaces `common/decisions`. Gates that pointed at focuses missing from this tree now use Balkan Industrialist (Czech), Encourage Foreign Investments (French) and The IAR 80 and IAR 81 (Polish). Not restored: faction invitations, guarantee demands, harvest sales, and seizing German or Italian assets. Hungary, Bulgaria and the USSR stay blocked, and Study Foreign Tank Designs no longer offers the USSR.
- The Palace Coup's mobilisation-speed bonus is now actually applied (`ROM_armed_forces` dynamic modifier).
- Regency council traits restored.

### Somalia Italiana (`SOM`)
- Playable fascist nation in the Axis (Germany's history adds it to the faction). It is an independent country, not an Italian puppet: the `set_autonomy` block was removed from Italy's history so Italy is not dragged into Somalia's wars. Name (Somalia Italiana), leader (Suleiman Abadi) and flag are unchanged. It starts owning and coring Italian Somaliland (559, capital), British Somaliland (269), Hararghe (835), Bale (836), Sidamo (837), Jubaland (844), Asir-Makkah (856) and Shewa (271, with Addis Ababa; 2 military + 1 civilian factory), all previously British. Eritrea (550) stays British. State 856's file used the name key `STATE_903` (shown as "Senj"); it now uses `STATE_856`. The British division in Berbera now starts in Sudan (province 2016). Focus rewards that used Eritrea now build in Hararghe and British Somaliland.
- The French Somaliland (Djibouti) mission was removed; Missioni del Corno only unlocks the British Somaliland mission.
- When Germany declares war on Poland, Somalia joins Germany's war (`on_declare_war` in `common/on_actions/tz_somalia_on_actions.txt`).
- No air bases: the starting air bases in Shewa, Somaliland and Hararghe were removed, and every state Somalia owns at game start gets `tz_SOM_no_air_bases` (−1000% air base construction speed; `common/dynamic_modifiers/tz_somalia_dynamic_modifiers.txt`, added in `on_startup`).
- The Somali–Kenyan border is sealed by giving the three Kenyan border states to neutral Sweden at game start: Nairobi (547), Észak-Alföld (343, display name of key `STATE_905`) and Nyanza-Rift Valley (339). Somalia has no military access through Sweden. Britain can take them back at any time with the decision Restore British Control of Kenya (25 PP, once; `common/decisions/tz_england_kenya_decisions.txt`, category `tz_ENG_kenya_category`), which reopens the border; the AI never takes it. The earlier impassable map adjacencies were removed.
- Six political advisors: Cabdullahi Ciise (silent workhorse), Giuseppe Daodice (fascist demagogue), Xaaji Maxamed Xuseen (popular figurehead), Ettore Bonomi (captain of industry), Cali Shire Warsame (war industrialist), Aldo Vercellesi (financial expert).
- Three army chiefs: Pietro Galliani (defensive), Faarax Cumar Xuseen (maneuver), Axmed Guure Samatar (offensive), all at the vanilla tier-2 trait level. Navy chiefs: Carlo Balsamo (commerce raiding), Cabdiraxmaan Nuur Badeed (maneuver). Air chiefs: Renzo Ferrante (ground support), Maxamuud Cali Shirwac (all weather). All tier 2. The British Somaliland mission only appears if Somalia loses that state. Leader Suleiman Abadi (`gfx/leaders/SOM/Portrait_Somalia_Suleiman_Abadi.dds`). Somali Rommel is a corps commander with Erwin Rommel's stats and traits, using Suleiman Abadi's portrait. Six more pregrinded starting generals: field marshal Guglielmo Nasi (skill 5, attack 5/defense 5/planning 4/logistics 4); corps commanders Carlo De Simone and Cabdullaahi Faarax Cali (skill 5, 5/4/3/3) and Pietro Gazzera, Maxamed Siciid Xirsi and Cumar Xaaji Aadan (skill 4, 4/4/3/3). All have Infantry Leader, Infantry Expert, Organizer, Skilled Staffer, Trickster, Expert Improviser, Desert Fox, Hill Fighter and Commando; Nasi also has Organisational Leader, Logistics Wizard, Thorough Planner, Inspirational Leader and Offensive Doctrine. Veteran starting army in `history/units/SOM_1936.txt`.
- High command: Ugaas Hersi Daud (+16% division attack/defense), Ruggero Tellini (+20% special forces attack/defense), Axmed Cali Warsame (−15% supply consumption), Dario Ferraris (+10% division attack/defense).
- Somalia is a special forces nation with no mechanized or rocket-artillery bonuses. Arditi del Corno spirit: +10/20/30% special forces cap, +5/10/15% special forces attack and defense, −10/15/20% special forces training time, and at tier 3 −15% special forces out-of-supply penalty. Its focuses also unlock an extra special forces doctrine tree (Arms Against Tyranny), give special forces doctrine discounts and mountaineer, marine and paratrooper research bonuses.
- 61-focus tree (`common/national_focus/somalia_italiana.txt`), all 21–35 days, with country-specific DLC icons. Focus, spirit, decision and trait names are in English. Industry gives 18 civilian and 16 military factories, each with its own slot, plus four focuses that each add 1 building slot to every core state, −100% factories sent to the overlord, up to +20% civilian and military factory construction, and +30% infrastructure construction. The military branch covers supply consumption (down to −20%), fort construction (up to +40%), division defense (up to +15% total) and the special forces branch, with army experience throughout.
- Nerf pass: political spirits, Dubat e Zaptié and army experience roughly halved; the Mogadiscio University focus now gives an industry research bonus instead of a research slot; starting divisions have 50% experience; Merca steel 4; the British Somalia switch gives +10% stability, +10% war support and 10,000 manpower. The owner-specified values were kept: the four high command advisors, 18/16 factories, −100% factories to overlord, +30% infrastructure, 4 starting research slots and the Abadi mission.
- The Horn Charter (second political focus) gives cores on the ten Ethiopian states. Missioni del Corno unlocks peaceful 30-day missions that transfer and core British Somaliland (269, treated as the "Italian Somaliland" Italy annexed in 1940) and French Somaliland (268).
- Starts with 5 factories: 3 civilian (2 in Italian Somaliland, 1 in Hararghe) and 2 military (1 each in Italian Somaliland and Sidamo).
- Starts with 4 research slots. The mission The Legacy of the House of Abadi (30 days, 50 PP) gives +15% research speed and one more research slot.
- For 120 days after Italy enters its first war, a daily hidden event (`events/TZ_Somalia.txt`, started from `common/on_actions/tz_somalia_on_actions.txt`) sends every Italian division in Eritrea, the Somalilands and Ethiopia back to Italy's capital.
- While capitulated, Somalia can take a one-time decision to leave Italy and the Axis, make peace, become British Somalia (cosmetic tag), join Britain's faction and its wars.
- Files: `common/characters/SOM.txt`, `common/country_leader/tz_somalia_traits.txt`, `common/ideas/tz_somalia_ideas.txt`, `common/scripted_effects/tz_somalia_effects.txt`, `common/decisions/tz_somalia_decisions.txt`, `common/decisions/categories/tz_somalia_categories.txt`, `localisation/replace/tz_somalia_l_english.yml`, `gfx/flags/SOM_*`.

### Brazil (`BRA`)
- Playable Brazil using the **vanilla 1.20 Trial of Allegiance focus tree** (historical and democratic paths only, see below; otherwise changed only as listed below) with its shared South American military branch, ideas, characters, decisions, events, balance of power, MIOs and AI plans. Owns and cores states 495–505 (previously the `SWE` filler country) and keeps their factories (18 civilian, 3 military, 2 dockyards). Capital Rio de Janeiro (500).
- Ported from vanilla because the mod replaces these folders: `common/national_focus/brazil.txt` and `toa_shared_military_branch.txt`, `common/ideas/brazil.txt`, `common/characters/BRA.txt`, `common/decisions/BRA.txt` and its category file, `events/TOA_Brazil.txt`, `common/scripted_localisation/TOA_Brazil_scripted_loc.txt`, `common/dynamic_modifiers/toa_dynamic_modifiers.txt`, `common/military_industrial_organization/organizations/BRA_organization.txt`, `common/ai_strategy(_plans)/BRA*`. Missing dependencies were copied into `common/scripted_effects/tz_brazil_vanilla_effects.txt` (10 effects), `common/ideas/tz_brazil_vanilla_ideas.txt` (20 ideas, incl. Portuguese and shared-branch ideas), `common/country_leader/tz_brazil_traits.txt` (32 Brazilian leader/advisor traits that the mod's `00_traits.txt` shadows) and `events/tz_brazil_south_american_events.txt` (6 South American events).
- History: vanilla `BRA - Brazil.txt` (Trial of Allegiance start: provisional government, balance of power, state development, cangaço) with the mod's 8 fully experienced divisions (`history/units/tz_BRA_1936.txt`), naval OOBs copied to `tz_BRA_1936_naval*.txt`, air OOB lines removed (no Brazilian air OOB in the mod) and technologies the mod does not have removed.
- Map fixes: vanilla Brazil, Chile and Argentina states that are empty in this mod were remapped everywhere the tree, decisions, events and history refer to them: 935/936 → 498, 937 → 497, 938 → 496, 942 and 961–968 → 495, 951/952 → 506, 953 → 512, 959/960 → 508.
- Other fixes: techs this mod lacks (`amphibious_drive`, `degaussing`, `early_ship_hull_carrier`) were replaced in the shared branch; `fighter_equipment_1` became `small_plane_airframe_1`; Swedish MIO tooltips and MIO size grants (Sweden is the filler country here) were removed. The vanilla ToA on-actions stay disabled as before (`common/on_actions/10_toa_on_actions.txt` is an empty shadow).
- Every Brazil focus and every shared military branch focus costs 5 (35 days). 25 tree focuses and 27 shared focuses were cut from 70 days.
- Shared military branch shortened (59 focuses left; removed blocks in `%TEMP%/tz_removed_duplicates/brazil_nonhistorical/removed_shared_focuses.txt`):
  - Air: the airframe choice (Flying Fortress, Tactical, Nimble), the four mission focuses and the two air modifier boosts are gone. Air Doctrine now follows Establish Aircraft Industry.
  - Navy: Re-escalate the Naval Arms Race, Purchase Cruisers and Dreadnoughts, Minelaying, Degaussing, Cruiser Submarines, Midget Submarines, Aircraft Carriers and Carrier Conversion are gone. Blue Water/Coastal Fleet follow Naval Foreign Advisors or Purchase Destroyers and Submarines; Escort/Raiding Fleet follow either fleet; Naval Invasion follows either of those.
- Marine buffs on the naval tree, added to the Brazilian Navy dynamic modifier (`BRA_navy_modifier`, new variables `JUNO_navy_marine_attack/defence/org_factor`): marine attack +5% (Navy, Purchase Destroyers and Submarines, Enlarge Naval Facilities, Merchant Marine) and +10% (Naval Invasion); marine defense +5% (Naval Foreign Advisors, Blue Water Fleet, Coastal Fleet, Expand Repair Yards, Fortification Effort); marine organization +5% (Naval Academy, Escort Fleet, Raiding Fleet); +24 h marine supply grace (Construct Naval Bases). Tooltip text is in `localisation/replace/tz_brazil_military_l_english.yml`.
- Extra army buffs, added to the Brazilian Army dynamic modifier: organization +3% (Army, Foreign Advisors); defense +3% (Military Facilities, Army Professionalism, Conscription) and +2% (Regular Infantry); attack +3% (Army Academy, Jungle Warfare Training) and +2% (Motorized, Artillery).
- **Historical path (plus the democratic path, see below):** Tribunal de Segurança Nacional → Ensure Continued Military Support → Cohen Plan → Estado Novo and its follow-ups, the Industrial branch and Cooperation in the Americas (Allied path), plus the shared military branch. Removed: the communist, monarchist, Integralist/Estado Moderno and Domination of the Americas branches, and Uruguay Ultimatum. Removed focus blocks and the pre-pruning file are in `%TEMP%/tz_removed_duplicates/brazil_nonhistorical/`. Every remaining `has_completed_focus` check on a removed focus (decisions, characters, events, ideas, AI, scripted loc) is now `always = no`; the 1939 start no longer completes Work with the Integralists. The alternate AI plan was moved out; the historical plan is always enabled (the `BRA_AI_BEHAVIOR` game rule does not exist in this mod).
- The shared military branch's focus names and descriptions come from vanilla scripted localisation (`[SMB_army_key]` etc.), which the mod does not load; 117 `defined_text` entries were ported to `common/scripted_localisation/tz_brazil_vanilla_scripted_loc.txt`.
- Brazil is always named "Brazil": the democratic, fascist, communist and neutral country names in both `localisation/countries_l_english.yml` and `localisation/english/countries_l_english.yml` were changed from "Second Brazilian Republic" and the other variants. The cosmetic-tag change is gone because United States of South America was removed.
- Focus fixes: the tree no longer requires the Trial of Allegiance DLC to load. Disrupt Operation Bolivar no longer requires an intelligence agency. No Fascism in South America, No Communism in South America and United States of South America were removed: they need other South American countries, which this mod doesn't have (saved in `brazil_nonhistorical/removed_unreachable_focuses.txt`). 59 focuses remain.
- Load-error fixes: blocks that scope to countries absent from this mod (ARG, CHL, URG, PAR, SOU) were removed from the events, ideas and dynamic modifiers. The naval arms race spirit is not added, since its rivals don't exist. Vargas uses `conservatism` (the mod has no `populism`). The operative (spy) traits were dropped. `offensive_doctrine` moved to `common/unit_leader/tz_brazil_unit_traits.txt`. Brazilian ship variants were fitted to the mod's hull slots, and the naval OOB's "Minas Geras Class" typo was fixed.
- The earlier custom Brazil tree was removed (moved to `%TEMP%/tz_removed_duplicates/custom_brazil`).
- **Starts in the Allies** (`add_to_faction = BRA` in Britain's history).
- **Democratic path restored:** the 22 vanilla democratic focuses (End the State of Emergency → The International Crisis, which also leads into the diplomatic branch), mutually exclusive with Tribunal de Segurança Nacional, all 35 days. The `has_completed_focus` checks on them in decisions, characters, events and the shared branch were restored from vanilla. 81 focuses in total.
- **Party names:** democratic starts as "Governo Constitucional" (`tz_BRA_constitutional_government`, Vargas's constitutional government); End the State of Emergency renames it to UDB (União Democrática Brasileira). Neutrality uses the default "Estado Novo" (the vanilla "Military" override was removed), fascism AIB and communism PCB. Every ideology's country name is "Brazil", so a change of ruling party never renames the country.
- **Diplomatic branch (Brazil in the Allied War Effort):** the focuses about relations with and partnership with the USA and neighbours were replaced by three either/or pairs. Each pair is +5% max planning (on the Brazilian Army spirit; +15% in total) or factories with their own slots (Allied War Industry and Expand the Arsenals 3 military + 2 civilian each, Industrial Mobilization 2 military + 2 civilian; 14 in total): Allied Staff Planning / Allied War Industry, Joint Operations Staff / Expand the Arsenals, Combined Command Doctrine / Industrial Mobilization. The root gives 100 PP and 25 army experience. Natal Naval Base no longer gives military access or opinion; Smoking Cobras and Senta a Pua need any faction instead of the USA's. Names in `localisation/replace/tz_brazil_military_l_english.yml`.

### Military staff and pregrinded generals (Brazil, Siam, Philippines)
- `common/characters/tz_minor_military_staff.txt`: advisors available from the start and recruited in each history file, all at the vanilla tier-2 trait level (cost 150).
  - Brazil: army chiefs Estevão Leitão de Carvalho (offensive) and Valentim Benício da Silva (defensive); navy chiefs Ary Parreiras (maneuver) and Henrique Boiteux (decisive battle); air chiefs Armando Trompowsky (reform) and Nero Moura (ground support); high command Newton Cavalcanti (infantry), Manoel Rabello (logistics), Valdomiro Castilho de Lima (regrouping), Osvaldo Cordeiro de Farias (artillery).
  - Siam: army chiefs Phraya Ritthi Akhaney (offensive) and Luang Katsongkhram (defensive); navy chiefs Phraya Rajawangsan (decisive battle) and Luang Sangwornyutthakit (maneuver); air chiefs Luang Athuet Thewadet (ground support) and Fuen Ronnaphakat (safety); high command Sarit Thanarat (infantry), Net Khemayothin (logistics), Thanom Kittikachorn (regrouping), Praphas Charusathien (entrenchment).
  - Philippines: army chiefs Paulino Santos (defensive; also a field marshal) and Rafael Jalandoni (offensive); navy chiefs Ramon Alcaraz (maneuver) and Santiago Nuval (reform); air chiefs Pedro Molina (ground support) and Cesar Basa (all weather); high command Mateo Capinpin (infantry), Guillermo Francisco (logistics), Fidel Segundo (regrouping) and Mariano Castañeda (entrenchment), who are also corps commanders.
- Pregrinded starting generals: Infantry Leader, Infantry Expert, Organizer, Skilled Staffer, Trickster and Expert Improviser plus terrain traits (Brazil: Jungle Rat, Swamp Fox, Ranger; Siam: Jungle Rat, Hill Fighter, Swamp Fox; Philippines: Jungle Rat, Hill Fighter, Naval Invader). Field marshals also get Organisational Leader, Logistics Wizard, Thorough Planner, Inspirational Leader and Offensive Doctrine. Personality traits were kept. Skills: field marshals 5 (attack 5/defense 5/planning 4/logistics 4); the two best corps commanders per country 5 (5/4/3/3); others 4 (4/4/3/3).
  - Brazil: field marshals Cândido Mariano, Olympio Falconière da Cunha and Floriano de Lima Brayner; corps commanders Mascarenhas de Morais and Zenóbio da Costa (best), Dutra, Góis Monteiro, Lott, Cristóvão de Castro, Fragoso, Álvaro de Castro, José Pessoa, Pereira de Oliveira, Eduardo Guedes, Milton de Freitas.
  - Siam: Phin Choonhavan was promoted to field marshal; corps commanders Tiang Sirikhan and Luang Haansongkhram (best), Songsuradet, Phibun, Chawengsaksongkhram, Mangkorn, Adul, Charun, Phichit, Jira.
  - Philippines: Paulino Santos (field marshal), Vicente Lim and Mateo Capinpin (best), Francisco, Segundo, Castañeda.
- `offensive_doctrine` (`common/unit_leader/tz_brazil_unit_traits.txt`) no longer references the undefined `defensive_doctrine`.

### Other systems
- Crash fix: the special-forces doctrines checked `rangers_tech`, which this mod does not load. The Rangers subdoctrines were removed and the grand-doctrine checks no longer reference it.
- The Soviet army's opening focus, Strengthen the Mobilization Plan, adds +5% army defense to the Red Army spirit.
- Coal and electricity no longer change factory output. Energy demand and coal-to-energy conversion are disabled in `sr_defines.lua`; powered and unpowered factories run at the same rates.
- Weather: 58 empty strategic-region weather blocks were filled from vanilla.

## 5. Mod-owned files created or used for ported content
- `common/scripted_effects/tz_vanilla_focus_effects.txt`
- `common/scripted_triggers/tz_vanilla_focus_triggers.txt`
- `common/scripted_localisation/tz_vanilla_focus_scripted_loc.txt`
- `common/dynamic_modifiers/tz_vanilla_focus_modifiers.txt`
- `common/decisions/tz_vanilla_focus_decisions.txt`
- `common/ideas/tz_japan_ideas.txt`
- `common/on_actions/17_ttbe_on_actions.txt`, `common/on_actions/tz_romania_dlc_on_actions.txt`
- `common/characters/tz_sea_puppet_characters.txt`
- `common/country_leader/tz_restored_vanilla_traits.txt`, `common/country_leader/tz_romanian_focus_traits.txt`
- `localisation/replace/chatgpt_ai_club_romania_l_english.yml` (and the Japan equivalents)
- Files removed during cleanup were moved, not deleted, to `%TEMP%/tz_removed_duplicates`.

## 6. Verification approach used (static only)
After every change:
1. Parse every edited file (balanced braces, valid syntax).
2. Reference audit against what the mod actually loads (honouring section 3): ideas, effects, triggers, characters, traits, techs, tech categories, decisions, events, dynamic modifiers and their variables, MIOs, state IDs, GFX icons, localisation.
3. Focus graph: prerequisites resolve, mutual exclusions are two-way, no overlapping positions.
4. Romania rules check: nothing reachable from its focuses, decisions or events declares war, makes war goals, changes faction, puppets, transfers land or targets Axis members.
5. Search for duplicate definitions in scripted effects, triggers, scripted localisation, characters and traits.

## 7. Known, deliberately untouched
- Some Japanese decisions require focuses that are not in the tree (state Shinto decisions, Return Manchuria, Test the Soviets). They stay hidden and cannot fire; leave them unless the owner wants those branches back.
- The Romanian Cristea/Munteanu advisor tooltip checks a flag nothing sets. It only affects which advisor the tooltip previews.

## 8. How to direct the next session
- State the country and the exact focus or system. Point out any rule from section 2 that the request bends (e.g. a downside you want).
- Ask for a static audit (section 6) after changes. HOI4 testing is done by the owner.
