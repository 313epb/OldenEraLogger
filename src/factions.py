"""Shared adventure and battle archive faction markers."""
FACTIONS=('human','demon','undead','nature','dungeon','unfrozen')
ALIASES={'humans':'human','demons':'demon','necros':'undead','necro':'undead',
         'necromancer':'undead'}

TEMPLATE_CODES={
    'All Around':'AA','Blitz':'BL','Christmas Tree':'CT','Exodus':'EX',
    'Exodus Classic':'EXC','Flashback':'FB','Full Hire':'FH','Galaxy':'GAL',
    'Harmony':'HAR','Helltide':'HT','Highway':'HW','Horns':'HN',
    'Jebus Outcast':'JO','Junction':'JN','Massacre':'MAS','Mayhem':'MAY',
    'Maze':'MZ','Mix':'MIX','Outcast Tournament':'OT','Sprint':'SPR',
    'Staircase':'ST','Sworn':'SW','Symmetry':'SYM','Trinity':'TRI',
    'Vendetta':'V',
    'Anarchy':'AN','Arcade':'ARC','Chosen One':'CO','Countdown':'CD',
    'Crossroads':'CR','Diamond':'DIA','Expanse':'EXP','Eye of the Storm':'EOS',
    "Fair'n Square":'FS','Hallway':'HAL','Hard Place':'HP','Ikarus':'IK',
    'Infinity':'INF','Jebus Arena':'JA','Jebus Cross':'JC',
    'Jebus Cross Classic':'JCC','Jebus Tournament':'JCT','Kerberos':'KER',
    'King of the Hill':'KOTH','Last Fortress':'LF','Last Stand':'LS',
    'Madness':'MAD','Maneuvers':'MAN','Mini-Nostalgia':'MN','Miracle':'MIR',
    'Nuclear':'NUC','OctoJebus':'OJ','One for All':'OFA','Overthrow':'OV',
    'Pyramid':'PYR','Sand Clover':'SC','Shamrock':'SH','Showdown':'SHO',
    'Spider':'SP','Symphony':'SYP','Syndicate':'SYN','Three of a Kind':'TOAK',
    'Universe':'UNI','Wastelands':'W','Yin Yang':'YY','Zookeeper':'ZOO',
}

def template_code(title):
    return TEMPLATE_CODES.get(title,title)

def archive_heading(title,fac,hero,names):
    multiplayer=title.endswith(' · Сеть')
    title=title.removesuffix(' · Сеть')
    title=template_code(title)
    from localization import display_title
    parts=[display_title(title)]
    parts.append('M' if multiplayer else 'L')
    parts.extend([names.get(fac+'_name',fac) if fac else '—',names.get(hero,hero) if hero else '—'])
    return ' - '.join(parts)

def faction(sid):
    key=ALIASES.get(sid,sid)
    return key if key in FACTIONS else None

def hero_faction(sid):
    prefix,sep,_=(sid or '').partition('_hero_')
    return faction(prefix) if sep else None
