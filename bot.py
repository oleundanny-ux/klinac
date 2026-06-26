import discord
from discord.ext import commands, tasks
import random
import os
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)

# ─── CITATI ───────────────────────────────────────────────────────────────────

QUOTES = [
    "Život je kratak, radi ono što voliš.",
    "Ulica me naučila više nego škola ikada.",
    "Ko te ne podržava u teškim vremenima, ne zaslužuje te u dobrim.",
    "Novac dolazi i odlazi, ali pravi prijatelji ostaju.",
    "Nisam tu da impresionim, tu sam da ostavim trag.",
    "Svi pričaju, malo ko radi.",
    "Ponekad moraš da padneš da bi znao koliko si jak.",
    "Grad me stvorio, muzika me spasila.",
    "Ne tražim respect, zaslužujem ga.",
    "Pravi klinac ne treba da dokazuje ništa.",
    "U ovom životu nema kratkih puteva, samo duge noći.",
    "Moji snovi su veći od tvojih problema.",
    "Ne zaboravi odakle si krenuo.",
    "Svaki dan je nova šansa da budeš bolji.",
    "Dok spavaš, ja radim.",
    "Inspiracija dolazi iznutra, ne čekaj da je neko donese.",
    "Muzika je jedini jezik koji svi razumiju.",
    "Budi autentičan, kopije se ne pamte.",
    "Beograd, moj grad, moja krv.",
    "Ko zna, zna. Ko ne zna, neka sluša.",
    "Sa ulice sam, i to me definiše.",
    "Nema uspeha bez žrtve.",
    "Radim za sebe, ne za tuđe odobravanje.",
]

BARS = [
    "Ja sam tu dok ti spavaš, radim dok ti sanjaš 🎤",
    "Novac ne kupuje karakter, a ti si bankrotirao 💀",
    "Moj flow teče ko rijeka, a tvoj je bara pored puta 🌊",
    "Čovjek vrijednosti ne priča o svojoj vrijednosti 🔥",
    "Svaki dan je ring, a ja nikad nisam izgubio 🥊",
    "Dok ti pitaš 'zašto', ja pitam 'zašto ne' 🚀",
    "Uzeli ste sve od mene, al' duhu se ne može ukrasti ✊",
    "Ne idem uza struju, idem ispred nje ⚡",
    "Nikad nisam tražio put, sam sam ga napravio 🛤️",
    "Moje riječi su oružje, a ja nikad ne promašujem 🎯",
]

# ─── PJESME ───────────────────────────────────────────────────────────────────

SONGS = [
    {"title": "Klinac - Lagano",       "url": "https://www.youtube.com/results?search_query=Klinac+Lagano",        "bar": "Ide lagano, nema žurbe — al rezultati govore sami 🎵"},
    {"title": "Klinac - 2007",         "url": "https://www.youtube.com/results?search_query=Klinac+2007",          "bar": "Od 2007 znam da ću biti nešto — i bio sam u pravu 🔥"},
    {"title": "Klinac - Freestyle",    "url": "https://www.youtube.com/results?search_query=Klinac+Freestyle",     "bar": "Freestyle znači sloboda — a sloboda je sve što trebam 🎤"},
    {"title": "Klinac - Ulica",        "url": "https://www.youtube.com/results?search_query=Klinac+Ulica+rap",    "bar": "Ulica nije bila lijepa, ali me naučila svemu 🏙️"},
    {"title": "Klinac - Ne pitaj",     "url": "https://www.youtube.com/results?search_query=Klinac+Ne+pitaj",     "bar": "Ne pitaj otkud mi snaga — pitaj šta si uradio sa svojom 😏"},
    {"title": "Klinac - Noćas",        "url": "https://www.youtube.com/results?search_query=Klinac+Nocas",        "bar": "Noćas je naša noć — sutra brige, večeras živimo 🌙"},
    {"title": "Klinac - Sve ili ništa","url": "https://www.youtube.com/results?search_query=Klinac+Sve+ili+nista","bar": "Sve ili ništa — nikad na pola puta ✊"},
    {"title": "Klinac - Moj grad",     "url": "https://www.youtube.com/results?search_query=Klinac+Moj+grad",     "bar": "Ovaj grad je moj, znao sam to od prvog dana 🏙️❤️"},
]

# ─── PERSONALITY ──────────────────────────────────────────────────────────────

MENTION_REPLIES = [
    "Šta hoćeš, ko si ti uopšte? 😏",
    "Evo me, šta ima? 🔥",
    "Zvao si? Pazi šta tražiš od Klinca 😎",
    "Ja sam tu uvijek, ne moraš da vičeš 🙏",
    "Ajde reci, slušam te 👂",
    "Klinac nikad ne ignorira svoga čovjeka 💪",
    "Jesi zvao? Evo me ko grom iz vedra neba ⚡",
    "Evo Klinca, ko ga treba! 🎤",
]

AUTO_MESSAGES = [
    "Samo da provjerim jeste li živi ovdje 😂🎵",
    "Koja je atmosfera večeras? 🔥",
    "Ko sluša Klinca? Dajte znak života! 🎤",
    "Dobro jutro, ili dobro veče — zavisno kad čitaš 😏",
    "Koji je vibe danas na serveru? 🎧",
    "Samo prolazim, bacam pozdrav svima 🤙",
    "Real talk — ko je tu, ko nije? 👀",
    "Muzika je uvijek odgovor, šta je bilo pitanje? 🎵",
    "Atmosfera malo tiha, moram ja da je podignem 🔥",
]

FLIRT_LINES = [
    "Hej, ti si kao refren — ne mogu da te zaboravim 😍",
    "Klinac piše tekstove, ali ti bi bila inspiracija 🌹",
    "Ako je server bio dosadan, to se upravo promijenilo 🔥",
    "Tvoja energija — bolja od svake Klinac numere 💫",
    "Real talk, gdje si bila cijelo ovo vrijeme? 👀😏",
]

ROAST_LINES = [
    "Brate, ti si ko lažni feature na singlu 💀",
    "Ni Autotune ne bi pomogao tvojim idejama 😂",
    "Tvoj freestyle bi natjerao ljude da vole tišinu 🔕",
    "Kažu da svako ima talenat... za tebe još čekamo 😏",
    "Brate, i zidovi imaju bolji flow od tebe 🧱",
]

KEYWORD_REACTIONS = {
    "muzika":      "🎵 Muzika je život, brate! Ko to ne razumije, ne razumije ništa.",
    "klinac":      "😎 Da, tu sam! Zvali ste Klinca?",
    "dobro jutro": "🌅 Dobro jutro! Novi dan, nove mogućnosti. Ajde da ga iskoristimo!",
    "dobro veče":  "🌙 Dobro veče! Noć je za prave ljude 😏",
    "laku noć":    "😴 Laku noć! Ja radim dok ti spavaš 😂🔥",
    "rap":         "🎤 Rap je kultura, ne samo muzika. Poštovanje!",
    "šta ima":     "🤙 Ima svega, nema mira! Šta ti ima?",
    "sta ima":     "🤙 Ima svega, nema mira! Šta ti ima?",
    "beograd":     "🏙️ Beograd je moj grad! Nema boljeg mjesta.",
    "mama":        "🙏 Mama je svetinja, brate. Tu nema šale.",
    "novac":       "💰 Novac dolazi i odlazi, karakter ostaje.",
    "ljubav":      "❤️ Ljubav je sve, brate. Sve ostalo su detalji.",
    "tuga":        "💙 Kad je teško, muzika pomaže. Uvijek.",
    "pobijedio":   "🏆 POBIJEDIO! To je to brate, zaslužio si! 🔥🔥🔥",
    "pobedio":     "🏆 POBIJEDIO! To je to brate! 🔥🔥🔥",
    "izgubio":     "💪 Izgubio si ovaj put, al' nisi završio. Ustani i kreni!",
    "izgubila":    "💪 Nisi završila. Ustani i kreni ponovo. 🙏",
    "gg":          "👏 GG svima! Respekt za igru.",
    "haha":        "😂 Hahaha brate, i ja se smijem!",
    "sad":         "😔 Hej, šta se desilo? Pričaj, tu sam 🙏",
}

FEM_SUFFIXES = ["ica", "ija", "ela", "ana", "ina", "ara", "era", "ila", "ita"]

def is_feminine(username: str) -> bool:
    low = username.lower()
    return any(low.endswith(s) for s in FEM_SUFFIXES)

def pick_channel(guild: discord.Guild):
    keywords = ["general", "chat", "opste", "opcste", "glavno", "main", "lounge"]
    for ch in guild.text_channels:
        if any(k in ch.name.lower() for k in keywords):
            perms = ch.permissions_for(guild.me)
            if perms.send_messages:
                return ch
    return None

# ─── AUTO TASKS ───────────────────────────────────────────────────────────────

@tasks.loop(minutes=25)
async def auto_message():
    for guild in bot.guilds:
        ch = pick_channel(guild)
        if ch:
            await ch.send(random.choice(AUTO_MESSAGES))

@tasks.loop(minutes=45)
async def auto_quote_or_song():
    for guild in bot.guilds:
        ch = pick_channel(guild)
        if not ch:
            continue
        if random.random() < 0.5:
            embed = discord.Embed(
                description=f'💬 *"{random.choice(QUOTES)}"*',
                color=0xff6b00
            ).set_footer(text="— Djordje Klinac")
            await ch.send(embed=embed)
        else:
            song = random.choice(SONGS)
            embed = discord.Embed(
                title=f"🎵 {song['title']}",
                description=f"*\"{song['bar']}\"*",
                color=0x1db954
            ).add_field(name="🔗 YouTube:", value=song["url"]).set_footer(text="Uključi i uživaj 🎧")
            await ch.send(embed=embed)

# ─── EVENTS ───────────────────────────────────────────────────────────────────

@bot.event
async def on_ready():
    print(f"✅ Bot je spreman! Prijavljen kao {bot.user}")
    await bot.change_presence(activity=discord.Activity(
        type=discord.ActivityType.listening, name="Klinac muziku 🎵"
    ))
    auto_message.start()
    auto_quote_or_song.start()

@bot.event
async def on_member_join(member: discord.Member):
    ch = pick_channel(member.guild)
    if not ch:
        return
    embed = discord.Embed(
        title="🎉 Novi član!",
        description=f"Dobrodošao/la {member.mention} na server! 🔥\nKlinac te pozdravlja — uživaj i slušaj dobru muziku 🎵",
        color=0xff6b00
    ).set_thumbnail(url=member.display_avatar.url).set_footer(text="Djordje Klinac Bot")
    await ch.send(embed=embed)

@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    content = message.content.lower().strip()
    mentioned = bot.user in message.mentions

    if mentioned:
        if any(w in content for w in ["roast", "majnu", "udari"]):
            targets = [u for u in message.mentions if u != bot.user]
            target = targets[0].mention if targets else message.author.mention
            await message.reply(f"{target} — {random.choice(ROAST_LINES)}")
            return

        if any(w in content for w in ["citat", "kazi nesto", "kaži nešto"]):
            embed = discord.Embed(
                description=f'💬 *"{random.choice(QUOTES)}"*', color=0xff6b00
            ).set_footer(text="— Djordje Klinac")
            await message.reply(embed=embed)
            return

        if any(w in content for w in ["pjesm", "muzik", "bar", "rif"]):
            song = random.choice(SONGS)
            embed = discord.Embed(
                title=f"🎵 {song['title']}",
                description=f"*\"{song['bar']}\"*",
                color=0x1db954
            ).add_field(name="🔗 YouTube:", value=song["url"])
            await message.reply(embed=embed)
            return

        await message.reply(random.choice(MENTION_REPLIES))
        return

    if random.random() < 0.08:
        for keyword, reply in KEYWORD_REACTIONS.items():
            if keyword in content:
                await message.reply(reply)
                return

    if random.random() < 0.04 and is_feminine(message.author.name):
        await message.reply(random.choice(FLIRT_LINES))
        return

    if random.random() < 0.03:
        await message.reply(random.choice(MENTION_REPLIES))
        return

    await bot.process_commands(message)

# ─── KOMANDE ──────────────────────────────────────────────────────────────────

@bot.command(name="citat")
async def cmd_citat(ctx):
    embed = discord.Embed(
        title="💬 Klinac kaže:",
        description=f'*"{random.choice(QUOTES)}"*',
        color=0xff6b00
    ).set_footer(text="— Djordje Klinac")
    await ctx.reply(embed=embed)

@bot.command(name="bar", aliases=["majne", "udari"])
async def cmd_bar(ctx):
    await ctx.reply(f"🎤 {random.choice(BARS)}")

@bot.command(name="roast")
async def cmd_roast(ctx, member: discord.Member = None):
    target = member.mention if member else ctx.author.mention
    await ctx.reply(f"{target} — {random.choice(ROAST_LINES)}")

@bot.command(name="pjesma")
async def cmd_pjesma(ctx):
    song = random.choice(SONGS)
    embed = discord.Embed(
        title=f"🎵 {song['title']}",
        description=f"*\"{song['bar']}\"*",
        color=0x1db954
    ).add_field(name="🔗 YouTube:", value=song["url"]).set_footer(text="Uključi i uživaj 🔥")
    await ctx.reply(embed=embed)

@bot.command(name="diskografija")
async def cmd_diskografija(ctx):
    embed = discord.Embed(title="🎤 Klinac — Pjesme", color=0xff6b00)
    for i, song in enumerate(SONGS, 1):
        embed.add_field(name=f"{i}. {song['title']}", value=f"[YouTube]({song['url']})", inline=True)
    await ctx.reply(embed=embed)

@bot.command(name="hype")
async def cmd_hype(ctx):
    hypes = ["BREEEE TO JE TO 🔥🔥🔥", "Nema ko može da stane! 💪🔥",
             "Samo naprijed, nema nazad! 🚀", "Klinac bi rekao: IDEMO! 🎤🔥",
             "Real talk, real music, real life! 🙏"]
    await ctx.reply(random.choice(hypes))

@bot.command(name="8ball")
async def cmd_8ball(ctx, *, question: str = None):
    if not question:
        await ctx.reply("Postavi pitanje! Npr: `!8ball Da li ću biti bogat?`")
        return
    answers = ["Definitivno da! 🔥", "Nema šanse brate 💀", "Pitaj ponovo 🤔",
               "Klinac kaže: DA 💪", "Ulica govori: NE 🚫", "Možda, ako se potrudioš 😏",
               "Sto posto! 🎯", "Hahhaa, nope 😂", "Fokusiraj se brate 🎱"]
    embed = discord.Embed(title="🎱 Klinčeva Čarobna Lopta", color=0x9b59b6)
    embed.add_field(name="Pitanje:", value=question, inline=False)
    embed.add_field(name="Odgovor:", value=random.choice(answers), inline=False)
    await ctx.reply(embed=embed)

@bot.command(name="server")
async def cmd_server(ctx):
    g = ctx.guild
    embed = discord.Embed(title=f"📊 {g.name}", color=0xff6b00)
    embed.add_field(name="👥 Članova:", value=str(g.member_count), inline=True)
    embed.add_field(name="📅 Kreiran:", value=f"<t:{int(g.created_at.timestamp())}:D>", inline=True)
    if g.icon:
        embed.set_thumbnail(url=g.icon.url)
    await ctx.reply(embed=embed)

@bot.command(name="pomoc", aliases=["help"])
async def cmd_pomoc(ctx):
    embed = discord.Embed(
        title="🎤 Djordje Klinac Bot",
        description="Taguj me i odgovorit ću automatski!\nIli koristi komande:",
        color=0xff6b00
    )
    embed.add_field(name="!citat", value="💬 Klinac citat", inline=True)
    embed.add_field(name="!majne / !bar", value="🎤 Klinac bar", inline=True)
    embed.add_field(name="!roast [@neko]", value="😂 Udari roast", inline=True)
    embed.add_field(name="!pjesma", value="🎵 Random pjesma", inline=True)
    embed.add_field(name="!diskografija", value="📀 Sve pjesme", inline=True)
    embed.add_field(name="!hype", value="🔥 Motivacija", inline=True)
    embed.add_field(name="!8ball [?]", value="🎱 Čarobna lopta", inline=True)
    embed.add_field(name="!server", value="📊 Info servera", inline=True)
    embed.set_footer(text="Real music, real talk — Djordje Klinac Bot 🎤")
    await ctx.reply(embed=embed)

# ─── START ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    if not TOKEN:
        print("❌ DISCORD_BOT_TOKEN nije postavljen u .env fajlu!")
        exit(1)
    bot.run(TOKEN)
