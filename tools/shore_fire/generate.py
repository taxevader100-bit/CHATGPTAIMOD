"""Generate the static HOI4 coastal lookup from this checkout, using Python 3."""
import argparse
from fortifications import fort_files, slots
import csv
import math
import re
import struct
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / 'common/scripted_effects/MFU_shore_map.txt'
LABELS = ROOT / 'common/scripted_localisation/MFU_shore_orders.txt'
TEMPLATES = Path(__file__).parent


def owners(folder):
    result = {}
    for path in sorted((ROOT / folder).glob('*.txt')):
        source = re.sub(r'#[^\n]*', '', path.read_text(encoding='utf-8-sig', errors='replace'))
        number = re.search(r'\bid\s*=\s*(\d+)', source)
        block = re.search(r'\bprovinces\s*=\s*\{([^}]*)\}', source)
        if number and block:
            for province in map(int, re.findall(r'\d+', block[1])):
                owner = int(number[1])
                assert result.setdefault(province, owner) == owner, (path, province)
    return result


def ship_layouts(coast):
    """Precompute non-overlapping broadside stations on the water bitmap."""
    # Only IDs and fixed coordinates are emitted. No in-game position search.
    bmp = (ROOT / 'map/provinces.bmp').read_bytes()
    offset, width, height = struct.unpack_from('<I4xii', bmp, 10)
    stride = (3 * width + 3) & ~3
    colors = {}
    with (ROOT / 'map/definition.csv').open(encoding='utf-8-sig', errors='replace') as source:
        for row in csv.reader(source, delimiter=';'):
            if len(row) >= 7 and row[4] == 'sea':
                colors[bytes(map(int, row[3:0:-1]))] = int(row[0])

    def water(x, y):
        if not 0 <= y < height:
            return None
        i = offset + int(y) * stride + (int(x % width) * 3)
        return colors.get(bmp[i:i+3])

    result = {}
    with (ROOT / 'map/unitstacks.txt').open(encoding='utf-8-sig') as source:
        for row in csv.reader(source, delimiter=';'):
            if len(row) < 7 or row[1] != '0' or not row[0].isdigit():
                continue
            w = int(row[0])
            if w not in coast:
                continue
            x, y = float(row[2]), float(row[4])
            scale = float(row[6])
            mx, my = -3.0 * scale, 3.75 * scale
            # Keep both animated hulls close to the fleet. Test a full
            # rotation at each candidate, allowing a single model on a
            # narrow inlet where two ships would collide.
            # A small island can lie entirely inside a ring. Score the
            # closest land pixel in the turning circle, including islets.
            span = math.ceil(28*scale) + 1
            coast_pixels = [(i+.5-x, j+.5-y)
                            for j in range(int(y)-span, int(y)+span+1)
                            for i in range(int(x)-span, int(x)+span+1)
                            if water(i,j) is None and any(water(i+di,j+dj)
                                for di,dj in ((1,0),(-1,0),(0,1),(0,-1)))]
            samples = ((-8, 0), (8, 0), (0, 8), (0, -8),
                       (-6, -6), (6, -6), (-6, 6), (6, 6))
            candidates = []
            for u in range(-19, 20, 3):
                for v in range(-17, 20, 3):
                    a, b = round(u*scale,3), round(v*scale,3)
                    if water(x+a,y+b) != w:
                        continue
                    d2 = (a-mx)**2 + (b-my)**2
                    if d2 < 1.65**2:
                        continue
                    ring = [water(x+a+dx*scale,y+b+dy*scale) for dx,dy in samples]
                    nearest = min(((i-a)**2+(j-b)**2 for i,j in coast_pixels), default=1e6)
                    shallows = max(0, 8.5-(math.sqrt(nearest)-.5)/scale)
                    # Several task-force counters can pile up just below
                    # the stack origin. Leave the centre of the UI clear.
                    counter = max(0, 9-abs(u)) * max(0, 6-v)
                    cost = shallows**2*12 + (8-ring.count(w))*6 + d2/(scale*scale)/8 + counter*1.5
                    candidates.append((cost, a, b))
            if not candidates:
                candidates = [((u+.5-x-mx)**2+(v+.5-y-my)**2,u+.5-x,v+.5-y)
                              for u in range(int(x)-32, int(x)+33)
                              for v in range(int(y)-32, int(y)+33)
                              if water(u,v)==w and (u+.5-x-mx)**2+(v+.5-y-my)**2 > 1.65**2]
            candidates.sort()
            best = None
            for i,(cost,a,b) in enumerate(candidates):
                if best and cost*2 > best[0]:
                    break
                for other,c,d in candidates[i+1:]:
                    if best and cost+other > best[0]:
                        break
                    distance = ((a-c)**2+(b-d)**2)**.5/scale
                    if distance < 17.5:
                        continue
                    score = (cost+other + (distance-18)**2 +
                             ((a+c-2*mx)**2+(b+d-2*my)**2)/scale**2/10)
                    if not best or score < best[0]:
                        best = (score,a,b,c,d)
            _,sx,sy = candidates[0]
            fx,fy = sx,sy
            if best:
                _,sx,sy,fx,fy = best
            result[w] = {
                'MX': mx, 'MY': my, 'X': sx, 'Y': sy, 'FX': fx, 'FY': fy,
                'RADIUS': next(r for r in (16, 24, 32, 40) if r+.25 >= 17*scale),
                'HEIGHT': 8*scale, 'HULLS': 2 if best else 1,
                'BB': .695*scale, 'SH': .65*scale, 'CA': .60*scale,
                'CL': .53*scale, 'DD': .60*scale,
            }
    return result


def fort_positions(beaches, states):
    """Use a building slot only if the bitmap and owning state agree."""
    bmp = (ROOT / 'map/provinces.bmp').read_bytes()
    offset, width, height = struct.unpack_from('<I4xii', bmp, 10)
    stride = (3 * width + 3) & ~3
    with (ROOT / 'map/definition.csv').open(encoding='utf-8-sig', errors='replace') as source:
        colors = {bytes(map(int, row[3:0:-1])): int(row[0])
                  for row in csv.reader(source, delimiter=';')
                  if len(row) >= 7 and int(row[0]) in beaches}
    slots = defaultdict(list)
    with (ROOT / 'map/buildings.txt').open(encoding='utf-8-sig') as source:
        for row in csv.reader(source, delimiter=';'):
            if len(row) < 6 or row[1] != 'coastal_bunker':
                continue
            x, y = float(row[2]), float(row[4])
            if not (0 <= x < width and 0 <= y < height):
                continue
            i = offset + int(y) * stride + 3 * int(x)
            p = colors.get(bmp[i:i+3])
            if p is not None and states[p] == int(row[0]):
                slots[p].append(f'x = {x:.2f} y = {y:.2f}')
    # A missing or ambiguous slot should never select a neighbouring fort.
    return {p: slots[p][0] if len(slots[p]) == 1 else f'province = {p}' for p in beaches}


def topology():
    regions = owners('map/strategicregions')
    states = owners('history/states')
    colors, beaches, seas = {}, set(), set()
    with (ROOT / 'map/definition.csv').open(encoding='utf-8-sig', errors='replace') as source:
        for record in csv.reader(source, delimiter=';'):
            if len(record) < 7:
                continue
            province = int(record[0])
            colors[bytes(map(int, record[3:0:-1]))] = province
            if record[4:6] == ['land', 'true'] and province in states:
                beaches.add(province)
            if record[4] == 'sea' and province in regions:
                seas.add(province)

    # East/west wraps. Only edges count, never diagonal pixel contacts.
    bmp = (ROOT / 'map/provinces.bmp').read_bytes()
    offset, width, height, planes, bits, compression = struct.unpack_from('<I4xiiHHI', bmp, 10)
    assert (bits, planes, compression) == (24, 1, 0)
    stride = (3 * width + 3) & ~3
    contacts = set()
    previous = None
    for y in range(abs(height)):
        start = offset + y * stride
        row = [colors.get(bmp[i:i+3], -1) for i in range(start, start + 3 * width, 3)]
        contacts.update(zip(row, row[1:] + row[:1]))
        if previous:
            contacts.update(zip(row, previous))
        previous = row
    coast = defaultdict(set)
    for water, land in contacts:
        if land in seas:
            water, land = land, water
        if water in seas and land in beaches:
            coast[water].add(land)
    assert set.union(*coast.values()) == beaches
    assert max(seas | beaches) < 15000, 'Review entity ID allocation'
    # Probe every sea tile in a qualifying region, including open ocean.
    # Open water prevents the regional gun total reaching the coast.
    # The same rule covers waters facing only empty or friendly beaches.
    areas = {regions[x]: [] for x in coast}
    for province in sorted(seas):
        if regions[province] in areas:
            areas[regions[province]].append(province)
    print(len(areas), 'regions,', len(coast), 'coastal waters,', len(beaches),
          'beaches,', sum(map(len, coast.values())), 'edges')
    return areas, coast, states


def zone_labels(areas):
    """Use the map's own keys. Some MFU keys differ from their region IDs."""
    names = {}
    for path in sorted((ROOT / 'map/strategicregions').glob('*.txt')):
        raw = re.sub(r'#[^\n]*', '', path.read_text(encoding='utf-8-sig', errors='replace'))
        number = re.search(r'\bid\s*=\s*(\d+)', raw)
        if number and int(number[1]) in areas:
            names[int(number[1])] = re.search(r'\bname\s*=\s*"?([\w]+)', raw)[1]
    assert names.keys() == areas.keys()
    lines = ['# Generated by tools/shore_fire/generate.py.']
    for slot in [1, 2, 3, 4, 'map']:
        variable = 'mfu_sb_anchor_zone' if slot == 'map' else f'mfu_sb_slot_{slot}'
        lines.extend(['defined_text = {', f'\tname = mfu_sb_zone_label_{slot}'])
        for r, key in sorted(names.items()):
            lines.append(f'\ttext = {{ trigger = {{ check_variable = {{ {variable} = {r} }} }} localization_key = {key} }}')
        lines.append('}')
    return '\n'.join(lines) + '\n'


def anchors(areas, coast, states):
    """Choose one bordering state per zone for HOI4's state_mapicon.

    Match every zone, favouring states with more coastal provinces.
    """
    borders = {r: Counter(states[p] for p in sorted(set().union(
        *(coast.get(w, ()) for w in waters)))) for r, waters in areas.items()}
    result = {}

    def place(r, tried):
        for state, _ in borders[r].most_common():
            if state not in tried:
                tried.add(state)
                if state not in result or place(result[state], tried):
                    result[state] = r
                    return True
        return False

    for r in sorted(areas, key=lambda x: (-len(borders[x]), x)):
        if not place(r, set()):
            raise ValueError(f'No map label anchor for zone {r}')
    return result


def calls(areas, coast, states):
    parts = ['# Generated by tools/shore_fire/generate.py. Regenerate after map changes.\n']
    # ID blocks between the second firing hulls and the formation masks.
    flashes = {p: 36000+i for i, p in enumerate(sorted(set().union(*coast.values())))}
    splashes = {w: 39000+i for i, w in enumerate(sorted(coast))}
    assert max(flashes.values()) < 39000 and max(splashes.values()) < 40000
    parts.extend(['mfu_sb_open_map = {', '\tclear_array = mfu_sb_anchors'])
    markers = anchors(areas, coast, states)
    for state, r in sorted(markers.items()):
        # State data is constant across players. Orders belong to the
        # player country, never the state owner or controller.
        parts.extend([f'\t{state} = {{ set_variable = {{ mfu_sb_anchor_zone = {r} }} set_temp_variable = {{ mfu_sb_anchor = THIS }} }}',
                      '\tadd_to_array = { mfu_sb_anchors = mfu_sb_anchor }'])
    parts.append('}\n')
    anchor_state = {r: state for state, r in markers.items()}
    daily, watch, end = [], [], []
    orders, assign, resolve = [], [], []
    daily.append('\tmfu_sb_orders_begin = yes')
    for r, waters in sorted(areas.items()):
        targets = sorted(set().union(*(coast.get(w, set()) for w in waters)))
        positions = [w for w in waters if w in coast]
        active = f'mfu_sb_live_{r}'
        armed = (f'OR = {{ ships_in_area = {{ area = {r} type = capital_ship size > 0 }} '
                 f'ships_in_area = {{ area = {r} type = screen_ship size > 0 }} }}')
        # A hold applies to both sides of the scripted exchange. Skip the
        # scan so this country's battery contact dates lapse for this zone.
        allowed = f'NOT = {{ is_in_array = {{ mfu_sb_zone_holds = {r} }} }}'
        record = f'mfu_sb_record_{r} = yes'
        focus = max(positions, key=lambda w: sum(states[p] == anchor_state[r] for p in coast[w]))
        parts.extend([f'mfu_sb_record_{r} = {{',
                      f'\tadd_to_array = {{ mfu_sb_zones = {r} }}',
                      f'\tadd_to_array = {{ mfu_sb_places = {focus} }}', '}\n'])
        daily.extend([f'\tif = {{ limit = {{ {armed} }}',
                      f'\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_list_open > 0 }} }} {record} }}',
                      f'\t\tif = {{ limit = {{ {allowed} }}',
                      f'\t\t\tmfu_sb_prepare_{r} = yes',
                      f'\t\t\tmfu_sb_batteries_{r} = yes', '\t\t}',
                      f'\t\telse_if = {{ limit = {{ has_country_flag = {active} }} mfu_sb_end_{r} = yes }}', '\t}'])
        daily.append(f'\telse_if = {{ limit = {{ has_country_flag = {active} }} mfu_sb_end_{r} = yes }}')
        orders.append(f'\tif = {{ limit = {{ {armed} }} {record} }}')
        pending = f'check_variable = {{ mfu_sb_pending_{r} > 0 }}'
        assign.append(f'\tif = {{ limit = {{ {pending} }} mfu_sb_assign_{r} = yes }}')
        resolve.append(f'\tif = {{ limit = {{ {pending} }} mfu_sb_fire_{r} = yes }}')
        watch.append(f'\tif = {{ limit = {{ has_country_flag = {active} }} mfu_sb_watch_{r} = yes }}')
        end.append(f'\tif = {{ limit = {{ has_country_flag = {active} }} mfu_sb_end_{r} = yes }}')
        scan = ['\tset_temp_variable = { mfu_sb_count = 0 }',
                '\tset_temp_variable = { mfu_sb_offshore = 0 }',
                '\tset_temp_variable = { mfu_sb_blocked = 0 }',
                '\tset_temp_variable = { mfu_sb_water = 0 }',
                '\tset_temp_variable = { mfu_sb_target = 0 }']
        prepare = [f'\tif = {{ limit = {{ has_country_flag = {active} }} mfu_sb_reset_{r} = yes }}',
                f'\tmfu_sb_scan_{r} = yes', '\tif = {',
                '\t\tlimit = { check_variable = { mfu_sb_count > 0 } }',
                f'\t\tmfu_sb_select_model = {{ R = {r} }}',
                '\t\tset_temp_variable = { mfu_sb_last_state = 0 }',
                '\t\tset_temp_variable = { mfu_sb_any = 0 }']
        # Preserve the common-beach rule for split coastal fleets. Open
        # water always forces the conservative budget below.
        scan.append('\tset_temp_variable = { mfu_sb_spread = 0 }')
        split = ['\tif = { limit = { check_variable = { mfu_sb_count > 1 } }']
        for n in range(2, len(waters) + 1):
            branch = 'if' if n == 2 else 'else_if'
            condition = f'check_variable = {{ mfu_sb_count = {n} }}'
            split.append(f'\t\t{branch} = {{ limit = {{ {condition} ships_in_area = {{ area = {r} type = capital_ship size > {n-1} }} }} set_temp_variable = {{ mfu_sb_spread = 1 }} }}')
        split.append('\t}')
        # A screen-only group can fire weakly. Preserve the existing
        # conservative reach check for ambiguous gun-capital positions.
        split.append(f'\tif = {{ limit = {{ NOT = {{ ships_in_area = {{ area = {r} type = capital_ship size > 0 }} }} }} set_temp_variable = {{ mfu_sb_spread = 1 }} }}')
        nonguns = (f'OR = {{ ships_in_area = {{ area = {r} type = submarine size > 0 }} '
                   f'ships_in_area = {{ area = {r} type = carrier size > 0 }} }}')
        # Pure gun fleets can always hit their own distinct adjacent tiles.
        split.append(f'\tif = {{ limit = {{ NOT = {{ {nonguns} }} }} set_temp_variable = {{ mfu_sb_spread = 1 }} }}')
        # A screen can still use its own guns when a BB is offshore.
        # If the coastal position might contain no guns, hold fire instead.
        split.extend(['\tif = { limit = { OR = { check_variable = { mfu_sb_offshore > 0 } check_variable = { mfu_sb_blocked > 0 } } }',
                      f'\t\tif = {{ limit = {{ {nonguns} }} set_temp_variable = {{ mfu_sb_spread = 0 }} }}',
                      '\t\telse = { set_temp_variable = { mfu_sb_spread = 1 } }', '\t}'])
        by_state = sorted(targets, key=lambda p: (states[p], p))
        for p in by_state:
            prepare.append(f'\t\tmfu_sb_probe = {{ R = {r} P = {p} S = {states[p]} }}')
        # One occupied position with a target always qualifies. Only
        # split groups with targets need the second adjacency check.
        prepare.extend(['\t\tset_temp_variable = { mfu_sb_limited = mfu_sb_offshore }',
                        '\t\tif = { limit = { check_variable = { mfu_sb_blocked > 0 } } set_temp_variable = { mfu_sb_limited = 1 } }',
                        '\t\tif = { limit = { check_variable = { mfu_sb_any > 0 } check_variable = { mfu_sb_count > 1 } check_variable = { mfu_sb_offshore = 0 } }'])
        for w in positions:
            facing = ' '.join(f'check_variable = {{ mfu_sb_seen_{p} > 0 }}' for p in sorted(coast[w]))
            prepare.append(f'\t\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_here_{w} > 0 }} NOT = {{ OR = {{ {facing} }} }} }} set_temp_variable = {{ mfu_sb_limited = 1 }} }}')
        prepare.extend([f'\t\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_limited > 0 }} {nonguns} }} set_temp_variable = {{ mfu_sb_any = 0 }} }}', '\t\t}'])
        prepare.extend(['\t\tif = { limit = { check_variable = { mfu_sb_any > 0 } }',
                     f'\t\t\tmfu_sb_budget = {{ R = {r} }}'])
        for p in by_state:
            prepare.append(f'\t\t\tmfu_sb_measure = {{ P = {p} S = {states[p]} }}')
        # Split each occupied position's share across only its own targets.
        # Overlapping arcs accumulate a single weight before any real hit.
        for w in positions:
            prepare.append(f'\t\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_here_{w} > 0 }} check_variable = {{ mfu_sb_hostile_{w} = 0 }} }}')
            prepare.append('\t\t\t\tset_temp_variable = { mfu_sb_divs = 0 }')
            # A port is a target only from waters where no operational
            # enemy battery can return fire. A neighbouring fleet can
            # therefore have a different target list for this same beach.
            prepare.append('\t\t\t\tset_temp_variable = { mfu_sb_priority = 2 }')
            forts = ' '.join(f'check_variable = {{ mfu_cb_level_{p} > 0 }}' for p in sorted(coast[w]))
            prepare.append(f'\t\t\t\tif = {{ limit = {{ OR = {{ {forts} }} }} set_temp_variable = {{ mfu_sb_priority = 1 }} }}')
            for p in sorted(coast[w]):
                prepare.append(f'\t\t\t\tadd_to_temp_variable = {{ mfu_sb_divs = mfu_sb_load_{p} }}')
                prepare.append(f'\t\t\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_site_{p} = mfu_sb_priority }} }} add_to_temp_variable = {{ mfu_sb_divs = 1 }} }}')
            prepare.extend(['\t\t\t\tif = { limit = { check_variable = { mfu_sb_divs > 0 } }',
                         '\t\t\t\t\tset_temp_variable = { mfu_sb_share = 1 }',
                         '\t\t\t\t\tdivide_temp_variable = { mfu_sb_share = mfu_sb_divs }'])
            for p in sorted(coast[w]):
                site = f'check_variable = {{ mfu_sb_site_{p} = mfu_sb_priority }}'
                units = f'check_variable = {{ mfu_sb_load_{p} > 0 }}'
                prepare.append(f'\t\t\t\t\tif = {{ limit = {{ OR = {{ {units} {site} }} }}')
                prepare.append(f'\t\t\t\t\t\tif = {{ limit = {{ {site} }} add_to_temp_variable = {{ mfu_sb_work_{p} = mfu_sb_share }} }}')
                prepare.append(f'\t\t\t\t\t\tif = {{ limit = {{ {units} }} add_to_temp_variable = {{ mfu_sb_weight_{p} = mfu_sb_share }} }}')
                # Attribute this share to its sea province. Only a confirmed
                # hit reads the list, even where several firing arcs overlap.
                prepare.append(f'\t\t\t\t\t\tadd_to_temp_array = {{ mfu_sb_sources_{p} = {w} }}')
                prepare.append('\t\t\t\t\t}')
            prepare.extend(['\t\t\t\t}', '\t\t\t}'])
        org = []
        for p in targets:
            prepare.append(f'\t\t\tmfu_sb_collect = {{ R = {r} P = {p} }}')
            org.append(f'\tmfu_sb_assign = {{ R = {r} P = {p} S = {states[p]} }}')
        # Finish all regions' probes and allocations before applying any
        # org loss. Strength hits can invalidate state division indices.
        prepare.extend([f'\t\t\tset_temp_variable = {{ mfu_sb_pending_{r} = 1 }}',
                     f'\t\t\tset_temp_variable = {{ mfu_sb_model_{r} = mfu_sb_model }}',
                     f'\t\t\tset_temp_variable = {{ mfu_sb_water_{r} = mfu_sb_water }}',
                     '\t\t}', '\t}',
                     f'\tif = {{ limit = {{ has_country_flag = {active} NOT = {{ {pending} }} }} mfu_sb_stop_{r} = yes }}'])
        fire = [f'\tset_temp_variable = {{ mfu_sb_model = mfu_sb_model_{r} }}',
                f'\tset_temp_variable = {{ mfu_sb_water = mfu_sb_water_{r} }}',
                '\tset_temp_variable = { mfu_sb_target = 0 }']
        # A watch checks positions but does not calculate firepower.
        check = [f'\tmfu_sb_scan_{r} = yes', '\tset_temp_variable = { mfu_sb_model = 0 }']
        reset = []
        stop = [f'\tclr_country_flag = {active}']
        for p in targets:
            scan.append(f'\tset_temp_variable = {{ mfu_sb_adj_{r}_{p} = 0 }}')
            scan.append(f'\tset_temp_variable = {{ mfu_cb_covered_{r}_{p} = 0 }}')
            args = f'R = {r} P = {p} S = {states[p]} ID = {20000+p}'
            test = f'limit = {{ has_country_flag = mfu_sb_hit_{r}_{p} }}'
            fire.append(f'\t\tmfu_sb_hit = {{ {args} }}')
            check.append(f'\tif = {{ {test} mfu_sb_check_beach = {{ {args} }} }}')
            reset.append(f'\tif = {{ {test} mfu_sb_clear_beach = {{ {args} }} }}')
        for w in waters:
            if w in coast:
                scan.extend([f'\tset_temp_variable = {{ mfu_sb_here_{w} = 0 }}',
                             '\tclear_temp_array = mfu_sb_foes',
                             f'\tset_temp_variable = {{ mfu_sb_navies_{w} = 0 }}'])
            scan.extend(['\tdamage_units = {',
                         f'\t\tprovince = {w} army = no navy = yes str_damage = 0 org_damage = 0 ratio = yes',
                         '\t\tlimit = {'])
            # The filter visits each ship owner once. Record enemies even
            # when the engine visits them after the shooting country.
            if w in coast:
                scan.extend([f'\t\t\tadd_to_temp_variable = {{ mfu_sb_navies_{w} = 1 }}',
                             '\t\t\tOR = { tag = ROOT AND = { has_war_with = ROOT',
                             '\t\t\t\tadd_to_temp_array = { array = mfu_sb_foes } always = no } }'])
                scan.append(f'\t\t\tadd_to_temp_variable = {{ mfu_sb_here_{w} = 1 }}')
            else:
                scan.append('\t\t\ttag = ROOT')
                scan.append('\t\t\tadd_to_temp_variable = { mfu_sb_offshore = 1 }')
            scan.extend(['\t\t\tadd_to_temp_variable = { mfu_sb_count = 1 }',
                         f'\t\t\tadd_to_temp_variable = {{ mfu_sb_water = {w} }}'])
            scan.extend(['\t\t\tcheck_variable = { mfu_sb_count < 0 }', '\t\t}', '\t}'])
            if w in coast:
                # Check both owners before allocating a share or resolving
                # the battery. An idle picket must not suppress either side.
                parts.extend([f'mfu_sb_assess_contact_{w} = {{',
                              f'\tmfu_sb_assess_contact = {{ W = {w} }}', '}\n'])
                scan.append(f'\tmfu_sb_assess_contact_{w} = yes')
                scan.append(f'\tif = {{ limit = {{ check_variable = {{ mfu_sb_here_{w} > 0 }} }}')
                scan.extend(f'\t\tset_temp_variable = {{ mfu_cb_covered_{r}_{p} = 1 }}'
                            for p in sorted(coast[w]))
                scan.extend([f'\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_hostile_{w} > 0 }} }}',
                             '\t\t\tset_temp_variable = { mfu_sb_blocked = 1 }',
                             f'\t\t\tif = {{ limit = {{ check_variable = {{ mfu_sb_daily_check = 1 }} }} add_to_array = {{ mfu_sb_paused_waters = {w} }} }}',
                             '\t\t}', '\t\telse = {'])
                scan.extend(f'\t\t\tadd_to_temp_variable = {{ mfu_sb_adj_{r}_{p} = 1 }}'
                            for p in sorted(coast[w]))
                scan.extend(['\t\t}', '\t}'])
        # A sum identifies a single occupied position only. Avoid treating
        # two IDs added together as an actual sea province in diagnostics.
        scan.extend(split)
        scan.append('\tif = { limit = { check_variable = { mfu_sb_count > 1 } } set_temp_variable = { mfu_sb_water = 0 } }')
        fire.extend(['\tif = {', '\t\tlimit = { check_variable = { mfu_sb_target > 0 } }',
                     f'\t\tset_country_flag = {active}', '\t\tset_country_flag = mfu_sb_live'])
        for w in positions:
            args = f'R = {r} W = {w} MARK = {40000+w} SHIP = {50000+w}'
            flag = f'has_country_flag = mfu_sb_ship_{w}'
            own = f'check_variable = {{ mfu_sb_here_{w} = 1 }} check_variable = {{ mfu_sb_navies_{w} = 1 }}'
            # Each ship aims at a real hit on its own coastline. Prefer
            # beaches unique to this water before a shared target.
            parts.extend([f'mfu_sb_focus_{w} = {{', '\tset_temp_variable = { mfu_sb_aim = 0 }',
                          f'\tif = {{ limit = {{ {own} }}'])
            for unique in (True, False):
                for p in sorted(coast[w]):
                    branch = 'if' if unique and p == min(coast[w]) else 'else_if'
                    test = f'check_variable = {{ mfu_sb_adj_{r}_{p} = 1 }} ' if unique else ''
                    parts.append(f'\t\t{branch} = {{ limit = {{ {test}has_country_flag = mfu_sb_hit_{r}_{p} }} set_temp_variable = {{ mfu_sb_aim = {p} }} }}')
            parts.extend(['\t}', '}\n'])
            # Keep the ship and its masking light alive through the daily
            # tick. Only a lost target/position or a new hull class needs
            # removal. A turn reuses the loaded meshes.
            parts.extend([f'mfu_sb_follow_{w} = {{',
                          '\tif = { limit = { OR = {',
                          '\t\tcheck_variable = { mfu_sb_aim = 0 }',
                          '\t\tAND = { check_variable = { mfu_sb_model > 0 }',
                          f'\t\t\tNOT = {{ check_variable = {{ mfu_sb_kind_{w} = mfu_sb_model }} }} }}',
                          '\t} }', f'\t\tmfu_sb_hide = {{ {args} }}', '\t}',
                          '\telse_if = { limit = {',
                          f'\t\tNOT = {{ check_variable = {{ mfu_sb_aim_{w} = mfu_sb_aim }} }}',
                          '\t}', f'\t\tmfu_sb_point = {{ W = {w} SHIP = {50000+w} }}', '\t}', '}\n'])
            fire.extend([f'\t\tif = {{ limit = {{ OR = {{ {flag} AND = {{ {own} }} }} }}',
                         f'\t\t\tmfu_sb_focus_{w} = yes',
                         f'\t\t\tif = {{ limit = {{ {flag} }} mfu_sb_follow_{w} = yes }}',
                         f'\t\t\tif = {{ limit = {{ NOT = {{ {flag} }} }} mfu_sb_show = {{ {args} }} }}',
                         '\t\t}'])
            check.append(f'\tif = {{ limit = {{ {flag} }} mfu_sb_focus_{w} = yes mfu_sb_follow_{w} = yes }}')
            stop.append(f'\tif = {{ limit = {{ {flag} }} mfu_sb_hide = {{ {args} }} }}')
        fire.extend(['\t}', f'\telse_if = {{ limit = {{ has_country_flag = {active} }} mfu_sb_stop_{r} = yes }}'])
        check.extend(['\tif = { limit = { check_variable = { mfu_sb_target > 0 } } set_country_flag = mfu_sb_live }',
                      f'\telse = {{ clr_country_flag = {active} }}'])
        check = [f'\tif = {{ limit = {{ {armed} {allowed} }}'] + ['\t'+x for x in check] + [
            '\t}', f'\telse = {{ mfu_sb_end_{r} = yes }}']
        clear = [f'\tmfu_sb_reset_{r} = yes', f'\tmfu_sb_stop_{r} = yes']
        for name, body in [('scan', scan), ('reset', reset), ('stop', stop),
                           ('end', clear), ('watch', check), ('prepare', prepare),
                           ('assign', org), ('fire', fire)]:
            parts.extend([f'mfu_sb_{name}_{r} = {{', *body, '}\n'])
        # Ship positions are still available from prepare.
        # Size is read lazily, once per zone, before any battery can sink a ship.
        for w in positions:
            parts.append(f'mfu_cb_visual_{w} = {{')
            for p in sorted(coast[w]):
                parts.append(f'\tmfu_sb_flash = {{ P = {p} ID = {flashes[p]} }}')
            parts.extend([f'\tmfu_sb_splashes = {{ W = {w} ID = {splashes[w]} }}', '}\n'])
        parts.extend([f'mfu_sb_batteries_{r} = {{',
                      '\tset_temp_variable = { mfu_cb_ships = 0 }'])
        for w in positions:
            parts.extend([f'\tif = {{ limit = {{ check_variable = {{ mfu_sb_here_{w} > 0 }} }}',
                          '\t\tclear_temp_array = mfu_cb_forts',
                          '\t\tset_temp_variable = { mfu_cb_levels = 0 }'])
            for p in sorted(coast[w]):
                parts.append(f'\t\tmfu_sb_fort = {{ P = {p} S = {states[p]} }}')
            parts.extend([f'\t\tmfu_sb_battery = {{ R = {r} W = {w} }}', '\t}'])
        parts.extend(['}\n', f'mfu_cb_size_{r} = {{',
                      f'\tmfu_sb_count_class = {{ R = {r} CLASS = all }}',
                      f'\tmfu_sb_critical_group = {{ R = {r} }}', '}\n',
                      f'mfu_cb_identify_{r} = {{',
                      f'\tmfu_sb_critical_counts = {{ R = {r} }}', '}\n'])
    end.extend(['\tclr_country_flag = mfu_sb_live', '\tclear_variable = mfu_sb_checks',
                '\tclear_array = mfu_sb_firing_waters',
                '\tclear_array = mfu_sb_observers'])
    daily.extend(['\tmfu_sb_orders_finish = yes', *assign, *resolve])
    for name, body in [('daily', daily), ('watch', watch), ('end', end), ('orders_scan', orders)]:
        parts.extend([f'mfu_sb_{name} = {{', *body, '}\n'])
    return '\n'.join(parts)


def build(areas, coast, states):
    """HOI4 takes literal IDs here. Expand all calls before the game loads."""
    layouts = ship_layouts(coast)
    # 36,000..39,999 are reserved for fort flashes and shell splashes.
    wings = {w: 35000+i for i,w in enumerate(sorted(layouts))}
    assert max(wings.values()) < 36000
    # Shared effects survive until the last contributing region releases
    # the beach, including when a fleet leaves between daily strikes.
    touching = defaultdict(set)
    for r, waters in areas.items():
        for w in waters:
            for p in coast.get(w, ()):
                touching[p].add(r)
    origins = fort_positions(touching, states)
    ids = slots(coast, states)
    templates = {}
    for file in ('effects.in', 'triggers.in', 'batteries.in'):
        text = (TEMPLATES / file).read_text(encoding='utf-8')
        for name, body in re.findall(r'^(mfu_sb_\w+) = \{\n(.*?)^\}', text, re.M | re.S):
            templates[name] = body.rstrip()
    pattern = re.compile(r'(' + '|'.join(templates) + r') = \{ ((?:[A-Z]+ = [A-Za-z_0-9]+ )+)\}')

    def expand(match):
        body = templates[match[1]]
        args = dict(re.findall(r'([A-Z]+) = ([A-Za-z_0-9]+)', match[2]))
        if 'P' in args:
            args['FORT'] = str(ids[int(args['P'])])
        if match[1] == 'mfu_sb_count_class' and args['CLASS'] == 'all':
            body = body.replace('type = $CLASS$ ', '')
        if match[1] == 'mfu_sb_flash':
            args['ORIGIN'] = origins[int(args['P'])]
        if match[1] == 'mfu_sb_clear_beach':
            others = sorted(touching[int(args['P'])] - {int(args['R'])})
            args['LAST'] = ' '.join(
                f"NOT = {{ has_country_flag = mfu_sb_hit_{r}_{args['P']} }}" for r in others
            ) or 'always = yes'
        if 'W' in args:
            water = int(args['W'])
            layout = layouts[water]
            if match[1] == 'mfu_sb_splashes':
                args['SPRAY'] = f"{layout['HEIGHT']/8:.3f}"
            pair = layout['HULLS']==2
            if args.get('SLOT')=='1' and not pair:
                return ''
            args.update({key:f'{value:.3f}' for key,value in layout.items()})
            if args.get('SLOT')=='1':
                args['X'],args['Y'] = args['FX'],args['FY']
            args['WING'] = str(wings[water])
            args['RADIUS'] = str(layout['RADIUS'])
            args['HULLS'] = str(layout['HULLS'])
            args['REMOVEWING'] = f'destroy_entity = {wings[water]}' if pair else ''
        for key, value in args.items():
            body = body.replace('$' + key + '$', value)
        assert '$' not in body, match[0]
        # A macro inside a limit must expand to the actual conditions.
        return pattern.sub(expand, body).strip()

    text = pattern.sub(expand, calls(areas, coast, states))
    assert '$' not in text and not pattern.search(text)
    lines, depth = [], 0
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            if not line or line.startswith('# Generated'):
                lines.append(line)
            continue
        lines.append('\t' * (depth - int(line.startswith('}'))) + line)
        depth += line.count('{') - line.count('}')
        assert depth >= 0
    assert depth == 0
    return '\n'.join(lines) + '\n'


def split(text, limit=40_000_000):
    """Effects are independent. Cut between them so each file stays below GitHub's limit."""
    chunks, size = [[]], 0
    for block in re.split(r'(?m)^(?=mfu_\w+ = \{$)', text):
        if size + len(block) > limit:
            chunks.append([])
            size = 0
        chunks[-1].append(block)
        size += len(block)
    return [(OUTPUT.with_name(f'MFU_shore_map_{n}.txt'), ''.join(c)) for n, c in enumerate(chunks, 1)]


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--check', action='store_true')
    check = args.parse_args().check
    inputs = topology()
    for output, data in [*split(build(*inputs)), (LABELS, zone_labels(inputs[0])),
                         *fort_files(ROOT, inputs[1], inputs[2])]:
        assert data.count('{') == data.count('}')
        if check:
            assert data == output.read_text(encoding='utf-8'), f'Regenerate {output.name}'
        else:
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(data.encode('utf-8'))
