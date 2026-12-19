#!/usr/bin/env python3
"""Premium pass (Dec 2026): v2 themes for Green Threshold, Midnight Lanterns and Moon Cradle.
Shared component layer from festive_themes.base(); each design adds its own signature block ('S ' = its selector).
v1 stylesheets are kept beside them as theme-v1.css. Run: python3 scripts/premium_themes.py
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from festive_themes import base

ROOT = Path(__file__).resolve().parent.parent / 'public/engine/templates'
T = {}

# ───────── Green Threshold v2 — The Architect's Drawing ─────────
GT = '/engine/templates/green-threshold-housewarming-001/assets'
T['green-threshold-housewarming-001'] = (dict(
    title='Green Threshold v2', concept='The Architect’s Drawing: drafting paper, an ink elevation of the new home, title blocks, numbered notes and an architect’s stamp',
    typenote='Newsreader (editorial serif) + IBM Plex Mono (annotations) + Tiro Devanagari (blessings)',
    bg='#F6F1E6', card='#FBF8F1', ink='#2F3A33', muted='#5E6B61', title_c='#22302A', accent='#B5532E', accent_ink='#9A4424', soft='#E8EFE4',
    display='"Newsreader",Georgia,serif', body='"Newsreader",Georgia,serif', ui='"IBM Plex Mono",ui-monospace,monospace', fs='1.1rem', dw=400,
    inv_bg='linear-gradient(rgba(76,122,69,.09) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(76,122,69,.09) 1px,transparent 1px) 0 0/24px 24px,#F6F1E6',
    badge='rgba(34,48,42,.88)', badge_ink='#F6F1E6', card_shadow='0 0 0 1.5px rgba(47,58,51,.55)',
    field='#FFFFFF', field_ink='#22302A', line='rgba(47,58,51,.4)', btn='#22302A', btn_ink='#F6F1E6', radius='0'),
r"""
S .eyebrow{font-size:.66rem;letter-spacing:.2em;color:#4C7A45}
S .eyebrow::before{content:"— ";color:#B5532E}
S .sec-title{font-weight:300;letter-spacing:-.01em}
S .orn svg{display:none}
S .orn::before{content:"";display:block;width:120px;height:9px;margin:0 auto;border-left:1px solid #B5532E;border-right:1px solid #B5532E;background:linear-gradient(#B5532E,#B5532E) center/100% 1px no-repeat}
/* cover: an asymmetric drawing sheet — sheet label, oversized name set left, the elevation along the ground line */
S .sec-cover{min-height:100svh;padding:14px;background:#F6F1E6}
S .cover-inner{position:relative;min-height:calc(100svh - 28px);display:block;max-width:none;padding:clamp(56px,9svh,84px) 24px calc(min(44vw,250px) + 70px);text-align:left;
  border:1.5px solid rgba(47,58,51,.6);box-shadow:inset 0 0 0 4px #F6F1E6,inset 0 0 0 5px rgba(47,58,51,.3);
  background:url(GT/facade.svg) center bottom 46px/min(92%,520px) auto no-repeat,
    linear-gradient(rgba(76,122,69,.1) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(76,122,69,.1) 1px,transparent 1px) 0 0/24px 24px,#F6F1E6}
S .cover-inner::before{content:"SHEET 01 · GRIHA PRAVESH";position:absolute;left:24px;top:24px;font:500 .62rem/1 var(--ui-font);letter-spacing:.2em;color:#4C7A45}
S .cover-inner::after{content:"";position:absolute;left:14px;right:14px;bottom:44px;border-top:1.5px solid rgba(47,58,51,.6)}
S .cover-content{display:flex;flex-direction:column;align-items:flex-start;gap:4px;width:100%}
S .cover-heading{order:-1;margin:0;font-family:var(--ui-font);font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;color:#5E6B61;max-width:30ch}
S .cover-names{align-items:flex-start;margin:10px 0 4px;font-family:var(--serif);font-weight:300;--nm:clamp(3rem,14vw,5.4rem);font-size:var(--nm);line-height:.94;letter-spacing:-.02em;color:#22302A;text-align:left}
S .cover-sub{margin:0;font-family:var(--serif);font-style:italic;font-size:1.35rem;color:#B5532E}
S .cover-content .orn{display:none}
S .cover-msg{margin:10px 0 0;max-width:24ch;font-size:1.05rem;color:#2F3A33}
S .cover-date{margin:16px 0 0;padding:4px 0 4px 14px;border-left:2px solid #B5532E;font-family:var(--ui-font);font-size:.82rem;font-weight:500;letter-spacing:.1em;text-transform:uppercase;color:#22302A}
S :is(.cover-time,.cover-city){margin:0;padding-left:16px;font-family:var(--ui-font);font-size:.74rem;letter-spacing:.08em;color:#5E6B61}
S .sec-cover .cal-links,S .sec-cover .scroll-cue{display:none}
/* invitation: a title block */
S .invite-card{text-align:left;padding:0;background:#FBF8F1}
S .invite-card .arch-frame,S .invite-card>svg{display:none}
S .invite-in{display:grid;padding:0}
S .invite-in>*{margin:0;padding:12px 18px;border-bottom:1px solid rgba(47,58,51,.3)}
S .invite-in>*:last-child{border-bottom:0}
S .invite-blessing{font-family:"Tiro Devanagari Hindi",serif;color:#9A4424;text-align:center}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:#4C7A45}
S .invite-hosts{font-weight:400}
S .invite-msg{font-family:var(--serif);font-style:italic;text-transform:none;letter-spacing:0;font-size:1.05rem;color:#5E6B61}
S .invite-card .orn{display:none}
/* countdown: figures on a measuring tape */
S .cd-minimal{padding:18px 0 22px;border:0;background:linear-gradient(90deg,rgba(47,58,51,.5) 1px,transparent 1px) 0 100%/12px 8px repeat-x,linear-gradient(90deg,rgba(47,58,51,.7) 1px,transparent 1px) 0 100%/60px 14px repeat-x;border-bottom:1px solid rgba(47,58,51,.6)}
S .cd-minimal b{font-family:var(--serif)!important;font-weight:300!important;color:#22302A!important;font-size:clamp(1.6rem,6.6vw,2.4rem)!important}
S .cd-minimal{flex-wrap:nowrap!important}
S .cd-minimal .cd-cell{padding:0 6px!important}
S .cd-minimal .cd-cell>span{font-family:var(--ui-font)!important;font-size:.62rem!important;letter-spacing:.16em;text-transform:uppercase;color:#4C7A45}
/* programme: numbered like a drawing legend */
S .ev-list{counter-reset:ev}
S .ev-list::before{border-left:1px dashed rgba(47,58,51,.5)}
S .ev-mark .rose{display:none}
S .ev{counter-increment:ev}
S .ev-mark::before{content:counter(ev,decimal-leading-zero);display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#F6F1E6;box-shadow:inset 0 0 0 1.5px #22302A;font:600 .68rem/1 var(--ui-font);color:#22302A}
S .ev-body h3{font-weight:400}
S .ev-date{color:#4C7A45}
/* venue & notes: crop marks and numbered notes */
S .vn-card{border-radius:0;position:relative}
S .vn-map-box{border-radius:0}
S .info-list{counter-reset:note}
S .info-item{counter-increment:note;border-radius:0;position:relative;padding-top:34px;text-align:left;background:#FBF8F1}
S .info-item::before{content:"NOTE " counter(note,decimal-leading-zero);position:absolute;left:14px;top:12px;font:600 .6rem/1 var(--ui-font);letter-spacing:.16em;color:#B5532E}
S .info-ico{background:transparent;box-shadow:inset 0 0 0 1px rgba(47,58,51,.4);color:#22302A;border-radius:0}
S :is(.fam-m,.fam-msg,.fam-hosts){font-family:var(--serif)}
/* reply: the architect's stamp */
S .rsvp-seal{width:142px;height:142px;border-radius:50%;background:transparent;transform:rotate(-8deg);box-shadow:inset 0 0 0 2px #B5532E,inset 0 0 0 7px #F6F1E6,inset 0 0 0 8px #B5532E}
S .rsvp-seal span{color:#B5532E;font-family:var(--ui-font);letter-spacing:.26em}
/* closing: the kalash at the threshold */
S .sec-closing{max-width:none;padding-top:calc(clamp(48px,10vw,76px) + 150px);background:url(GT/kalash.svg) center clamp(40px,8vw,60px)/auto 130px no-repeat,linear-gradient(rgba(76,122,69,.09) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(76,122,69,.09) 1px,transparent 1px) 0 0/24px 24px,#EFE8DA}
S .closing-title{font-weight:300}
S :is(.btn-gold,.btn-burgundy,.btn-line){border-radius:0}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .sec-cover{max-width:none}S .cover-inner{max-width:980px;margin:0 auto;padding-left:64px}}
""".replace('GT', GT))


# ───────── Midnight Lanterns v2 — Lanterns over the Lake ─────────
ML = '/engine/templates/midnight-lanterns-birthday-001/assets'
T['midnight-lanterns-birthday-001'] = (dict(
    title='Midnight Lanterns v2', concept='Lanterns over the lake: a lit palace on still water, one glowing sky lantern over the name, moon-gold countdown rings and a lantern-marked plan',
    typenote='Bodoni Moda (high-contrast display) + Jost (geometric captions)',
    bg='#0F1A38', card='#16224A', ink='#F3E9D6', muted='#BDB6CC', title_c='#FFF4DE', accent='#E2B862', accent_ink='#0F1A38', soft='#1C2A57',
    display='"Bodoni Moda",Georgia,serif', body='"Bodoni Moda",Georgia,serif', ui='"Jost",system-ui,sans-serif', fs='1.06rem', dw=400,
    inv_bg='radial-gradient(1px 1px at 10% 14%,rgba(255,255,255,.7) 50%,transparent) 0 0/180px 220px,radial-gradient(1px 1px at 70% 60%,rgba(255,233,184,.6) 50%,transparent) 0 0/240px 260px,linear-gradient(180deg,#0B1430,#16234B 60%,#0F1A38)',
    badge='rgba(226,184,98,.92)', badge_ink='#0F1A38', card_shadow='0 0 0 1px rgba(226,184,98,.32),0 24px 50px -24px rgba(0,0,0,.6)',
    field='#0F1A38', field_ink='#F3E9D6', line='rgba(226,184,98,.35)', btn='#E2B862', btn_ink='#0F1A38', radius='6px'),
r"""
S .eyebrow{font-family:var(--ui-font);font-size:.68rem;font-weight:500;letter-spacing:.32em;color:#E2B862}
S .sec-title{font-weight:400;font-style:italic;letter-spacing:-.01em}
S .orn svg{display:none}
S .orn::before{content:"";display:block;width:12px;height:16px;margin:0 auto;border-radius:40% 40% 30% 30%/30% 30% 50% 50%;background:radial-gradient(circle at 50% 60%,#FFF1C4,#FFB04A 60%,#D9621E);box-shadow:0 0 14px 3px rgba(255,176,74,.45)}
/* cover: the lake palace at night, one lit lantern above the name */
S .sec-cover{min-height:100svh;max-width:none;padding:0;background:url(ML/skyline.svg) center bottom/max(100%,640px) auto no-repeat,radial-gradient(1.2px 1.2px at 14% 12%,#fff 50%,transparent),radial-gradient(1px 1px at 82% 9%,#fff 50%,transparent),radial-gradient(1.3px 1.3px at 64% 22%,#FFE9B8 50%,transparent),radial-gradient(1px 1px at 30% 30%,#fff 50%,transparent),radial-gradient(1px 1px at 90% 34%,#fff 50%,transparent),linear-gradient(180deg,#0A1330 0%,#16234B 62%,#1E2B57)}
S .cover-inner{min-height:100svh;display:flex;align-items:flex-start;justify-content:center;padding:clamp(70px,11svh,110px) 22px calc(min(52vw,300px) + 20px)}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;width:100%;max-width:560px}
S .cover-content::before{content:"";order:-2;width:64px;aspect-ratio:120/200;margin-bottom:10px;background:url(ML/lantern.svg) center/contain no-repeat;filter:drop-shadow(0 0 24px rgba(255,176,74,.65));animation:mlBob 6s ease-in-out infinite}
S .cover-heading{order:-1;margin:0;font-family:var(--ui-font);font-size:.68rem;font-weight:500;letter-spacing:.3em;text-transform:uppercase;color:#E2B862}
S .cover-names{margin:6px 0 0;font-family:var(--serif);font-style:italic;font-weight:400;--nm:clamp(3.4rem,16vw,6rem);font-size:var(--nm);line-height:1;color:#FFF4DE;text-shadow:0 0 40px rgba(255,176,74,.35)}
S .cover-sub{margin:0;font-family:var(--ui-font);font-size:.9rem;font-weight:500;letter-spacing:.34em;text-transform:uppercase;color:#F1D9A8}
S .cover-content .orn{display:none}
S .cover-msg{margin:12px 0 0;max-width:26ch;font-size:1.02rem;font-style:italic;color:#D9D1E3}
S .cover-date{margin:14px 0 0;font-family:var(--serif);font-size:1.25rem;color:#FFF4DE}
S :is(.cover-time,.cover-city){margin:0;font-family:var(--ui-font);font-size:.74rem;letter-spacing:.24em;text-transform:uppercase;color:#BDB6CC}
S .sec-cover .cal-links{display:none}
S .sec-cover .scroll-cue{color:#E2B862}
/* invitation: a glass pane lit from above, with a gold double rule */
S .invite-card{background:linear-gradient(180deg,rgba(255,194,90,.12),rgba(22,34,74,.92) 38%);box-shadow:inset 0 0 0 1px rgba(226,184,98,.45),inset 0 0 0 6px #16224A,inset 0 0 0 7px rgba(226,184,98,.22),0 30px 60px -30px rgba(0,0,0,.7)}
S .invite-card>svg{display:none}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;font-size:.7rem;letter-spacing:.26em;text-transform:uppercase;color:#E2B862}
S .invite-names{font-style:italic;color:#FFF4DE}
/* countdown: moon-gold rings that glow */
S .cd-rings .cd-ring-track{stroke:rgba(226,184,98,.16)}
S .cd-rings .cd-ring-fill{stroke:#E2B862;filter:drop-shadow(0 0 3px rgba(255,176,74,.7))}
S .cd-rings b{font-family:var(--serif)!important;font-style:italic;font-weight:400!important;color:#FFF4DE!important}
S .cd-rings .cd-cell>span{font-family:var(--ui-font)!important;font-size:.62rem!important;letter-spacing:.22em;text-transform:uppercase;color:#BDB6CC}
/* the plan: each hour marked by a small lantern on a thread */
S .ev-list::before{border-left:1px solid rgba(226,184,98,.3)}
S .ev-mark .rose{display:none}
S .ev-mark::before{content:"";display:block;width:16px;height:21px;margin:0 auto;border-radius:40% 40% 30% 30%/30% 30% 50% 50%;background:radial-gradient(circle at 50% 60%,#FFF1C4,#FFB04A 58%,#D9621E);box-shadow:0 0 16px 4px rgba(255,176,74,.4)}
S .ev-body h3{font-style:italic;font-weight:400;color:#FFF4DE}
S .ev-date{font-family:var(--ui-font);letter-spacing:.2em;color:#E2B862}
S .ev-time{color:#F1D9A8}
/* good to know: night cards warmed from the top edge */
S .info-item{background:linear-gradient(180deg,rgba(255,176,74,.14),rgba(22,34,74,.6) 44%);box-shadow:inset 0 1px 0 rgba(255,210,140,.5),0 0 0 1px rgba(226,184,98,.2)}
S .info-ico{background:rgba(226,184,98,.14);color:#E2B862}
S .vn-card{background:#16224A}
/* reply: a glowing lantern-orb */
S .rsvp-seal{position:relative;border-radius:50%;background:radial-gradient(circle at 50% 58%,#FFF1C4,#FFB04A 52%,#C9541A);box-shadow:0 0 0 1px rgba(255,210,140,.6),0 0 40px 10px rgba(255,160,60,.35);animation:mlGlow 3.4s ease-in-out infinite}
S .rsvp-seal span{color:#3A1E08;font-family:var(--ui-font);font-weight:600;letter-spacing:.3em}
/* closing: the sky after the release — far lanterns drifting up */
S .sec-closing{max-width:none;background:radial-gradient(circle at 18% 70%,rgba(255,176,74,.9) 0 3px,transparent 4px),radial-gradient(circle at 30% 40%,rgba(255,176,74,.8) 0 2px,transparent 3px),radial-gradient(circle at 74% 58%,rgba(255,176,74,.9) 0 3.5px,transparent 4.5px),radial-gradient(circle at 86% 26%,rgba(255,176,74,.7) 0 2px,transparent 3px),radial-gradient(circle at 58% 18%,rgba(255,176,74,.6) 0 1.6px,transparent 2.6px),radial-gradient(circle at 8% 22%,rgba(255,176,74,.6) 0 1.6px,transparent 2.6px),linear-gradient(180deg,#0F1A38,#1A2752)}
S .closing-title{font-style:italic;font-weight:400;color:#FFF4DE}
S .closing-sig{font-family:var(--serif);font-style:italic;color:#E2B862}
S :is(.btn-gold,.btn-burgundy){border-radius:999px}
S .btn-line{border-radius:999px;color:#F1D9A8!important;box-shadow:inset 0 0 0 1px rgba(226,184,98,.7)!important}
S :is(.cal-link,.evs-link,.ev-body a,.made-with){color:#E2B862!important}
S .made-with b{color:#FFF4DE}
@keyframes mlBob{0%,100%{transform:translateY(0) rotate(-1.5deg)}50%{transform:translateY(-8px) rotate(1.5deg)}}
@keyframes mlGlow{0%,100%{box-shadow:0 0 0 1px rgba(255,210,140,.6),0 0 34px 8px rgba(255,160,60,.3)}50%{box-shadow:0 0 0 1px rgba(255,210,140,.8),0 0 52px 14px rgba(255,160,60,.45)}}
@media (prefers-reduced-motion:reduce){S .cover-content::before,S .rsvp-seal{animation:none}}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .cover-inner{padding-top:clamp(40px,7svh,80px);padding-bottom:min(34svh,300px)}S .sec-cover{background:url(ML/skyline.svg) center bottom/auto min(34svh,300px) no-repeat,linear-gradient(180deg,#1B2A55,#0B1430) center bottom/100% calc(min(34svh,300px) * .32) no-repeat,radial-gradient(1.2px 1.2px at 14% 12%,#fff 50%,transparent),radial-gradient(1px 1px at 82% 9%,#fff 50%,transparent),radial-gradient(1.3px 1.3px at 64% 22%,#FFE9B8 50%,transparent),radial-gradient(1px 1px at 30% 30%,#fff 50%,transparent),radial-gradient(1px 1px at 90% 34%,#fff 50%,transparent),linear-gradient(180deg,#0A1330 0%,#16234B 62%,#1E2B57)}S .cover-content::before{width:52px}}
""".replace('ML', ML))

# ───────── Moon Cradle v2 — Lori (a lullaby) ─────────
MC = '/engine/templates/moon-cradle-baby-001/assets'
T['moon-cradle-baby-001'] = (dict(
    title='Moon Cradle v2', concept='Lori: a crescent-moon palna on silk ropes over a watercolour dawn sky, moon-phase countdown, star-marked programme and a full-moon RSVP',
    typenote='Fraunces (soft, round serif) + Nunito (rounded captions)',
    bg='#F8F4FB', card='#FFFFFF', ink='#3A4A78', muted='#6F7598', title_c='#2E3A6B', accent='#D9A24E', accent_ink='#2E3A6B', soft='#EEF1FA',
    display='"Fraunces",Georgia,serif', body='"Fraunces",Georgia,serif', ui='"Nunito",system-ui,sans-serif', fs='1.06rem', dw=400,
    inv_bg='radial-gradient(60% 40% at 50% 0%,#E6ECF9,transparent 70%),radial-gradient(50% 40% at 100% 100%,#FBE3E6,transparent 70%),#F8F4FB',
    badge='rgba(46,58,107,.86)', badge_ink='#FFF8EC', card_shadow='0 18px 40px -22px rgba(58,74,120,.35),0 0 0 1px rgba(58,74,120,.06)',
    field='#FFFFFF', field_ink='#2E3A6B', line='rgba(58,74,120,.18)', btn='#2E3A6B', btn_ink='#FFF8EC', radius='22px'),
r"""
S .eyebrow{font-family:var(--ui-font);font-size:.7rem;font-weight:700;letter-spacing:.24em;color:#D07A8C}
S .sec-title{font-weight:400;font-variation-settings:"SOFT" 100,"WONK" 1;letter-spacing:-.01em}
S .orn svg{display:none}
S .orn::before{content:"✦  ☾  ✦";display:block;text-align:center;font:400 .9rem/1 Georgia,serif;letter-spacing:.4em;color:#D9A24E}
/* cover: the palna hangs from a star over a watercolour dawn */
S .sec-cover{min-height:100svh;max-width:none;padding:0;background:radial-gradient(70% 34% at 50% 30%,rgba(255,244,214,.95),transparent 70%),radial-gradient(40% 30% at 12% 80%,rgba(249,220,224,.9),transparent 70%),radial-gradient(40% 30% at 92% 70%,rgba(220,230,247,.95),transparent 70%),linear-gradient(180deg,#DCE6F7 0%,#F3E7F2 46%,#FFF6EA 100%)}
S .cover-inner{min-height:100svh;display:flex;align-items:center;justify-content:center;padding:64px 22px 72px}
S .cover-content{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;width:100%;max-width:560px}
S .cover-content::before{content:"";order:-2;width:min(56vw,230px);aspect-ratio:300/340;margin:-2px 0 6px;background:url(MC/palna.svg) center top/contain no-repeat;transform-origin:50% 1%;animation:mcRock 5s ease-in-out infinite}
S .cover-heading{order:-1;margin:0;font-family:var(--ui-font);font-size:.7rem;font-weight:700;letter-spacing:.24em;text-transform:uppercase;color:#D07A8C}
S .cover-names{margin:4px 0 0;font-family:var(--serif);font-weight:400;font-style:italic;font-variation-settings:"SOFT" 100,"WONK" 1;--nm:clamp(2.9rem,13vw,5rem);font-size:var(--nm);line-height:1.02;color:#2E3A6B}
S .cover-sub{margin:2px 0 0;font-family:var(--serif);font-size:1.15rem;color:#6F7598}
S .cover-content .orn{display:none}
S .cover-msg{margin:10px 0 0;max-width:26ch;font-size:1rem;color:#3A4A78}
S .cover-date{margin:12px 0 0;padding:8px 18px;border-radius:999px;background:rgba(255,255,255,.7);box-shadow:0 0 0 1px rgba(217,162,78,.4);font-family:var(--ui-font);font-size:.82rem;font-weight:700;letter-spacing:.08em;color:#2E3A6B}
S :is(.cover-time,.cover-city){margin:0;font-family:var(--ui-font);font-size:.74rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:#6F7598}
S .sec-cover .cal-links{display:none}
/* invitation: a pillow-soft card with a cloud on its shoulder */
S .invite-card{position:relative;border-radius:28px;background:#fff;margin-top:34px}
S .invite-card>svg{display:none}
S .invite-card::before{content:"";position:absolute;left:50%;top:-30px;width:150px;height:56px;transform:translateX(-50%);background:radial-gradient(circle at 30% 70%,#fff 0 24px,transparent 25px),radial-gradient(circle at 55% 45%,#fff 0 30px,transparent 31px),radial-gradient(circle at 78% 72%,#fff 0 20px,transparent 21px);filter:drop-shadow(0 -6px 8px rgba(58,74,120,.06))}
S .invite-greeting{font-family:var(--ui-font);font-style:normal;font-size:.72rem;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#D07A8C}
S .invite-names{font-style:italic;font-variation-settings:"SOFT" 100,"WONK" 1;color:#2E3A6B}
S .invite-blessing{color:#B5772E}
/* countdown: each ring is a moon filling to full */
S .cd-rings .cd-ring-box{border-radius:50%;background:radial-gradient(circle at 38% 34%,#FFFBEF,#FBEBC4 60%,#F2D79A)}
S .cd-rings .cd-ring-track{stroke:rgba(58,74,120,.1)}
S .cd-rings .cd-ring-fill{stroke:#D9A24E}
S .cd-rings b{font-family:var(--serif)!important;font-weight:500!important;color:#2E3A6B!important}
S .cd-rings .cd-cell>span{font-family:var(--ui-font)!important;font-size:.64rem!important;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#6F7598}
/* programme: little gold stars on a dotted thread */
S .ev-list::before{border-left:2px dotted rgba(217,162,78,.6)}
S .ev-mark .rose{display:none}
S .ev-mark::before{content:"";display:block;width:22px;height:22px;margin:0 auto;background:#F2C978;clip-path:polygon(50% 0,61% 35%,98% 35%,68% 57%,79% 91%,50% 70%,21% 91%,32% 57%,2% 35%,39% 35%)}
S .ev-body h3{font-weight:500;color:#2E3A6B}
S .ev-date{font-family:var(--ui-font);font-weight:700;letter-spacing:.16em;color:#D07A8C}
/* notes: pastel pillows */
S .info-item{border-radius:26px;background:#fff}
S .info-item:nth-child(3n+1){background:#EEF1FA}S .info-item:nth-child(3n+2){background:#FCEDEF}S .info-item:nth-child(3n){background:#FFF5E2}
S .info-ico{background:#fff;color:#3A4A78;border-radius:50%}
S .vn-card{border-radius:26px}
/* reply: a full moon */
S .rsvp-seal{position:relative;border-radius:50%;background:radial-gradient(circle at 34% 30%,#FFFDF5,#FBEBC4 55%,#EBCB86);box-shadow:inset -10px -12px 0 rgba(217,162,78,.18),0 0 0 8px rgba(242,201,120,.18),0 18px 40px -16px rgba(217,162,78,.6)}
S .rsvp-seal::after{content:"";position:absolute;width:14px;height:14px;border-radius:50%;right:28%;top:24%;background:rgba(217,162,78,.16);box-shadow:-38px 46px 0 -3px rgba(217,162,78,.14),-10px 56px 0 2px rgba(217,162,78,.1)}
S .rsvp-seal span{color:#2E3A6B;font-family:var(--ui-font);font-weight:700;letter-spacing:.3em}
/* closing: shubh ratri — the crescent rises over a quiet night */
S .sec-closing{max-width:none;padding-top:calc(clamp(48px,10vw,76px) + 96px);background:radial-gradient(circle at 50% 70px,transparent 0 30px,#3A4A78 31px) 0 0/100% 0 no-repeat,linear-gradient(180deg,#E3E9F8,#F8F4FB 70%);position:relative}
S .sec-closing::before{content:"";position:absolute;left:50%;top:clamp(36px,8vw,56px);width:72px;height:72px;transform:translateX(-50%);border-radius:50%;box-shadow:-14px 10px 0 0 #F2C978;rotate:-20deg}
S .closing-title{font-style:italic;font-variation-settings:"SOFT" 100,"WONK" 1;font-weight:400}
S .closing-sig{font-family:var(--serif);font-style:italic;color:#D07A8C}
@keyframes mcRock{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}
@media (prefers-reduced-motion:reduce){S .cover-content::before{animation:none}}
@media (min-width:900px) and (min-aspect-ratio:1/1){S .cover-content::before{width:250px}}
""".replace('MC', MC))


def main():
    for id, (pal, sig) in T.items():
        S = f'[data-theme="{id}"]'
        css = base(id, pal).replace('festive_themes.py', 'premium_themes.py') + sig.replace('S ', S + ' ').replace('S{', S + '{')
        (ROOT / id / 'theme.css').write_text(css)
        print(id, len(css))


if __name__ == '__main__':
    main()
