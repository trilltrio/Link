from build import quiz, field, typed, nextblock, E, LATER
from build import card as _card
from pages.common import head
card = lambda *a, **k: _card(*a, gate=True, **k)  # test opens after the lesson part
TITLE = 'Lesson 3 Messages Between AIs'
LESSON = 'l3'
PROTOCOL_VERSION = 'v1.3'

# live name placeholders, filled from card 3 by app.js
P = '<span data-name="planner">Planner</span>'
B = '<span data-name="builder">Builder</span>'
J = '<span data-name="proj">Bakery Site</span>'

RELAY = f'''<style>
.relay{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr) minmax(0,1fr);gap:clamp(10px,2vw,22px);align-items:center;background:#0c2a49;border:1px solid var(--line);border-radius:10px;padding:clamp(16px,3vw,28px)}}
.ai{{border:2px solid var(--sky);border-radius:10px;padding:14px;text-align:center;background:#0f3358}}
.ai small{{display:block;color:var(--mute);font-size:13px;font-weight:600}}
.ai b{{display:block;font-size:clamp(18px,2.4vw,24px);overflow-wrap:anywhere}}
.ai.two{{border-color:var(--pink);background:#2a1630}}
.you{{position:relative;text-align:center}}
.you::before,.you::after{{content:"";position:absolute;top:38%;width:clamp(8px,2vw,22px);height:2px;background:var(--sky)}}
.you::before{{left:calc(-1 * clamp(10px,2vw,22px))}}
.you::after{{right:calc(-1 * clamp(10px,2vw,22px));background:var(--pink)}}
.env{{background:var(--paper);color:#0a2540;border-radius:8px;padding:12px;text-align:left;font-size:14px;line-height:1.45;box-shadow:0 2px 0 #06192c;overflow-wrap:anywhere}}
.env .h{{display:block;font-weight:800;color:#b3003c;margin-bottom:4px}}
.you small{{display:block;color:var(--mute);font-size:13px;margin-top:8px;font-weight:600}}
@media(max-width:700px){{.relay{{grid-template-columns:minmax(0,1fr)}}.you::before,.you::after{{display:none}}}}
</style>
<div class="relay" role="img" aria-label="Two AIs, with you in the middle carrying one complete, addressed message between them">
<div class="ai"><small>AI 1 plans</small><b>{P}</b></div>
<div class="you"><div class="env"><span class="h">[PROJECT:{J}][TO:{B}][FROM:{P}][TYPE:request]</span>Full job: build the menu page.<br>Why: customers can't find prices.<br>Guardrails: free tools only.<br>Done looks like: loads on a phone.</div><small>You: copy, paste. Nothing else.</small></div>
<div class="ai two"><small>AI 2 builds</small><b>{B}</b></div>
</div>'''

TYPES = [('request', 'asking for work'), ('answer', 'replying to a question'), ('report', 'telling what got done'),
         ('question', 'stuck, needs one thing'), ('handoff', 'passing the work over, with everything needed'),
         ('decision_log', 'writing down what was decided, and why'), ('status_check', 'a quick where-it-stands, 3 short lines at most')]
TYPE_SIT = [('request', 'You want the other AI to start a job'), ('answer', 'Replying to something the other AI asked'),
            ('report', 'The builder says what it finished'), ('question', 'Stuck, and needs one thing to go on'),
            ('handoff', 'Passing the whole job over with everything needed'), ('decision_log', 'Writing down what was decided, and why'),
            ('status_check', 'A quick where-it-stands, 3 lines or less')]
SORT = [('locked', 'You already picked the colors. Nobody asks again.', 'LOCKED', 'decisions you already made'),
        ('built', 'The order form works', 'BUILT', 'what got built'),
        ('cut', 'Left out the blog page, it was not in the plan', 'CUT', 'what got left out, and why'),
        ('dnw', 'The test email never arrived', 'DID NOT WORK', 'what failed'),
        ('needs', 'Pick one of two photo styles', 'NEEDS YOU', 'what only you can decide'),
        ('prog', 'Halfway done, no blockers', 'CHECK: progress', 'where the work stands'),
        ('block', 'Stopped, waiting on the order email address', 'CHECK: blocker', 'something stopped, and why')]


def game(gid, title, pairs, left='Situation', right='Type'):
    """pairs: (key, left text, right label, right meaning). Tap left, then right; or drag."""
    js = ''.join(f'<button type="button" class="mjob" draggable="true" data-m="{k}" data-label="{E(t)}"><span>{E(t)}<small></small></span></button>' for k, t, _, _ in pairs)
    vs = ''.join(f'<button type="button" class="mvis" data-v="{k}" data-what="{E(w)}"><span>{E(l)}</span></button>' for k, _, l, w in sorted(pairs, key=lambda x: x[2]))
    return (f'<div class="try mgame" data-game="{gid}"><div class="tryhead">{E(title)}<span class="st"></span></div>'
            '<p class="q" style="font-weight:400">Tap one on the left, then the one on the right that fits it. On a computer you can also drag.</p>'
            f'<div class="match"><div class="mcols"><div><h4>{left}</h4>{js}</div><div><h4>{right}</h4>{vs}</div></div></div><p class="fb" aria-live="polite"></p></div>')


def box(bid, title, note=''):
    n = f'<p class="src">{note}</p>' if note else ''
    return f'<div class="copyhead"><b>{title}</b><button type="button" data-copy="{bid}">Copy</button></div>{n}<pre id="{bid}" class="tmpl"></pre>'


def body(v, vname):
    c1 = card(1, 'You are the messenger',
        '<p>Your AIs can\'t see each other. When one needs something from the other, you carry it: copy from one chat, paste into the other. That makes you the messenger.</p>'
        '<p>Work gets lost when the messenger retells the message. You shorten it, forget a detail, or paste it into the wrong chat, and the other AI works from half the story.</p>'
        '<p>The fix: your AI writes the whole message for the other AI. Your only job is copy and paste.</p>'
        '<div class="vs"><div class="bad"><b>Wrong: you retell it</b>Your planner says "Tell the builder to redo the menu page so prices show up top." You type "redo the menu." The builder never hears why, or which part.</div>'
        '<div class="good"><b>Right: you carry it whole</b>Your planner hands you the full message in a box. You tap Copy, paste it into the builder\'s chat. Done.</div></div>',
        quiz('l3q1', 'One AI has a message for the other. What is your job?', 'b', [
            ('a', 'Retell it in your own words so it is shorter', 'Shorter is how details get lost. The other AI works from half the story.'),
            ('b', 'Copy the full message the AI wrote and paste it, nothing else', 'You carry it whole, so nothing gets lost on the way.'),
            ('c', 'Remember the important parts and type them later', 'Memory drops details. That is the exact problem.'),
            ('d', 'Decide which parts the other AI really needs', 'The AI that wrote it already decided. Cutting parts is how work gets lost.')]))

    c2 = card(2, 'The paste-ready box',
        '<p>Every message for another AI goes in its own box: complete, ready to paste, with a Copy button. Even a one-line message.</p>'
        '<p>Your AI should never tell you in a sentence what to say to the other AI. A sentence makes you the writer again.</p>'
        '<p>Same for any short thing you have to type or paste somewhere else: a name, a file name, a link, a one-line command. Each one gets its own box, alone, with nothing else in it.</p>'
        f'<div class="vs"><div class="bad"><b>Wrong: a sentence</b>Plan\'s done. Now tell your builder to start the menu page and keep the colors we picked.</div>'
        f'<div class="good"><b>Right: a box</b>Plan\'s done. Paste this to {B}:<pre class="tmpl" style="margin-top:8px;font-size:14px">[PROJECT:{J}][TO:{B}][FROM:{P}][TYPE:request]\nFull job: build the menu page...</pre></div></div>',
        quiz('l3q2', 'Your AI ends with: "Now ask your builder to use the new logo." What should it have done?', 'c', [
            ('a', 'Nothing, that is clear enough', 'It made you write the message. Whatever you type is a retelling.'),
            ('b', 'Said it in capital letters so you notice it', 'Louder is not complete. You still have to write the message.'),
            ('c', 'Put the full message for the builder in its own box, ready to paste', 'Then you just copy and paste, and nothing gets lost.'),
            ('d', 'Sent it to the builder by itself', "It can't. Your AIs can't see each other. That's why you carry it.")]))

    types = ''.join(f'<tr><td>{t}</td><td>{E(w)}</td></tr>' for t, w in TYPES)
    c3 = card(3, 'The routing header',
        '<p>Every message to another AI starts with one line, like the address on an envelope:</p>'
        '<pre class="tmpl">[PROJECT:one project][TO:who gets it][FROM:who sent it][TYPE:what kind]</pre>'
        '<ul><li><b>PROJECT:</b> which project it is about. One project per message. Two projects means two messages.</li>'
        '<li><b>TO</b> and <b>FROM:</b> the names of your AIs.</li>'
        '<li><b>TYPE:</b> what kind of message it is. There are seven:</li></ul>'
        f'<div class="scroll"><table><tbody>{types}</tbody></table></div>',
        typed('Name your setup. The page builds your header.',
              field('l3_proj', 'Your project', 'One project. Example: Bakery Site.', 2, big=False, ph='Bakery Site'),
              field('l3_planner', 'Your first AI (it plans)', 'What you call it. Example: Claude, or Planner.', 2, big=False, ph='Planner'),
              field('l3_builder', 'Your second AI (it builds)', 'Example: ChatGPT, or Builder.', 2, big=False, ph='Builder'),
              extra='<p class="fb no" id="samename"></p>' + box('hdr', 'Your header', 'A request from your first AI to your second.')) +
        game('l3m1', 'Match: situation to TYPE', [(k, t, k, dict(TYPES)[k]) for k, t in TYPE_SIT]))

    c4 = card(4, 'Work orders',
        '<p>When a message gives the other AI work, everything under the header uses your brief fields from Lesson 2, in the same order every time:</p>'
        '<ol><li>Full job</li><li>Why</li><li>Guardrails</li><li>Done looks like</li></ol>'
        '<p>Same fields, same order, so the builder always knows where to look.</p>'
        f'<div class="vs"><div class="bad"><b>Wrong: a note</b>[PROJECT:{J}][TO:{B}][FROM:{P}][TYPE:request]<br>Make the menu page, thanks.</div>'
        f'<div class="good"><b>Right: the four fields</b>[PROJECT:{J}][TO:{B}][FROM:{P}][TYPE:request]<br>Full job: ...<br>Why: ...<br>Guardrails: ...<br>Done looks like: ...</div></div>',
        quiz('l3q4', 'Your planner is sending the builder a new job. What goes under the header?', 'b', [
            ('a', 'A short note: "Make the menu page."', 'No why, no limits, no way to check it. The builder guesses.'),
            ('b', 'Your four brief fields, in order: full job, why, guardrails, done looks like', 'Same fields, same order, every time.'),
            ('c', 'Whatever fields feel right this time', 'If the order changes, the builder has to hunt for each part.'),
            ('d', 'The whole chat so far', 'Too long, and the important parts get buried. The fields hold what matters.')]) +
        typed('Fill your work order. If you saved one in Lesson 2, it is already here.',
              field('l3_job', 'Full job', 'The whole outcome, not a step.', 8),
              field('l3_why', 'Why', 'What it is for, and the one result that matters.', 8),
              field('l3_guard', 'Guardrails', 'A few calm limits, and what to do if one is hit.', 8),
              field('l3_done', 'Done looks like', 'Checks the AI can run itself.', 8),
              extra='<p class="later" id="pulled"></p>' + box('womsg', 'Your work-order message', 'Header first, then the four fields.')))

    c5 = card(5, 'Planner and builder',
        '<p>Each project gets one planner and one builder.</p>'
        f'<ul><li><b>The planner ({P})</b> asks you the questions and makes the plan, including which tools to use. It looks for a free option first. If only a paid one makes sense, it brings it to you with the cost.</li>'
        f'<li><b>The builder ({B})</b> builds only what the plan says. It never asks you about customers, the offer, pricing, tools or priorities. Those questions go to the planner.</li></ul>'
        f'<p><b>When the builder gets stuck</b>, including when something turns out to cost money, it sends one message headed <b>QUESTION FOR {P}</b>. It says the question and what it blocks, then stops work on that part.</p>'
        '<div class="vs"><div class="bad"><b>Wrong: builder guesses</b>The builder asks you "Should I pay for this photo tool?" and keeps building around it.</div>'
        '<div class="good"><b>Right: one question, then stop</b>The builder sends the planner one QUESTION FOR message and stops that part. Everything else keeps going.</div></div>'
        + box('qmsg', 'Example: a blocked builder'),
        quiz('l3q5', 'Halfway through, your builder finds the plan needs a paid tool nobody mentioned. What does it do?', 'c', [
            ('a', 'Buys it. The job comes first.', 'Money is a planner question. The builder never decides tools or spending.'),
            ('b', 'Asks you which tool to use', 'Tools are planner questions. The builder never asks you about tools, pricing or priorities.'),
            ('c', 'Sends the planner one message headed "QUESTION FOR" with the question and what it blocks, then stops that part', 'One clear question to the planner, and nothing gets built on a guess.'),
            ('d', 'Skips it quietly and keeps going', 'Then the plan and the build no longer match, and nobody knows.')]))

    c6 = card(6, 'Locked, reports and status checks',
        '<p><b>LOCKED.</b> Every hand-off lists the decisions you already made under LOCKED. No AI reopens them or asks again. Only you can unlock one.</p>'
        '<p><b>Builder report.</b> When the builder reports back, it uses four parts:</p>'
        '<ul><li><b>BUILT:</b> what got built.</li><li><b>CUT:</b> what got left out, and why.</li><li><b>DID NOT WORK:</b> what failed.</li><li><b>NEEDS YOU:</b> anything only you can decide.</li></ul>'
        '<p><b>Status check.</b> A quick where-it-stands, with TYPE:status_check. Its second line is always:</p>'
        '<pre class="tmpl">CHECK: progress, blocker or health | the date | #its number today</pre>'
        '<ul><li><b>progress:</b> where the work stands. <b>blocker:</b> something stopped, and why. <b>health:</b> is a tool, file or AI working.</li>'
        '<li>Add the clock time only if the AI actually knows it. Never a guess.</li>'
        '<li>Each AI counts its own checks, per project, per day. A fresh chat starts at #1.</li>'
        '<li>Then 3 short lines at most. Anything longer is a report.</li></ul>'
        + box('repmsg', 'Example: a builder report') + '<div style="height:12px"></div>' + box('scmsg', 'Example: a status check'),
        game('l3m2', 'Match: where does it go?', SORT, left='What happened', right='Where it goes'))

    c7 = card(7, 'Send your first message',
        '<p>Two steps. First, give both AIs the same rules, so the second one knows how to answer. Then write one real message from one of your AIs to the other.</p>'
        '<ol><li>Copy your rules block below.</li><li>Paste it into <b>each</b> AI where it keeps standing instructions (project instructions, custom instructions, or a CLAUDE.md file).</li>'
        '<li>Open the test and write your message.</li></ol>'
        + box('rules', 'Your rules block', 'Built with your names from card 3. The same block goes into both AIs.'),
        '<div class="try msgcheck" id="msgcheck"><div class="tryhead">Try it now<span class="st">Write, then check</span></div>'
        f'<p class="q">Write a real message from one of your AIs to the other, about a real job. The page checks it.</p>{LATER}'
        '<button type="button" id="starthdr" class="retake" style="margin:8px 0">Start with my header</button>'
        '<textarea id="l3msg" rows="8" style="min-height:170px" placeholder="[PROJECT:...][TO:...][FROM:...][TYPE:...]&#10;Your message here"></textarea>'
        '<button type="button" id="checkmsg" class="starttest">Check my message</button>'
        '<ul class="checks" id="checks" aria-live="polite"></ul>'
        '<div class="copyhead" style="margin-top:12px"><b>Your message, in its own box</b><button type="button" id="copymsg" disabled>Copy</button></div>'
        '<pre id="finalmsg" class="tmpl locked">Pass the check to unlock this box.</pre>'
        '</div>'
        '<div id="sendstep" class="shut">'
        '<div class="sample" style="margin-top:14px"><b>Now send it</b>Paste it into the chat of the AI named in TO, the one you already gave your rules block. Read its reply.</div>' +
        quiz('l3q7', 'Did it reply in the right format? (header first, all four tags, the right TYPE)', 'yes', [
            ('yes', 'Yes', 'Your two AIs can now pass work through you without losing any of it.'),
            ('no', 'No', 'Most misses mean that AI does not have the rules yet. Paste your rules block into its standing instructions, start a fresh chat, send the message again, then come back.')],
            head='Try it now (yes or no)') + '</div>')

    top = head(v, vname, 3, 'Lesson 3: messages between your AIs', 7, RELAY, [
        ('What it is', 'One fixed format for every message one AI sends another, with you carrying it.'),
        ('Why it matters', 'Work gets lost when you retell a message in your own words.'),
        ('What to do', 'Give both AIs one rules block, then send your first message.'),
        ('How you know', 'The second AI replies in the same format, first try.')])
    return top + f'''<section class="band alt">
<div class="wrap">
<h2>Unlock the lesson</h2>
<p class="hint">Each card has a learning part, then a test that opens when you are ready. Pass all seven to unlock what you built.</p>
<div class="soundbar"><button type="button" id="soundtoggle" aria-pressed="true">Sound: on</button><span class="src">Read aloud on every card, and a chime for each answer.</span></div>
<div class="locks" id="locks">
{c1}{c2}{c3}{c4}{c5}{c6}{c7}
</div>
{nextblock('finish.html', 'See what you built', 'Platinum: Lesson 3 complete.')}
<p class="src" style="margin-top:22px">Built from the Inter-Agent Communication protocol, {PROTOCOL_VERSION}.</p>
</div>
</section>'''
