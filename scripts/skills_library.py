"""Build the skills reading workspace and original vector concept sketches."""
import html
import json
import zipfile
from pathlib import Path
from agent_resources import render_agent_instructions

ROOT = Path(__file__).resolve().parents[1]


def concept_image(item):
    """Original, code-native wireframes; all meaningful content has a text caption."""
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="520" viewBox="0 0 960 520" role="img" aria-labelledby="title desc">',
             f'<title id="title">{html.escape(item["project"])}</title><desc id="desc">{html.escape(item["concept"])}</desc>',
             '<rect width="960" height="520" fill="#dce7f2"/>',
             '<path d="M24 68H936V496H24Z" fill="#fff" stroke="#8499b0" stroke-width="2"/>']

    def text(x, y, value, size=22, color='#152d48', serif=False):
        parts.append(f'<text x="{x}" y="{y}" font-family="{ "Georgia,serif" if serif else "system-ui,sans-serif"}" font-size="{size}" fill="{color}">{html.escape(value)}</text>')

    def line(x, y, end, color='#c5d1df'):
        parts.append(f'<path d="M{x} {y}H{end}" stroke="{color}" stroke-width="2"/>')

    def box(x, y, w, h, fill='#edf1f6'):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#8499b0"/>')

    def writing(x, y, w, label, hint):
        text(x, y, label, 23)
        text(x, y+36, hint, 19, '#3c546c')
        line(x, y+64, x+w)
        line(x, y+93, x+w-35)

    text(24, 44, item['project'], 30, serif=True)
    slug=item['slug']
    if slug == 'sift-approach':
        box(24,68,230,428,'#edf1f6')
        for i,s in enumerate(['Stop','Investigate','Find coverage','Trace']):
            if i==0:box(24,88,230,60,'#dce7f2')
            text(48,128+i*76,f'{i+1}. {s}',23)
        writing(294,122,594,'What claim are you checking?','Write the exact claim here.')
        writing(294,290,594,'Pause before deciding','What was your first reaction?')
        text(294,465,'Keep notes     /     Continue to Investigate',20,'#1c528d')
    elif slug == 'prism-thinking':
        for i,s in enumerate(['Patterns','Reasoning','Ideas','Situation','Methods']):
            text(47+i*178,112,s,22,'#1c528d')
        line(48,136,912,'#8499b0')
        writing(60,186,820,'Your observation','What do you notice?')
        writing(60,350,820,'Go a little deeper','What evidence supports your explanation?')
    elif slug == 'outline-helper':
        parts.append('<path d="M470 92V398" stroke="#8499b0" stroke-width="2"/>')
        writing(52,122,378,'Source notes','Paste nonconfidential sample notes.')
        text(510,122,'Traditional outline',24)
        for i,(x,s) in enumerate([(510,'I. Meeting context'),(540,'A. Purpose'),(510,'II. Discussion'),(540,'A. Key topic'),(570,'1. Supporting detail')]):text(x,174+i*42,s,22)
        line(52,410,908)
        text(52,450,'Next steps',23)
        text(258,450,'Owner: Unassigned     /     Deadline: Not specified',20,'#3c546c')
    elif slug == 'quadrant-notes':
        parts.append('<path d="M480 92V460M48 280H912" stroke="#8499b0" stroke-width="2"/>')
        for x,y,label,hint in [(56,122,'Main ideas','Which ideas matter most?'),(510,122,'Supporting details','What evidence supports them?'),(56,322,'Personal connections','This reminds me of…'),(510,322,'Summary and synthesis','How do the ideas fit together?')]:writing(x,y,375,label,hint)
    elif slug == 'ai-citation-assistant':
        box(24,68,390,428,'#edf1f6')
        text(52,120,'Source details',24)
        for i,s in enumerate(['Source type','Author or organization','Title','Style and edition','DOI or stable URL']):
            text(52,165+i*60,s,20);line(52,181+i*60,378)
        writing(454,122,430,'Citation draft','Verify style rules before formatting.')
        writing(454,300,430,'AI-use disclosure','Include only actions that occurred.')
        text(454,465,'Missing details stay visible.',20,'#1c528d')
    elif slug == 'vocabulary-enhancement':
        text(54,120,'Word + intended meaning',25)
        line(54,150,902)
        for i,s in enumerate(['Introduce','Show meaning','Use in context','New application']):
            x=54+i*216
            box(x,190,198,150,'#edf1f6')
            text(x+12,223,str(i+1),24,'#1c528d')
            text(x+12,313,s,18)
        text(54,390,'Explain it without your notes.',25)
        text(54,435,'Retrieval exit ticket + teacher preparation notes',21,'#3c546c')
    elif slug == 'freewriting-coach':
        text(56,120,'FLOW',26,'#1c528d')
        text(635,120,'05:00    Pause    Finish',23)
        line(56,148,900)
        text(56,193,'The door opened and…',28,serif=True)
        for y,end in [(250,870),(292,900),(334,740)]:line(56,y,end)
        parts.append('<path d="M56 367V399" stroke="#1c528d" stroke-width="3"/>')
        text(56,455,'Keep ideas moving. Reflect when you choose to finish.',22,'#3c546c')
    elif slug == 'compare-options':
        text(52,120,'What must this option do?',24)
        text(52,160,'Must-haves first. Preferences next.',21,'#3c546c')
        for i,row in enumerate([['Criterion','Option A','Option B'],['Time available','Evidence needed','Evidence needed'],['Device access','Unknown','Unknown'],['Small trial','Plan a test','Plan a test']]):
            y=218+i*56
            for j,value in enumerate(row):text(52+j*290,y,value,21,'#1c528d' if i==0 else '#152d48')
            line(52,y+18,908)
        text(52,465,'What unknown could change your choice?',23)
    elif slug == 'build-texas-classroom-crosswalk':
        headings=['Program connection','Classroom example','What to document']
        for x, width, heading in zip((48,288,588),(240,300,324),headings):
            box(x,102,width,56,'#dce7f2')
            text(x+14,137,heading,21)
            for y in (158,258,358):
                box(x,y,width,100,'#fff')
                line(x+14,y+36,x+width-24)
                line(x+14,y+65,x+width-58)
    elif slug == 'audiobook-maker':
        text(48,112,'Prepare the text. Check it. Then listen.',27)
        box(48,142,410,220,'#edf1f6')
        box(502,142,410,220,'#edf1f6')
        text(70,180,'Source chapter',24,'#1c528d')
        text(524,180,'Listening edition',24,'#1c528d')
        for y in (220,255,290):
            line(70,y,430)
            line(524,y,884)
        text(70,335,'Prose + notes + captions',21)
        text(524,335,'Clean text + mapped notes',21)
        line(48,394,912)
        text(48,430,'Chapter text → Local voice → WAV → MP3 / M4B',25)
        text(48,470,'Keep originals. Review every change. Pilot the voice.',21,'#3c546c')
    elif slug == 'webdecks':
        box(48,112,470,264,'#152d48')
        text(74,166,'One clear idea per slide',28,'#fff',True)
        for y in (218,254,290):line(74,y,460,'#8499b0')
        box(550,112,362,264)
        text(572,150,'Presenter view',24,'#1c528d')
        box(572,172,150,84,'#dce7f2');box(740,172,150,84,'#dce7f2')
        text(584,204,'Current',20);text(754,204,'Next',20)
        text(572,292,'Speaker notes',22)
        text(572,338,'A−   A+   /   Timer',22)
        text(48,430,'Project · Present · Read on a phone · Print',25)
        text(48,470,'Keep the notes, controls, and reading layout together.',21,'#3c546c')
    elif slug == 'website-analytics-check':
        text(56,119,'Workshop signup · Sample test',28,serif=True)
        box(54,149,850,61,'#dce7f2')
        for x,label in [(74,'Visitor action'),(489,'New seats'),(720,'Total seats')]:
            text(x,188,label,22,'#1c528d')
        for i,(step,added,total) in enumerate([
            ('Leave a required field blank','0','0'),
            ('Complete registration','1','1'),
            ('Reload the confirmation','0','1')
        ]):
            y=255+i*68
            text(74,y,step,23)
            text(534,y,added,25)
            text(769,y,total,25,'#12665c')
            line(54,y+21,904)
        text(74,462,'One saved record means one reserved seat.',26,'#12665c')
    elif slug == 'daily-website-brief':
        text(56,119,'Confirmed signups · Sample workshop',28,serif=True)
        line(56,147,903)
        for i,(label,n) in enumerate([('Last Thursday',2),('Yesterday',4)]):
            y=177+i*67
            text(55,y+26,label,23)
            box(292,y,n*129,34,'#1c528d' if i==0 else '#12665c')
            text(309+n*129,y+26,str(n),26)
        text(56,340,'Registration list',22,'#3c546c')
        text(350,340,'Two more signups',24)
        text(56,387,'Traffic source',22,'#3c546c')
        text(350,387,'Still processing',24,'#86341d')
        box(54,416,850,61,'#e5f5ee')
        text(74,455,'Next step · Check referrals when the report is complete.',23,'#165944')
    elif slug == 'life-business-dashboard':
        text(56,122,'Today',32,serif=True)
        text(552,122,'Weekly progress',32,serif=True)
        line(56,142,904)
        for i,(label,value) in enumerate([('Daily tasks','Done · Send the outline'),('Projects','Family literacy night'),('Finances','Net cash   $375')]):
            y=186+i*104
            text(56,y,label,20,'#376177')
            text(56,y+35,value,25)
        for i,(label,n,total) in enumerate([('Workshops booked',2,4),('Writing days',2,3),('Tasks completed',4,5)]):
            y=187+i*104
            text(552,y,label,21)
            text(828,y,f'{n} of {total}',20)
            box(552,y+17,350,16)
            box(552,y+17,350*n/total,16,'#12665c')
    elif slug == 'illustrated-field-guide':
        text(60,122,'1. Why does one half equal two fourths?',34,serif=True)
        line(60,144,895)
        for y,n in [(168,2),(239,4)]:
            for j in range(n):
                box(145+j*640//n,y,640//n,54,'#24384c' if j<n//2 else '#fff')
            text(810,y+37,f'{n//2}/{n}',27)
        line(60,321,895)
        text(60,365,'Same whole, same amount',27,serif=True)
        text(60,407,'Both shaded parts end at',23)
        text(60,442,'the same point.',23)
        parts.append('<path d="M478 342V465" stroke="#8499b0" stroke-width="2"/>')
        text(510,362,'TRY IT',21)
        text(510,397,'1   Draw a strip of eighths.',21)
        text(510,429,'2   Shade the same amount.',21)
        text(510,461,'3   Explain the match.',21)
    elif slug == 'write-with-a-clear-voice':
        text(54,127,'What does the evidence support?',32,serif=True)
        box(54,158,850,99)
        text(78,194,'DRAFT',19,'#86341d')
        text(78,234,'Everyone learned more.',27)
        box(54,277,850,105,'#e5f5ee')
        text(78,314,'REVISION',19,'#165944')
        text(78,353,'Three teachers showed us how they organize ideas.',26)
        text(54,430,'What would you need to see before claiming',24)
        text(54,464,'that learning improved?',24)
    elif slug == 'android-release-audit':
        text(48,112,'Review the bytes you intend to publish.',27)
        box(48,148,330,206)
        text(68,188,'Signed APK / AAB',25,'#1c528d')
        for y,label in [(232,'Package + version'),(274,'SHA-256 + signer'),(316,'Installed task evidence')]:text(68,y,label,21)
        box(410,148,502,206,'#fff')
        text(432,188,'Ten-domain evidence ledger',25,'#1c528d')
        for y,label in [(232,'Pass: supported by evidence'),(274,'Conditional: gap or prerequisite'),(316,'Fail: demonstrated blocker')]:text(432,y,label,21)
        line(48,394,912)
        text(48,430,'Release  /  Conditional  /  Hold',26)
        text(48,470,'A local pass is not Google approval.',22,'#3c546c')
    elif slug == 'go-app-builder':
        text(48,112,'A shared Go/Wails core. Platform-aware adapters.',27)
        box(212,142,536,64,'#dce7f2')
        text(250,182,'Go + Wails logic & portable formats',24)
        for i,(label,detail) in enumerate([
            ('Windows','Wails + runtime'),('macOS','Wails + signing'),
            ('Linux','Wails + libraries'),('Android','APK/AAB + SAF'),
            ('iOS','Xcode + sandbox'),('Browser','Wasm + fallback')
        ]):
            x=42+i*148
            parts.append(f'<path d="M480 206V224H{x+68}V246" fill="none" stroke="#8499b0" stroke-width="2"/>')
            box(x,246,136,110)
            text(x+10,281,label,20,'#1c528d')
            text(x+10,320,detail,15)
        line(48,394,912)
        text(48,430,'Open · work · cancel · save · clear',25)
        text(48,470,'Verify the installed artifact and every offline claim.',21,'#3c546c')
    else:
        text(52,122,'Keep the claim beside its evidence.',26)
        rows=[['Original claim','Source + location','Finding'],['Claim one','Add evidence','Unresolved'],['Claim two','Add evidence','Unresolved']]
        for i,row in enumerate(rows):
            y=194+i*65
            for j,value in enumerate(row):text(52+j*290,y,value,22,'#1c528d' if i==0 else '#152d48')
            line(52,y+22,908)
        writing(52,402,830,'Next verification action','What would resolve the uncertainty?')
    parts.append('</svg>')
    path=ROOT/'assets/skills'/f'{slug}.svg'
    path.write_text('\n'.join(parts)+'\n')


def render_skills(md):
    items=sorted(json.loads((ROOT/'skills/catalog.json').read_text()), key=lambda item: item['title'].casefold())
    intro=(ROOT/'supplementals/REUSABLE_SKILLS.md').read_text().split('\n',1)[1]
    intro,howto=intro.split('## From instructions to a working tool',1)
    opening=md.render(intro)
    help_text=md.render('## From instructions to a working tool'+howto)
    links=[];panels=[]
    for item in items:
        slug=item['slug'];e=lambda value:html.escape(value,quote=True)
        if item.get('hero'):
            art=next(p for p in json.loads((ROOT/'assets/skills/heroes/PROMPTS.json').read_text()) if p['slug']==slug)
            image=item['hero'];width=art['width'];height=art['height'];alt=item['hero_alt']
            caption=f'Concept artwork: {item["title"]}. An illustration of the workflow, not a working application.'
        else:
            concept_image(item)
            image=f'assets/skills/{slug}.svg';width=960;height=520;alt=item['concept']
            caption=f'Concept sketch: {item["project"]}. A possible interface, not a working app.'
        raw=(ROOT/'skills'/slug/'SKILL.md').read_text()
        prompt=(ROOT/'skills'/slug/'PROJECT_PROMPT.md').read_text()
        search_text=' '.join(item[field] for field in ['title','category','summary'])
        links.append(f'<li data-skill-entry><a href="#{slug}" data-skill-link="{slug}" data-skill-search="{e(search_text)}"><span>{e(item["title"])}</span><small>{e(item["category"])}</small></a></li>')
        origin=f'{e(item["origin"])} · <a href="../skills/SOURCES.md">Sources &amp; reuse</a>'
        if item.get('source'):
            source_label=item.get('source_label','Upstream skill (CC0)')
            origin+=f' · <a href="{e(item["source"])}">{e(source_label)}</a>'
        if item.get('credit'):origin+=f' · {e(item["credit"])}'
        reference_labels={'wails':'Go/Wails','android':'Android','ios':'iOS','validation-release':'validation and release'}
        references=''.join(
            f'<a href="../skills/{slug}/{e(file)}">Read {e(reference_labels.get(Path(file).stem,Path(file).stem.replace("-", " ")))}</a>'
            for file in item.get('support_files',[]) if file.startswith('references/')
        )
        app_link=f'<a href="{e(item["app_url"])}">{e(item.get("app_label","Open companion app"))}</a>' if item.get('app_url') else ''
        skill_bundle=''
        if item.get('bundle'):
            bundle_path=ROOT/item['bundle']
            bundle_path.parent.mkdir(parents=True,exist_ok=True)
            with zipfile.ZipFile(bundle_path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
                for file in dict.fromkeys(['SKILL.md','PROJECT_PROMPT.md',*item.get('support_files',[])]):
                    info=zipfile.ZipInfo(f'{slug}/{file}',date_time=(1980,1,1,0,0,0))
                    info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
                    archive.writestr(info,(ROOT/'skills'/slug/file).read_bytes())
            skill_bundle=f'<a href="../{e(item["bundle"])}" download>Download complete skill ZIP</a>'
        panels.append(f'''<article class="skill-panel" id="{slug}" data-skill-panel>
<h2 class="skill-title" id="{slug}-title" tabindex="-1">{e(item['title'])}</h2>
<a class="skill-browse-return" href="#skill-browser" hidden>Browse skills</a>
<p class="skill-summary">{e(item['summary'])}</p><p class="meta">{origin}</p>
<div class="skill-actions"><button type="button" class="button" data-skill-copy="{slug}-raw" data-copy-label="Skill">Copy skill</button><a href="../skills/{slug}/SKILL.md" download>Download SKILL.md</a>{skill_bundle}{app_link}<a href="#{slug}-file">Read full skill</a>{references}<span class="skill-status" role="status"></span></div>
{render_agent_instructions(slug,level=3)}
<figure class="skill-concept"><a href="../{image}"><img src="../{image}" alt="{e(alt)}" width="{width}" height="{height}" loading="lazy"></a><figcaption>{e(caption)}</figcaption></figure>
<section class="skill-prompt" aria-labelledby="{slug}-project"><h3 id="{slug}-project">Turn this skill into a project</h3>
<p>Copy this prompt with the skill and the relevant VCC instruction files. Adapt the audience and subject before building.</p>
<label for="{slug}-prompt">Project prompt</label><textarea id="{slug}-prompt" readonly rows="12" spellcheck="false">{e(prompt)}</textarea>
<pre class="skill-print-source">{e(prompt)}</pre><div class="skill-actions"><button type="button" class="button secondary" data-skill-copy="{slug}-prompt" data-copy-label="Project prompt">Copy project prompt</button><a href="../skills/{slug}/PROJECT_PROMPT.md" download>Download prompt</a><span class="skill-status" role="status"></span></div></section>
<section class="skill-source" aria-labelledby="{slug}-file"><h3 id="{slug}-file">Full skill file</h3><label for="{slug}-raw">{slug}/SKILL.md</label><textarea id="{slug}-raw" readonly rows="18" spellcheck="false">{e(raw)}</textarea><pre class="skill-print-source">{e(raw)}</pre><p class="meta">Read or select the full Markdown here. The Copy skill button copies the entire file.</p></section>
</article>''')
    content=f'''<main class="wrap skills-page" id="main"><header class="skills-intro"><div class="skills-intro-copy"><h1>Reusable skills</h1>{opening}</div>
<img class="skills-intro-art" src="../assets/skills/library-intro.webp" alt="Instruction sheets unfold from a navy toolbox into a small browser window beside a pencil and gold gear" width="800" height="600">
<details class="skills-help"><summary>How to use these skills and prompts</summary>{help_text}</details></header>
<div class="skills-layout" data-skills><aside class="skills-sidebar" aria-label="Skill browser"><details class="skills-sidebar-inner" id="skill-browser" open><summary>Browse {len(items)} skills</summary><div class="skill-browser-body">
<p class="skill-bundle"><a href="../downloads/reusable-skills.zip" download>Download all {len(items)} skills</a></p>
<div class="skill-filter" hidden><label for="skill-search">Find a skill</label><input id="skill-search" type="search" placeholder="Try writing or evidence" autocomplete="off"><button class="skill-clear" type="button">Clear search</button><p class="meta" id="skill-count" role="status">{len(items)} skills</p></div>
<nav aria-label="Reusable skills" tabindex="0"><ul>{''.join(links)}</ul></nav><p class="skill-empty" hidden>No matching skills. Clear the search to see all {len(items)}.</p>
</div></details></aside>
<div class="skills-workspace">{''.join(panels)}</div></div></main>'''
    paths=sorted((ROOT/'skills').rglob('*'))+sorted((ROOT/'assets/skills').rglob('*'))+[ROOT/'supplementals/REUSABLE_SKILLS.md']
    with zipfile.ZipFile(ROOT/'downloads/reusable-skills.zip','w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for path in paths:
            if not path.is_file():continue
            info=zipfile.ZipInfo('vcc/'+path.relative_to(ROOT).as_posix(),date_time=(1980,1,1,0,0,0))
            info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            archive.writestr(info,path.read_bytes())
    return content
