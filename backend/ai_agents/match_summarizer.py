"""ESPN-style match summary generator.

Produces multi-paragraph, natural-language match reports that read like
real sports commentary — covering game flow, dominant spells, emotional
tone, and tournament context.  No external APIs or ML libraries required.

Variant selection uses match.id % 3, making each match's summary
distinct while remaining fully deterministic.
"""

_STAGE_LABELS = {
    "group":        "group stage",
    "round16":      "round of 16",
    "quarterfinal": "quarter-final",
    "semifinal":    "semi-final",
    "final":        "final",
}


def generate_match_summary(match, team_a, team_b) -> str:
    if not match.played:
        stage = _STAGE_LABELS.get(match.stage, match.stage)
        return (
            f"{team_a.name} and {team_b.name} are yet to face each other in the {stage}. "
            f"Both sides will be looking to make an early statement. "
            f"Expect tactical intensity and high stakes when they finally meet."
        )

    s_a    = match.score_a
    s_b    = match.score_b
    stage  = _STAGE_LABELS.get(match.stage, match.stage)
    margin = abs(s_a - s_b)
    total  = s_a + s_b
    v      = match.id % 3  # 3 prose variants per scenario

    if s_a > s_b:
        return _win(team_a, team_b, s_a, s_b, margin, total, stage, v)
    if s_b > s_a:
        return _win(team_b, team_a, s_b, s_a, margin, total, stage, v)
    return _draw(team_a, team_b, s_a, total, stage, v)


# ── win dispatchers ───────────────────────────────────────────────────────────

def _win(winner, loser, w, l, margin, total, stage, v) -> str:
    if margin >= 3:
        return _dominant_win(winner, loser, w, l, total, stage, v)
    if margin == 2:
        return _comfortable_win(winner, loser, w, l, total, stage, v)
    return _narrow_win(winner, loser, w, l, total, stage, v)


def _dominant_win(winner, loser, w, l, total, stage, v) -> str:
    score = f"{w}–{l}"

    openers = [
        f"There are performances, and then there are statements. {winner.name}'s {score} demolition of {loser.name} in the {stage} was emphatically the latter — a display of controlled aggression that will echo through the tournament.",
        f"If anyone doubted {winner.name}'s credentials heading into this {stage}, the {score} thrashing of {loser.name} provided the most emphatic answer possible. Dominant. Clinical. Merciless.",
        f"Football can be a humbling game, and {loser.name} discovered that the hard way. {winner.name} ran riot to win {score} in a {stage} match that was effectively over almost before it began.",
    ]

    middles = [
        f"{winner.name} were on the front foot from the first whistle, suffocating {loser.name} with relentless high pressing. The opening half set the tone — by the interval, the game was beyond any reasonable doubt. A blistering second-half display added further gloss, with {winner.name}'s attack finding the net at will while the defence remained watertight at the other end.",
        f"It took {winner.name} little time to establish a stranglehold. {loser.name} struggled to cope with the pace, intensity and tactical discipline of their opponents — conceding early and never finding the foothold needed to claw their way back. The second period was more of the same: a high-tempo press, quick transitions and ruthless finishing left {loser.name} shellshocked.",
        f"The tone was set within minutes. {winner.name} pressed high, won second balls and punished every lapse in concentration. For {loser.name}, there was no hiding place — their defensive shape crumbled under sustained pressure and their attack made almost no impression going forward. By full-time, the {score} scoreline barely told the full story.",
    ]

    goals_line = (
        f"A staggering {total} goals in total — {w} of them for {winner.name} — underlines just how complete a performance this was."
        if total >= 5
        else f"{total} goals, most of them carrying the same relentless purpose."
    )

    closers = [
        f"{goals_line} The {stage} has a new standard-setter, and {loser.name} will need serious reflection before their next fixture.",
        f"{winner.name} are not just competing in this {stage} — they are hunting. {loser.name} will hope this was an aberration. The numbers suggest otherwise.",
        f"{goals_line} {winner.name} send a warning to every other team in this {stage}. This was as close to perfection as it gets.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"


def _comfortable_win(winner, loser, w, l, total, stage, v) -> str:
    score = f"{w}–{l}"

    openers = [
        f"{winner.name} turned in a professional, measured performance to dismiss {loser.name} {score} in the {stage} — rarely flustered, rarely threatened, and ultimately never in danger of dropping points.",
        f"Calm, composed and fully in control. {winner.name}'s {score} victory over {loser.name} in the {stage} was the kind of win that speaks to a well-drilled unit operating with confidence.",
        f"There was never much doubt once {winner.name} clicked into gear. A {score} win over {loser.name} in the {stage} — convincing, clinical and built on a solid foundation of defensive discipline and attacking precision.",
    ]

    middles = [
        f"The first half saw {winner.name} grow into the match, gradually tightening their grip until {loser.name}'s defensive structure began to crack. The second half was where the match was won — incisive passing, intelligent movement and a cutting edge in front of goal that {loser.name} simply could not match. Some spirited pressing from {loser.name} came to nothing as {winner.name} held firm.",
        f"A cagey opening gave way to a display of growing authority from {winner.name}. Once they took the lead, the dynamic shifted entirely — {loser.name} were forced to overcommit forward, and {winner.name} exploited the resulting space with composure and efficiency. A textbook game-management performance in the {stage}.",
        f"There was no dramatic moment, no last-gasp drama — just a thorough job done by {winner.name}. They outworked {loser.name} across midfield, created the better chances and took them when they mattered. {loser.name} had isolated moments of promise but lacked the cutting edge to make them count.",
    ]

    closers = [
        f"Three points and a clean sheet of confidence for {winner.name}. The {stage} standings will make very pleasant reading in their camp tonight.",
        f"For {loser.name}, questions will need to be asked and answered before their next fixture. For {winner.name}, full momentum ahead in the {stage}.",
        f"Solid, efficient and effective. {winner.name} did not need to be brilliant today — they just needed to be better. And they were.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"


def _narrow_win(winner, loser, w, l, total, stage, v) -> str:
    score = f"{w}–{l}"

    openers = [
        f"The margins are razor-thin at this level, and {winner.name} found theirs just when it mattered most — a {score} victory over {loser.name} in the {stage} that will be celebrated and agonised over in equal measure on opposite sides of the dressing room.",
        f"Drama, tension and a defining moment of quality. {winner.name} edged out {loser.name} {score} in a {stage} encounter that balanced on a knife-edge from first whistle to last.",
        f"Not pretty, not comfortable — but absolutely crucial. {winner.name} claimed all three points from {loser.name} with a {score} win in the {stage} that was as tightly fought as any this competition has served up.",
    ]

    middles = [
        f"For long spells, {loser.name} looked every bit as dangerous as their opponents and will feel aggrieved to leave without at least a point. But football at this level rewards execution, and {winner.name} executed when it counted. Defensive resilience in the closing stages proved just as vital as the attacking moment that broke the deadlock — and {loser.name} ran out of time to respond.",
        f"This was a match where the smallest detail separated two very evenly matched sides. Both teams created opportunities; both had spells of pressure and spells of uncertainty. {winner.name} were marginally more composed in the decisive moments, and in a match this tight, that marginal difference turned out to be everything. {loser.name} pushed until the final whistle — it simply wasn't enough.",
        f"There were spells where {loser.name} looked capable of turning the game entirely on its head, and spells where {winner.name} threatened to put it to bed comfortably. Neither scenario fully materialised. Instead, a single goal separated the sides in a contest that refused to give either team an easy answer until the very end.",
    ]

    closers = [
        f"Three points for {winner.name}. One very hard lesson for {loser.name}. That is {stage} football — unforgiving, dramatic, and never dull.",
        f"{winner.name} exhale. {loser.name} reflect. Both will know they could have been sitting in the other's position tonight. The {stage} continues to deliver.",
        f"A narrow win, but no less legitimate for it. {winner.name} take the points and the momentum. {loser.name} must regroup — and fast.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"


# ── draw dispatchers ──────────────────────────────────────────────────────────

def _draw(team_a, team_b, score, total, stage, v) -> str:
    if score == 0:
        return _goalless_draw(team_a, team_b, stage, v)
    if total >= 4:
        return _high_scoring_draw(team_a, team_b, score, total, stage, v)
    return _standard_draw(team_a, team_b, score, stage, v)


def _goalless_draw(team_a, team_b, stage, v) -> str:
    openers = [
        f"A goalless draw in the {stage} — the scoreboard blank, but the battle between {team_a.name} and {team_b.name} anything but. Ninety minutes of chess between two well-organised sides who refused to blink.",
        f"Hard work, discipline and no goals. {team_a.name} and {team_b.name} played out a 0–0 stalemate in the {stage} that owed more to defensive excellence and tactical intelligence than any lack of ambition.",
        f"Nil-nil in the {stage}. A scoreline that tells only half the story — {team_a.name} and {team_b.name} produced a physically demanding, tactically absorbing contest in which both defences ultimately held firm.",
    ]

    middles = [
        f"Both sides were organised, compact and difficult to play through. Attempts came and went, crosses were cleared, and the goalkeeper on each end was forced into sharp saves on more than one occasion — but the decisive final ball, the decisive moment, simply never arrived. The tension was palpable throughout.",
        f"Credit where it is due: both defences were outstanding. Midfield battles were fierce and unrelenting, and what the match lacked in goals it more than compensated for in effort, physicality and competitive edge. Neither manager could realistically complain about the result, even if both will know chances were left on the table.",
        f"Neither team could find the final pass, the perfectly timed run, or the clinical touch needed to break the deadlock. Shots were blocked, headers drifted wide, and goalkeepers stood tall in moments that could have changed everything. A stalemate — fair, frustrating and absolutely typical of two evenly matched teams at this level.",
    ]

    closers = [
        f"A point each. Both {team_a.name} and {team_b.name} will feel they deserved more. But that is the brutal arithmetic of the {stage} — sometimes, none of it counts for anything without a goal.",
        f"Goalless, but not without drama. Both teams remain firmly in contention. The next fixture, and the one after that, will reveal far more.",
        f"No goals, no winner — but plenty of character from both sides. They walk away level, they depart frustrated, and the {stage} race remains beautifully open.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"


def _high_scoring_draw(team_a, team_b, score, total, stage, v) -> str:
    score_str = f"{score}–{score}"

    openers = [
        f"Breathtaking, relentless and utterly unforgettable. {team_a.name} and {team_b.name} served up a {score_str} thriller in the {stage} that had everything — goals, momentum swings, brilliance, and a final scoreline that did justice to neither side's attacking intent.",
        f"If you wanted drama, this was the fixture to be at. {team_a.name} and {team_b.name} could not be separated after a pulsating {score_str} draw in the {stage} that produced {total} goals and more twists than a tournament this intense deserves.",
        f"The {stage} rarely produces nights like this. {team_a.name} and {team_b.name} traded blows for ninety extraordinary minutes, scoring {total} goals in a {score_str} draw that had supporters on their feet from start to finish.",
    ]

    middles = [
        f"The match swung repeatedly from one end to the other — neither side content to hold what they had, neither willing to settle for less than victory. Every time one team edged ahead, the other responded with character and quality. Defences were stretched beyond their limits, goalkeepers were tested repeatedly, and the attacking play from both sides was a genuine spectacle.",
        f"Goals, momentum shifts and individual moments of brilliance — this match had the lot. Both teams will feel the sting of not converting their dominance into three points, but the {total} goals and the entertainment value were off the charts. The standard of football on display was remarkable for a contest that ultimately ended level.",
        f"Relentless attacking intent from both sides meant neither goalkeeper had a quiet evening. Each time one team threatened to put the game to bed, the other roared back with equal determination. By full-time, a draw was the honest verdict — though every supporter inside the stadium felt they had witnessed something very special.",
    ]

    closers = [
        f"A point each, but both managers will have mixed feelings. The {stage} rarely produces {total}-goal thrillers. The performance levels today demand more than a draw. Yet here we are.",
        f"One of the defining matches of the {stage}. Both teams showed quality, character and attacking brilliance. The standings reflect a single shared point — but the match itself was anything but ordinary.",
        f"A {score_str} draw that will be discussed long after this {stage} is settled. The football was superb. The scoreline was fair. The neutrals, at least, got everything they came for.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"


def _standard_draw(team_a, team_b, score, stage, v) -> str:
    score_str = f"{score}–{score}"

    openers = [
        f"{team_a.name} and {team_b.name} played out a {score_str} draw in the {stage} — a result that, on balance, accurately reflected the competitive equilibrium between two sides who cancelled each other out across the full ninety minutes.",
        f"Honours even in the {stage} as {team_a.name} and {team_b.name} shared the points in a {score_str} draw. Neither side could find the decisive edge in a match that ebbed and flowed without ever tipping decisively one way.",
        f"A {score_str} stalemate in the {stage} — and while the neutrals may have wanted more, this was a contest of real substance, even if the final scoreline suggests otherwise.",
    ]

    middles = [
        f"Both teams created chances and both defended with conviction. The game moved through phases — periods of {team_a.name} pressure, spells of {team_b.name} control, isolated moments of quality from either side that ultimately went unrewarded or were immediately cancelled out. A contest of physical intensity and fine margins.",
        f"The {stage} encounter was tight, tactical and punishing. Each time one side threatened to break through, the other responded with enough to keep things level. It was the kind of match where the margins between a {score_str} draw and a winner were measured in millimetres and milliseconds.",
        f"Midfield was where the game was won, lost and ultimately left undecided. Both teams competed for every second ball, every set piece, every transition. Individual quality surfaced in flashes — enough to keep the scoreline moving, not enough to separate the sides. In the end, a draw was the honest outcome.",
    ]

    closers = [
        f"A single point apiece. Both {team_a.name} and {team_b.name} will feel they left something on the pitch — but neither can claim they were robbed. The {stage} race rolls on.",
        f"Neither side will celebrate tonight, but neither was outplayed. The {stage} table reflects a shared point, and the next matches will tell us how meaningful this result turns out to be.",
        f"The draw keeps both teams honest in the {stage}. There are more chapters to be written — and the next ones may prove far more decisive.",
    ]

    return f"{openers[v]} {middles[v]} {closers[v]}"
