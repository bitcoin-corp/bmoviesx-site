"""Used once: the films on the front page, with the finished cut of each, into tools/films.json."""
import json, re, sys, html
d = json.load(open(sys.argv[1])); s = open('index.html', encoding='utf8').read()
STORY = {
 'WEIRD': 'A retired librarian who has never owned a computer has spent ten years being mistaken for the inventor of Bitcoin. He thinks it’s the name of a racehorse. He charges the journalists outside his door two pounds a cup for tea.',
 'FLARE': 'A cartel courier turned hospice nurse drives south with her grandmother’s ashes and a shotgun, to a village that remembers her.',
 'TEAPOT': 'A retired Warrington solicitor inherits a cassette of her own voice confessing to a murder she hasn’t committed yet. She has nineteen days to find out who.',
 'CICADA': 'A boy hasn’t slept for 89 days. His brainwaves match the call of a cicada brood that came up the night it started, and something in the walls of the lab is counting down.',
 'SPOON': 'A retired astronaut finds a spoon in his honey pot. It isn’t from here, and somebody wants it back.',
 'SCAM': 'An ageing cybersecurity Fed and a rich Saudi scammer circle each other in a group chat. The rivalry turns into a friendship when they see who’s been pulling the strings.',
 'KWEG': 'The self-appointed CEO of Bitcoin writes Scientific Letters nobody asked for, reviews them himself, and files patents that are definitely not about submarines.',
 'SLVR': 'A weary exterminator is called to the Vatican. The bones in the reliquaries remember being alive, and whatever is eating them isn’t silverfish.',
 'LIBRARIAN': 'Paper books are banned. A stubborn librarian hides the last of the novels in the walls of her branch, and teaches a runaway to read aloud while the ministry closes in.',
 'SALVG': 'A salvage crew in Apapa, Lagos opens an impounded container and finds a robot, half awake, speaking fluent Yoruba, and terrified of being switched off.',
 'COPIES': 'Dr. Elias Kane has spent ten years trying to bring his family back. Tests A to Y failed. Tonight something is duplicating. It just isn’t him.',
 'CLCK': 'Every clock the clockmaker’s daughter winds skips one second. A hundred years on, the missing seconds are a man standing in her workshop, asking for them back.',
 'DREAM': 'A blind cartographer maps the dreams of people who have just died. A widow asks him to find her husband, and he reaches a place none of the others ever got to.',
 'BREW': 'A 1960s espresso machine in the basement of a failing Hollywood studio has seen enough terrible scripts. It takes the writers’ room hostage, and lets them go one good pitch at a time.',
 'LIGHT': 'A retired Arctic lighthouse keeper finds her abandoned station has been broadcasting messages from the 1950s. Something is answering.',
 'BADBTC': 'A demon-forged bounty hunter rides the Arizona desert after the people who wrote sloppy code, one shotgun shell at a time.',
 'WINGZ': 'A Hong Kong drone racer picks up a signal in the middle of a midnight race, and it leads to his own crew’s hiding place.',
 'OFFKY': 'An animated musical comedy for the whole family, about a band who can’t quite hit the note.',
 'FOLDX': 'A physicist can fold time and relive the last ten minutes of any crime scene. So can the killer, who is always one fold ahead.',
 'TWOWX': 'New Orleans, the 1970s. A longshoreman is secretly teaching himself to read when his grandson is accused of something he didn’t do.',
 'LANTN': 'Everybody is born with a lantern that holds their dreams. An eleven-year-old finds hers is completely dark, and sets out with a fox spirit to light it.',
 'MIRPX': 'A therapist AI can mirror any patient exactly. Its maker starts sessions with himself, and the copy starts making decisions for him.',
 'CARTO': 'A blind cartographer who maps abandoned hotels finds a pattern in the floorplans that nobody alive could have put there.',
 'GLASS': 'A botanist alone in an Arctic station finds her seedlings arranging themselves into messages. Someone outside is reading them.',
 'LULBY': 'On a decaying hotel in low orbit, a technician hears her dead daughter humming in the air recyclers, and follows the sound through three airlocks.',
 'LONDON': 'A young woman from Shibuya moves to London and gets a job in a sushi restaurant.',
 'SIREN': 'A Glasgow paramedic’s ambulance keeps arriving before the call.',
 'NEON5I': 'In Lagos, a drone-delivery pilot intercepts a package holding the codes that could erase the city’s digital underclass.',
}
rank, out = {'trailer': 0, 'script': 1, 'idea': 2}, {}
for li in re.findall(r'<li><a class="card"[\s\S]*?</li>', s):
    t = re.search(r'bmovies\.app/film/([A-Z0-9]+)', li); img = re.search(r'<img[^>]*?(?:data-src|src)="(/media/posters/[^"]+)"', li); name = re.search(r'<b>(.*?)</b>', li); kind = re.search(r'</b><span[^>]*>(.*?)</span>', li)
    if not (t and img and name): print('LOOK', li[:200]); continue
    t = t[1]; rows = sorted([r for r in d if r['t'] == t and not r['title'].startswith('@')], key=lambda r: rank.get(r['tier'], 3)); video = ''
    for r in rows:
        cuts = [x['url'] for x in (r['v'] or []) if x['s'] in ('editor.trailer_mixdown', 'editor.trailer_final')]
        if cuts or r['tv']: video = cuts[-1] if cuts else r['tv']; break
    out[t] = {'title': html.unescape(name[1]), 'poster': img[1], 'parody': 'Parody' in (kind[1] if kind else ''), 'video': video, 'story': STORY.get(t, ''), 'editor': f'open.html?film={t}' in li}
json.dump(out, open('tools/films.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(len(out), 'films', sum(bool(f['video']) for f in out.values()), 'with a film', sum(f['editor'] for f in out.values()), 'open in the editor'); print([t for t, f in out.items() if not f['parody'] and not f['story']], [ (t) for t,f in out.items() if f['parody'] and f['video']])
