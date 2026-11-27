# Mojo's Dojo rule tables. Scores 0-10. Unlisted traits: pve 3, pvp 0, utl 0.
# T[name] = (pvp, pve, utl)
#
# v2.24 rescore (Paul 2026-11-27: "Rescore all, I review"). Every pvp/pve score below rests on the
# Destiny Data Compendium copy (destiny/_reference/compendium/weapon-perks.md, as of 2026-11-23);
# the comment is the number that earned it. utl scores unchanged.
# PVE rubric: 9 = 30%+ damage on demand | 8 = top add-clear verb or refill-and-damage engine |
#   7 = 25-40% damage on a normal condition, or a strong verb | 6 = 15-25%, big-but-conditional,
#   or solid ammo economy | 5 = 10-15% or narrow damage | 4 = reload/ammo comfort |
#   3 = handling/stability/range | 1-2 = next to nothing.
# PVP rubric: counts only if the perk works BEFORE a kill. A pair needs both >= 3 and sum >= 9.
#   8 = Paul's ruling/premier | 6-7 = core duel perk | 4-5 = useful | 3 = minor | 0-2 = never pairs.
T = {
 # --- precision / neutral game ---
 'Opening Shot':(8,2.5,0),             # first shot +25-30 range, +20-25 AA; 3s cooldown
 'Snapshot Sights':(7,2.5,0),          # 0.5x ADS time (primaries)
 'Rangefinder':(6.5,3,0),              # ADS: +10 range, zoom, velocity
 'Moving Target':(7,2,3),              # ADS: +10-15 AA, strafe speed
 'Keep Away':(6.5,2.5,0),              # no enemy within 15m: +10 range, +30 reload
 'Quickdraw':(6,2,0),                  # +100 ready handling for 1s
 'Target Lock':(7.5,7,0),              # ramps 16.7-40% damage [PvP 10-25%]
 'Zen Moment':(6,2.5,0),               # on hit: flinch, shake, reticle bounce
 'No Distractions':(6,2.5,0),          # 35% flinch resist after 1s ADS
 'Headseeker':(6,3,0),                 # body hit -> +20% precision bonus (~7-10%)
 'Tap the Trigger':(6,2.5,0),          # burst start: +40 stab, -50% recoil
 'Lone Wolf':(5.5,3,0),                # AA/ADS/airborne, doubled with no ally near
 'Eye of the Storm':(5,2.5,0),         # handling/accuracy as shields drop
 'Box Breathing':(5,5,0),              # 40% weakspot for one shot after 1.4s ADS
 'Perpetual Motion':(5,3,6),           # moving: +10/+20 stab, handling, reload
 'Dynamic Sway Reduction':(4.5,2.5,0), # held trigger: accuracy, +10 stab
 'Threat Detector':(4.5,4,0),          # 1-2 enemies near: up to +50 stab, +100 handling
 'Fragile Focus':(4.5,2.5,0),          # +20 range while shielded
 'Under Pressure':(4,3,0),             # low mag accuracy/stability
 'Slickdraw':(4,2,0),                  # +100 handling, -35-40% auto-aim cone
 'Surplus':(4,3.5,0),                  # stats by charged abilities
 'Iron Reach':(4,2.5,0),               # +20 range, -20 stab
 'Iron Gaze':(3.5,2.5,0),              # +20 AA, -20 range
 'Iron Grip':(3,2.5,0),                # +20 stab, -20 reload
 'Hip-Fire Grip':(3.5,2.5,0),          # hipfire only
 'High Ground':(3.5,5,0),              # 10-25% damage [PvP 5-15%] from above
 'Perfect Float':(3.5,2.5,0),          # after 6s combat: airborne, flinch
 'Celerity':(3.5,3,4),                 # +20 handling/reload
 'Firmly Planted':(3,2.5,0),           # crouched only
 'Elemental Capacitor':(3,3,0),        # passive stats by Super element
 'High-Impact Reserves':(3,6,0),       # 12-26% [3-6%] direct damage under half mag
 'Well-Rounded':(3,3,0),               # stats after grenade/melee/Super
 'Pulse Monitor':(3,3,3),              # low shields: refill, +50 handling
 'Dual Loader':(3,4,4),                # +1-2 ammo per reload tick
 'Delicate Tuning':(4,3,0),            # low heat: range, handling
 'Slideshot':(6,4,3),                  # slide: 15% refill, first shot +range/stab
 'Slideways':(5,4,4),                  # slide: 15% refill, +stab/handling
 'Closing Time':(8,4,0),               # owner ruling 2026-10-25: top-tier PvP
 'Eddy Current':(3,4,0),               # sprint/Amplified: handling, reload
 'Enlightened Action':(3,4,7),         # hits stack to +50 handling/reload
 'Rapid Hit':(3,4,0),                  # precision hits: stab, reload
 'Air Trigger':(3,4,0),                # +20-30 ammo generation; airborne reload
 'Ensemble':(3,2,0),                   # ally near: +50 handling/reload
 'Air Assault':(2,1.5,4),              # passive +10 airborne; rest after kills
 'Hatchling':(0,6,0),                  # threadling on precision kill or 3 kills
 'Steady Hands':(0,2,0),               # handling, after a kill
 'Sleight of Hand':(0,3,0),            # stats, after kills with other weapons
 'Tunnel Vision':(0,2.5,0),            # ADS aid, after kill + reload
 'Turnabout':(0,1,0),                  # overshield only while in Super
 'To the Pain':(2,2,0),                # handling/AA as you take damage
 'Compulsive Reloader':(2,3,0),        # reload speed above half mag
 'Cornered':(2,4,0),                   # 0.85x charge/draw near 2 enemies
 'Danger Zone':(2,4,0),                # blast radius near 3 enemies
 'Barrel Constrictor':(0,3,0),         # -20% spread, after a kill
 'Field Prep':(2,4.5,6),               # +20 ammo generation; crouch reload
 'Triple Tap':(2,5.5,5),               # 3 precision hits -> 1 ammo
 "Fourth Time's the Charm":(2,5.5,5),  # 4 precision hits -> 2 ammo
 'Rewind Rounds':(1,6,6),              # refills 60-70% of hits
 'Stopping Power':(1,3.5,0),           # 7-15% on low-health targets
 'Disruption Break':(3,5,0),           # shield break: +50% kinetic taken, 5s
 'Under-Over':(2,5,2),                 # +50% vs shields, +125% vs overshields
 'Chill Clip':(4,7,0),                 # slow burst above half mag
 'Precision Instrument':(4,6,0),       # hits stack to 25% precision damage
 'Trench Barrel':(5,7,0),              # after melee: +50% for 3 shots
 'Pugilist':(2.5,5,0),                 # 10% melee energy; handling after melee
 'Blunt Execution Rounds':(4,6,0),     # after melee: 500% [100%] next burst
 'Flash Counter':(3,7,0),              # +100 guard resist; guard blast disorients
 # --- PvE damage ---
 'Stats for All':(0,4,2),              # stats only, after damaging 3 enemies
 'One-Two Punch':(0,7,0),              # 12 pellets: +150% [100%] melee (shotgun)
 'Encore':(0,3,0),                     # range/stability stacks on kill
 'Bait and Switch':(0,9,0),            # 30% for 10s, three-weapon rotation
 'Explosive Light':(0,8,0),            # orb pickup: +60% GL / +25% RL
 'Reconstruction':(0,8,7),             # self-overflows to 200% mag
 'Incandescent':(0,8,0),               # kill: scorch x30-40 spread
 'Voltshot':(0,8,0),                   # kill + reload: jolt
 'Destabilizing Rounds':(0,8,0),       # kill: volatile spread
 'Chain Reaction':(0,8,0),             # kill: explosion
 'Mega Kill Clip':(0,7.5,0),           # 40% for up to 17-20s
 'Kill Clip':(0,7,0),                  # 25% for 5s after reload
 'Rampage':(0,6.5,0),                  # to 33%, needs three stacks
 'Killing Tally':(0,7,0),              # to 30%, lost on reload
 'Reservoir Burst':(0,7,0),            # 30% + explosions at full mag
 'Envious Arsenal':(0,7,0),            # full refill on swap-in
 'Golden Tricorn':(0,7,0),             # 15%; 50% with matching ability kill
 'Focused Fury':(2,7,0),               # 25% on precision hits
 'Recombination':(0,7,0),              # next shot to +100%
 'Redirection':(0,7,0),                # adds build to +100% on majors
 'Onslaught':(0,6,0),                  # fire rate to 1.6x, spends ammo faster
 'Magnificent Howl':(0,7,0),           # 50% per banked precision kill
 'Gear Shift':(0,7,0),                 # 15-35%
 'Chaos Reshaped':(2,7,0),             # 20% then 35% + healing, long fights
 'Controlled Burst':(1,7,0),           # 20% + 0.9x charge time
 'Elemental Honing':(2,7,0),           # to 35% elemental / 40% kinetic
 'Kinetic Tremors':(2,7,0),            # three shockwaves, no kill needed
 'Jolting Feedback':(2,7,0),           # jolt from hits alone
 'Lasting Impression':(0,7,0),         # +35% explosive damage, sticky
 'Repulsor Brace':(0,7,0),             # void overshield on debuffed kill
 'Demolitionist':(0,7,4),              # 9% grenade energy + grenade reload
 'Firefly':(0,7,0),                    # precision kill: solar blast + reload
 'Sword Logic':(0,7,0),                # 15-50% by enemy rank
 'Whirlwind Blade':(0,7,0),            # to 30% on sword hits
 'Frenzy':(2,6.5,0),                   # 15% + 100 handling/reload, near always on
 'Cluster Bomb':(0,6.5,0),             # 8 bomblets
 'Meganeura':(0,6.5,0),                # stacking precision-kill blast
 'Headstone':(0,6.5,0),                # precision kill: stasis crystal
 'Adrenaline Junkie':(0,6.5,0),        # to 33%; grenade kill maxes it
 'Multikill Clip':(0,6.5,0),           # to 50% with 3 rapid kills
 'Desperate Measures':(0,6.5,0),       # 10/20/30%
 'Master of Arms':(0,6.5,0),           # 15/25% off any weapon kill
 'Collective Action':(0,6.5,0),        # 30% after elemental pickup
 'Envious Assassin':(0,6.5,3),         # overflow to 200% on swap
 'Desperado':(0,6.5,0),                # 0.7x refire after reload
 'One for All':(0,6,0),                # 35%, needs 3 enemies; nothing on a lone boss
 'Surrounded':(0,6,0),                 # 40% only with 3 enemies close
 'Swashbuckler':(0,6,0),               # to 33%; melee kill maxes it
 'Harmony':(0,6,0),                    # 20% after kill + swap
 'Binary Orbit':(0,6,0),               # 25% after opposing-element kill
 'Paracausal Affinity':(0,6,0),        # 20% after aligned-element kill
 "Reaper's Tithe":(0,6,0),             # 20-40% after a multikill
 'Aggregate Charge':(0,6,0),           # 10/20/30% by debuff count
 'Recycled Energy':(0,4.5,3),          # ability energy, manual loads
 'Demoralize':(0,6,0),                 # precision kill: weaken burst
 'Blast Distributor':(0,4.5,0),        # grenade stat to +50
 'Crystalline Corpsebloom':(0,6,0),    # kill window: crystals from follow-ups
 'Burning Ambition':(1,6,0),           # scorch from hits
 'Cold Steel':(2,6,0),                 # sword hits slow x40-60
 'Heal Clip':(0,6,0),                  # Cure x2 on reload
 'Rolling Storm':(0,6,0),              # bolt charge per kill
 'Strategist':(0,6,3),                 # 10% class energy per kill
 'Wellspring':(0,6,5),                 # 8% ability energy split
 'Attrition Orbs':(0,6,8),             # orbs from hits
 'Circle of Life':(0,6,8),             # 25% after Support boost
 'Auto-Loading Holster':(0,6,5),       # stowed full reload
 'Subsistence':(0,6,3),                # kill: 10-20% mag back
 'Lucky Shot':(0,6,0),                 # precision hits refund ammo 7s
 'Overflow':(0,6,6),                   # brick: 200% mag
 'Relentless Strikes':(0,6,0),         # sword hits make ammo
 'Tireless Blade':(0,6,0),             # sword kills make ammo
 "Archer's Gambit":(0,6,0),            # hipfire precision: 0.4x draw
 "Archer's Tempo":(0,6,0),             # precision: 0.75x draw
 'Successful Warm-Up':(0,6,0),         # kill: 0.65x charge/draw
 'Full Court':(0,6,0),                 # to 35% explosive by air time
 'Shoot to Loot':(0,5.5,7),            # shoot bricks: reload everything
 'Rimestealer':(0,5.5,0),              # frost armor on frozen kill
 'Tear':(0,5.5,0),                     # precision kill: sever
 'Slice':(0,5.5,0),                    # class ability: sever 5 hits
 'Thermal Atomization':(0,5.5,0),      # 8-15% on hot weapon + blasts
 'Collective Demolition':(0,5.5,0),    # grenade energy while firing, after pickup
 'Collective Pugilism':(0,5.5,0),      # melee energy while firing, after pickup
 'Ancillary Ordinance':(0,5.5,3),      # elemental kills bank micro-missiles
 'Vorpal Weapon':(0,5,0),              # vs majors: 20% primary, 15% special, 10% heavy
 'Explosive Payload':(2,5,0),          # ~15% bodyshot
 'Timed Payload':(0,5,0),              # ~16% bodyshot
 'Explosive Head':(0,5,0),             # ~15% bodyshot (bows)
 'Gutshot Straight':(2,5,0),           # 10-20% body damage while ADS
 'Adhesive Ordnance':(0,5,0),          # one sticky bomb per brick
 'All-Star':(2,5.5,0),                 # brick pickup: 35% [15%] + reload
 'Bewildering Burst':(0,5,0),          # reload after kill: disorient
 'Withering Gaze':(3,5,0),             # 1.4s ADS: one weakening shot
 'Detonator Beam':(1,5,0),             # 25 hits: blast
 'Dragonfly':(0,5,0),                  # precision-kill blast
 'Feeding Frenzy':(0,5,0),             # reload speed on kills
 'Outlaw':(0,5,0),                     # reload speed on precision kill
 'Grave Robber':(0,5,0),               # melee reloads
 'Clown Cartridge':(0,5,3),            # +10-50% mag per reload
 'Cascade Point':(0,5,0),              # swap: 1.4x fire rate 2.5s
 'Ambitious Assassin':(0,5,3),         # overflow to 150% after kills
 'Sympathetic Arsenal':(0,5,0),        # reload stows
 'Trickle Charge':(0,5,0),             # bolt charge refills mag
 'Impulse Amplifier':(0,5,0),          # velocity, 0.85x reload
 'Tracking Module':(0,5,0),            # rocket tracking
 'Adaptive Munitions':(0,5,3),         # to +50% vs mismatched shields
 'Deconstruct':(0,5,0),                # 40% vs constructs only; 10% ammo
 'Physic':(0,5,8),                     # support boost element buff
 "Assassin's Blade":(0,5,0),           # 15% + speed
 'Counterattack':(2,5,0),              # perfect guard: 50% for 2s
 'Close to Melee':(0,5,0),             # glaive kill: +60% melee
 'Unstoppable Force':(0,5,0),          # blocking: +20% projectile
 'Eager Edge':(0,5,4),                 # +80% lunge
 'Supercharged Magazine':(0,4.5,0),    # refills while Amplified
 'Butterfly':(0,4.5,0),                # 1.4s ADS: next kill explodes
 'Bipod':(0,4.5,2),                    # faster fire, -25% damage
 'Discord':(0,4.5,0),                  # swap kill: ammo refunds
 'Lead from Gold':(0,4.5,7),           # heavy brick: 25-35% special
 'Reciprocity':(0,4.5,8),              # heals self 3 HP per healing hit
 'Adagio':(0,4.5,0),                   # 30% damage, 1.2x slower fire
 'Proximity Power':(0,4,0),            # melee stat to +45
 'Cooling Baubles':(0,4,0),            # pickups dump heat
 'Loose Change':(1,4,3),               # debuff: reload, AA
 'Lead From Light':(0,4,7),            # orbs: special ammo generation
 'Impromptu Ammunition':(0,4,6),       # kill: ammo progress
 'Permeability':(0,4,0),               # class ability: half mag
 'Osmosis':(0,4,0),                    # grenade: half mag, element swap
 'Genesis':(0,4,3),                    # shield break: refill
 'Unrelenting':(0,4,3),                # multikill heal
 'Replenishing Aegis':(0,4,3),         # guard: 10% mag
 'Energy Transfer':(0,4,0),            # guard: class energy
 'En Garde':(0,4,0),                   # swap-in swing +30%, 1-3s
 'Shattering Blade':(0,4,0),           # 65% last heavy only
 "Duelist's Trance":(0,4,0),           # guard/charge stats after kill
 'Reverberation':(0,4,0),              # kill: blast radius
 'Beacon Rounds':(0,4,0),              # tracking after kills
 'Dimensional Shift':(0,4,0),          # void breach + kill: overshield
 'Sharp Harvest':(0,4,0),              # sword hits: special ammo
 'Threat Remover':(3,3.5,0),           # shotgun hit: stats 7s
 'Sneak Bow':(0,3.5,0),                # +15 ammo generation; crouch stats
 'Melee Momentum':(0,3.5,0),           # glaive melee kill: energy
 'Thresh':(0,3.5,4),                   # +1% Super per kill
 'Kickstart':(2,3,3),                  # slide: 15% for 1.3s
 'Light Touch':(1,3,0),                # stats while Amplified/Radiant/Devour
 'Mulligan':(1,3,4),                   # misses return ammo
 'Bolt Scavenger':(0,3,7),             # bolt pickup: handling, reload
 'Heating Up':(0,3,0),                 # stability on kills
 'Killing Wind':(0,3,2),               # mobility on kills
 'Offhand Strike':(0,3,0),             # hipfire accuracy after kill
 'Bottomless Grief':(0,3,0),           # +30 mag; rest needs last-standing
 'Built to Blast':(0,3,0),             # stats with overshield/armor
 'Transcendent Moment':(0,3,0),        # +15 stats on kill
 'Valiant Charge':(0,3,0),             # lunge after guarding
 'Shield Disorient':(0,3,0),           # only on matching shield break
 'Immovable Object':(0,3,0),           # energy while blocking still
 'Backup Plan':(2,2,4),                # ready speed at -20% damage
 'Shot Swap':(0,2,0),                  # swap speed after kills
 'Tilting at Windmills':(0,2,0),       # block movement speed
 'Invisible Hand':(0,1.5,0),           # stability after missing
 'Firing Line':(0,5,0),                # 20% precision with 2 allies (SOLO_EXCLUDE)
 # --- not in any owned weapon's pool today: not rescored ---
 'Silkbound Slayer':(0,6,0),'Parasitism':(0,7,0),'Transformative':(0,6,0),'Taken Ambition':(0,5,0),
 'Taken Divergence':(0,5,0),'Taken Resolution':(0,5,0),'Perpetual Loophole':(0,6,0),'Nano-Assault':(0,6,0),
 'Temporal Anomaly':(0,6,0),'Heart Piercer':(0,5,0),'Fanatical Lance':(0,5,0),
}
INTRINSIC_FRAMES = {'Aggressive Frame','Caster Frame','Lightweight Frame','Vortex Frame','Wave Sword Frame','Empty Traits Socket','Full Auto Trigger System'}

LANE = {'Hand Cannon','Scout Rifle','Pulse Rifle','Sniper Rifle','Combat Bow','Linear Fusion Rifle'}
SUSTAINED = {'Auto Rifle','Submachine Gun','Machine Gun','Trace Rifle','Sidearm'}
def pvp_val(trait, wtype):
    v = T.get(trait,(0,3,0))[0]
    if trait == 'Keep Away' and wtype not in LANE: return 0
    if trait in ('Target Lock','Dynamic Sway Reduction') and wtype not in SUSTAINED: return 0
    if wtype in ('Rocket Launcher','Sword','Glaive','Grenade Launcher','Machine Gun','Trace Rifle','Linear Fusion Rifle') and trait in ('Snapshot Sights','Opening Shot','Rangefinder'): return v-3
    return v

# PvE interlocks: bonus added to the pair (skill: interlocks beat raw numbers)
PVE_PAIRS = {
 frozenset(['Heal Clip','Kill Clip']):5, frozenset(['Envious Arsenal','Bait and Switch']):6,
 frozenset(['Envious Arsenal','Reservoir Burst']):5, frozenset(['Stats for All','One for All']):4,
 frozenset(['Auto-Loading Holster','Explosive Light']):5, frozenset(['Subsistence','Killing Tally']):4,
 frozenset(['Envious Assassin','Killing Tally']):4, frozenset(['Lucky Shot','Kill Clip']):4,
 frozenset(['Shoot to Loot','Adhesive Ordnance']):4, frozenset(['Demolitionist','Frenzy']):2,
 frozenset(['Reconstruction','Bait and Switch']):3, frozenset(['Firefly','Kill Clip']):2,
 frozenset(['Precision Instrument','Lucky Shot']):3, frozenset(['Reconstruction','Explosive Light']):3,
}

# ELEM: element of each elemental-verb trait; 2a chains get a bonus. Cure = solar, blind = arc.
ELEM = {
 'Incandescent':'solar','Burning Ambition':'solar','Heal Clip':'solar','Thermal Atomization':'solar',
 'Voltshot':'arc','Jolting Feedback':'arc','Collective Action':'arc','Rolling Storm':'arc','Eddy Current':'arc','Shield Disorient':'arc',
 'Destabilizing Rounds':'void','Repulsor Brace':'void','Demoralize':'void',
 'Headstone':'stasis','Crystalline Corpsebloom':'stasis','Rimestealer':'stasis','Chill Clip':'stasis',
 'Hatchling':'strand','Slice':'strand','Tear':'strand','Silkbound Slayer':'strand','Meganeura':'strand',
 'Elemental Honing':'any','Sympathetic Arsenal':'any','Elemental Capacitor':'any','Firefly':'solar',
 'Cold Steel':'stasis',  # 2026-11-23: sword slow applier (Compendium)
}
CHAINS = [  # (applier, consumer) 2a, either column
 ('Destabilizing Rounds','Repulsor Brace'),('Demoralize','Repulsor Brace'),('Withering Gaze','Repulsor Brace'),  # Paul 2026-11-07: weaken applier -> void-debuff payoff
 ('Headstone','Rimestealer'),
 ('Crystalline Corpsebloom','Rimestealer'),('Incandescent','Burning Ambition'),('Rolling Storm','Trickle Charge'),
 ('Outlaw','Voltshot'),('Slideshot','Voltshot'),('Grave Robber','Voltshot'),('Clown Cartridge','Voltshot'),
 ('Jolting Feedback','Collective Action'),('Voltshot','Collective Action'),('Heal Clip','Firefly'),
 ('Cold Steel','Rimestealer'),  # Paul 2026-11-23: light x40 + heavy x60 Slow freezes; frozen kill -> Frost Armor (Compendium)
] + [(a,'Loose Change') for a in ('Voltshot','Jolting Feedback','Incandescent','Burning Ambition','Destabilizing Rounds',
      'Demoralize','Withering Gaze','Chill Clip','Cold Steel','Slice','Tear')]  # Paul 2026-11-23: inflicting a debuff triggers Loose Change (Compendium)
CHAINSET = {frozenset(c) for c in CHAINS}
# Weak chains: a real applier -> payoff link scored like a 2b pair (no chain bonus). Partners limited to appliers.
# Paul 2026-11-23: Aggregate Charge pays off vs elementally-debuffed targets; one debuff = 10-11% (Compendium).
WEAK_CHAINS = {frozenset((a,'Aggregate Charge')) for a in ('Voltshot','Jolting Feedback','Incandescent','Burning Ambition',
    'Destabilizing Rounds','Demoralize','Withering Gaze','Chill Clip','Cold Steel','Slice','Tear')}

# ABTY: same-family pairs + generator->payoff
FAMILY = {
 'One-Two Punch':'melee','Trench Barrel':'melee','Pugilist':'melee','Melee Momentum':'melee','Offhand Strike':'melee',
 'Collective Pugilism':'melee','Close to Melee':'melee','Swashbuckler':'melee',
 'Demolitionist':'grenade','Desperate Measures':'grenade','Collective Demolition':'grenade',
 'Strategist':'class','Wellspring':'gen','Permeability':'gen','Thresh':'super',
}  # Paul 2026-11-23: Ambitious Assassin (magazine overflow) and Golden Tricorn (grenade/melee kill payoff) removed; no family link per Compendium
ABTY_PAIRS = {frozenset(['Wellspring','Permeability']),
              frozenset(['Trench Barrel','One-Two Punch']), frozenset(['Demolitionist','Desperate Measures'])}
# Paul 2026-11-23, from Compendium perk text: generator -> payoff loops. Strategist + Golden Tricorn dropped (class energy doesn't feed it).
ABTY_PAIRS |= {frozenset(p) for p in [
 ('Demolitionist','Adrenaline Junkie'),('Blast Distributor','Adrenaline Junkie'),('Demolitionist','Osmosis'),('Demolitionist','Golden Tricorn'),
 ('Pugilist','Grave Robber'),('Pugilist','Blunt Execution Rounds'),('Pugilist','Golden Tricorn'),('Proximity Power','One-Two Punch'),
 ('Strategist','Slice'),('Attrition Orbs','Explosive Light')]}
# Paul 2026-11-27, triage ruling (Last Man Standing): Grave Robber refills on a powered melee; One-Two Punch buffs that melee
# and Trench Barrel buffs the next 3 shots from it (Compendium).
ABTY_PAIRS |= {frozenset(p) for p in [('One-Two Punch','Grave Robber'),('Trench Barrel','Grave Robber')]}

# Parts: stats that count as additive even when negative
NEG_GOOD = {'Charge Time','Draw Time'}
# Stats to judge deficiency by weapon class
DEFSTATS = ['Range','Stability','Handling','Reload Speed','Aim Assistance','Velocity','Blast Radius','Accuracy','Swing Speed','Guard Resistance','Charge Rate','Guard Endurance','Shield Duration']
BANNED_PARTS = {'Full Choke','Jagged Edge'}

# Owner overrides: extra targets for one weapon, added when both traits are in a variant's pool.
# {name: {CAT: [(trait_a, trait_b)]}}
OVERRIDES = {
 'Doomsday': {'PVE': [('Auto-Loading Holster','Explosive Light')]},  # Paul 2026-10-27, triage ruling
 'Gridskipper': {'PVE': [('Demolitionist','Destabilizing Rounds')]},  # Paul 2026-11-02, triage ruling
 'Autumn Wind': {'PVP': [('Zen Moment','Headseeker')]},  # Paul 2026-11-03, triage ruling
 'Eyes Unveiled': {'PVE': [("Fourth Time's the Charm",'Precision Instrument')]},  # Paul 2026-11-04: LFR boss-damage pair
 'Mercurial Overreach': {'PVP': [('No Distractions','Closing Time')]},  # Paul 2026-11-06, triage ruling
 'Spare Rations': {'PVP': [('Keep Away','Opening Shot')]},  # Paul 2026-11-06, triage ruling (lane HC)
 'Sole Survivor': {'PVE': [('Outlaw','Frenzy')]},  # Paul 2026-11-23, triage ruling: PvE stand-in after Firing Line left PVE (solo)
 'Veiled Threat': {'PVE': [('Strategist','Headstone'),('Threat Detector','Headstone')]},  # 2026-11-13: community consensus (Blueberries, Sportskeeda, Deltia); generator picked Strategist + Collective Action, no link
}

# Owner anchors: a trait Paul wants on every weapon of a type that can roll it. For each anchor in a
# variant's pool, add the best PVE-scored pair containing it to that category. {type: {CAT: [trait]}}
TYPE_ANCHORS = {
 'Sword': {'PVE': ['Flash Counter']},  # Paul 2026-11-02: favorite sword perk; pairs with Stronghold guard play
}

# Pairs a ruling removes from one weapon's targets (OVERRIDES only add). Applied after OVERRIDES.
DROPS = {
 'Ogma PR6': {'PVP': [('Perpetual Motion','Turnabout')]},  # Paul 2026-11-27: Turnabout works only in Super (Compendium)
 "Berenger's Memory": {'PVP': [('Quickdraw','Elemental Capacitor')]},  # Paul 2026-11-27: Elemental Capacitor is passive stats only (Compendium)
 'Veiled Threat': {'PVE': [('Strategist','Collective Action')]},  # 2026-11-13: no link between class energy and elemental-pickup damage
}

# Traits that never define a PVE target: Paul plays solo (2026-11-22), so fireteam-gated perks rarely proc.
# Applied before PVE selection; the weapon's next-best solo pair takes the slot.
SOLO_EXCLUDE = {'Firing Line'}  # needs 2+ allies nearby
