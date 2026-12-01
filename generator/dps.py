# Boss damage-phase model for special and heavy PVE targets (Paul, 2026-12-01: "optimize for DPS of
# any god rolls"; measure: ~30 s against one tough target, counting ramp-up and reload downtime).
#
# score(pair) = (1 + dmgA) * (1 + dmgB) * (1 + thrA + thrB + loop)
#   dmg  = perk damage bonus from weapon-perks.md  x  assumed uptime in a solo boss phase
#   thr  = extra damage dealt in the window from reload or ammo handling
#   loop = bonus when one perk keeps the other's trigger running
# The perk numbers are the Compendium's; every uptime, throughput and loop value is a judgment.

SNIPER, LFR, ROCKET, GL, MG = 'Sniper Rifle', 'Linear Fusion Rifle', 'Rocket Launcher', 'Grenade Launcher', 'Machine Gun'
FUSION, SHOTGUN, SWORD, GLAIVE, TRACE = 'Fusion Rifle', 'Shotgun', 'Sword', 'Glaive', 'Trace Rifle'
SIDEARM, PULSE, HC, BOW = 'Sidearm', 'Pulse Rifle', 'Hand Cannon', 'Combat Bow'

PRECISION = {SNIPER, LFR, HC, BOW, MG, PULSE, TRACE}
SUSTAINED = {MG, TRACE, SIDEARM, PULSE}

# name: (bonus x uptime, weapon types it can pay off on; None = all)
DMG = {
    'Bait and Switch': (0.30 * 0.65, None),            # 30% for 10 s; needs all three weapons first
    'Focused Fury': (0.25 * 0.70, PRECISION),          # 25% after 35% of mag as precision hits
    'Controlled Burst': (0.20 * 0.90 + 0.07, {FUSION, LFR}),   # 20% and 0.9x charge on full hits
    'Reservoir Burst': (0.30 * 0.40, {FUSION, LFR}),   # 30% only above base magazine
    'Target Lock': (0.30, SUSTAINED),                  # ramps 17% to 40%
    'Frenzy': (0.15 * 0.75, None),                     # 15% after 12 s of combat
    'Chaos Reshaped': (0.18, None),                    # 20% then 35% after long fights
    'Precision Instrument': (0.20, PRECISION),         # ramps to 25% on precision hits
    'Whirlwind Blade': (0.22, {SWORD}),                # ramps to 30% on powered hits
    'Trench Barrel': (0.50 * 0.55, {SHOTGUN}),         # 50% for 3 shots after melee damage
    'Vorpal Weapon': (0.15, {SNIPER, FUSION, SHOTGUN, TRACE, SIDEARM, GLAIVE, PULSE, HC}),   # special: 15% vs bosses
    'Explosive Light': (0.0, set()),                   # per type below
    'Surrounded': (0.0, None),                         # needs 3 enemies
    'One for All': (0.0, None),                        # needs 3 enemies
    'Elemental Honing': (0.20, None),                  # 2-3 elements of 5 realistic
    'High-Impact Reserves': (0.095, None),             # 12-26% in the bottom half of the magazine
    'Aggregate Charge': (0.12, None),                  # 10% per debuff, one debuff typical
    'Lasting Impression': (0.28, {ROCKET}),            # +35% explosive on attach
    'Full Court': (0.12, {GL, ROCKET}),                # up to 35% at long flight time
    'Cluster Bomb': (0.15, {ROCKET}),
    'Redirection': (0.18, None),                       # stacks built on weak enemies, spent on the boss
    'Box Breathing': (0.07, {SNIPER, LFR, BOW}),       # 40% weakspot, one shot per ADS pause
    'Recombination': (0.08, None),                     # stacks built beforehand, spent on one shot
    'Gear Shift': (0.10, None),
    'Collective Action': (0.10, None),
    'Kinetic Tremors': (0.08, None),
    'Detonator Beam': (0.10, {TRACE}),
    'Thermal Atomization': (0.08, None),
    'Counterattack': (0.10, {SWORD, GLAIVE}),
    'En Garde': (0.06, {SWORD}),
    'Shattering Blade': (0.08, {SWORD}),
    'Withering Gaze': (0.07, {SNIPER, BOW}),
    'One-Two Punch': (0.06, {SHOTGUN}),                # pays off on the melee, not the gun
    'Under-Over': (0.03, None),
    # kill-gated: a boss-only phase rarely triggers them
    'Harmony': (0.05, None), 'Adrenaline Junkie': (0.05, None), 'Golden Tricorn': (0.03, None),
    'Kill Clip': (0.03, None), 'Rampage': (0.04, None), 'Mega Kill Clip': (0.04, None),
    'Multikill Clip': (0.0, None), 'Master of Arms': (0.03, None), 'Adagio': (0.03, None),
    'Swashbuckler': (0.04, None), 'Desperate Measures': (0.03, None), 'Binary Orbit': (0.04, None),
    'Paracausal Affinity': (0.04, None), 'Killing Tally': (0.03, None),
}
EXPLOSIVE_LIGHT = {ROCKET: 0.18, GL: 0.22}             # 25% / 60% explosive while stacks last

THR = {
    'Reconstruction': (0.20, None),                    # up to double magazine, charged while stowed
    'Envious Arsenal': (0.18, None),                   # full refill on swapping back
    'Auto-Loading Holster': (0.18, {ROCKET, GL, LFR, SNIPER, SHOTGUN, FUSION}),
    'Rewind Rounds': (0.18, {MG, LFR, TRACE, FUSION, SNIPER, GL}),
    "Fourth Time's the Charm": (0.18, {SNIPER, LFR, HC}),
    'Triple Tap': (0.14, {SNIPER, LFR, HC, GL}),
    'Overflow': (0.12, None),                          # needs an ammo brick first
    'Envious Assassin': (0.08, None),                  # needs kills first
    'Clown Cartridge': (0.12, None),                   # about 30% more magazine
    'Impulse Amplifier': (0.08, {ROCKET, GL}),
    'Field Prep': (0.07, None),
    'Cascade Point': (0.10, None),                     # 1.4x fire rate after a swap
    'Bipod': (0.05, {ROCKET, GL}),                     # faster fire and ammo, 25% less damage
    'Lucky Shot': (0.08, {SNIPER, HC}),
    'Successful Warm-Up': (0.03, {FUSION, LFR, BOW}),
    'Cornered': (0.04, {FUSION, LFR, BOW}),
    'Permeability': (0.06, None),
    'Relentless Strikes': (0.08, {SWORD}),
    'Tireless Blade': (0.08, {SWORD}),
    'Subsistence': (0.02, None), 'Feeding Frenzy': (0.03, None), 'Onslaught': (0.06, None),
}

LOOP = {
    ('Envious Arsenal', 'Bait and Switch'): 0.08,      # the swap that arms one refills the other
    ('Envious Arsenal', 'Reservoir Burst'): 0.15,      # refill keeps the magazine above base
    ('Reconstruction', 'Reservoir Burst'): 0.12,
    ('Clown Cartridge', 'Reservoir Burst'): 0.08,
    ('Reconstruction', 'Bait and Switch'): 0.05,
    ('Auto-Loading Holster', 'Bait and Switch'): 0.05,
    ('Auto-Loading Holster', 'Explosive Light'): 0.05,
    ('Rewind Rounds', 'Focused Fury'): 0.04,
    ('Rewind Rounds', 'Target Lock'): 0.05,
    ("Fourth Time's the Charm", 'Focused Fury'): 0.04,
    ("Fourth Time's the Charm", 'Precision Instrument'): 0.04,
}


def _val(table, name, wtype):
    if name == 'Explosive Light':
        return EXPLOSIVE_LIGHT.get(wtype, 0.0) if table is DMG else 0.0
    value, types = table.get(name, (0.0, None))
    return value if types is None or wtype in types else 0.0


def score(a, b, wtype):
    thr = _val(THR, a, wtype) + _val(THR, b, wtype)
    loop = LOOP.get((a, b), 0.0) + LOOP.get((b, a), 0.0)
    # two reload perks overlap: the second is worth half
    if _val(THR, a, wtype) and _val(THR, b, wtype):
        thr -= min(_val(THR, a, wtype), _val(THR, b, wtype)) / 2
    return (1 + _val(DMG, a, wtype)) * (1 + _val(DMG, b, wtype)) * (1 + thr + loop)
