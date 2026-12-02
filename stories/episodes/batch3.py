#!/usr/bin/env python3
"""Storybook curiosities (ep41-45): split-screen, glowing flat vector, no on-screen text, calm music.
Narration is the creator's own script, verbatim. Run: python3 stories/episodes/batch3.py
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
BASE = dict(nocaptions=True, music="music_calm.mp3", musicVol=0.32, wooshVol=0.12, rate="+6%", tail=1.6)


def ch(pose="stand", x=540, **k):
    return dict(story=True, pose=pose, x=x, y=k.pop("y", 1700), s=k.pop("s", 1.3), **k)


def pr(k, x=540, y=900, s=1.0, a="pop", **kw):
    return dict(k=k, x=x, y=y, s=s, a=a, **kw)


def layer(bg, *props, char=None, focus=960):
    d = dict(bg=bg, props=list(props), focus=focus)
    if char:
        d["char"] = char
    return d


def sc(say, bg="dark", *props, char=None, cam="push", split=None):
    d = dict(bg=bg, cam=cam, say=say, props=list(props))
    if char:
        d["char"] = char
    if split:
        d["split"] = split
    return d


def split(top, bottom, frm=1.0, to=0.46, at=0.4, dur=1.4):
    return {"top": top, "bottom": bottom, "from": frm, "to": to, "at": at, "dur": dur}


BED = lambda smile=False: layer("cozy_bedroom", pr("sleeper", 540, 1350, 1.25, a="none", smile=smile), focus=1200)
WINDOW = lambda pose="think", look=-0.6: layer("night_window", char=ch(pose, 540, look=look), focus=1250)

EP = {}

EP["ep41"] = dict(slug="polvo-tres-coracoes", **BASE,
  caption="O polvo tem TRÊS corações 🐙💙💙❤️ e um deles para de bater quando ele nada. E o sangue é azul! #curiosidades #polvo #oceano #vocesabia #natureza",
  scenes=[
    sc("Imagina você ir dormir achando que já sabe tudo sobre o fundo do mar…", "cozy_bedroom", pr("sleeper", 540, 1350, 1.3, a="none")),
    sc("Esse carinha descobriu que o polvo não tem só um coração —", split=split(BED(),
       layer("deep_ocean", pr("bubbles", 540, 1300, 1.0, a="none"), pr("octopus", 540, 1000, 0.9, d=0.9), focus=1000))),
    sc("ele tem TRÊS!", "deep_ocean", pr("bubbles", 540, 1500, 1.0, a="none"), pr("octopus", 540, 1180, 1.25, a="none"), pr("hearts3", 540, 620, 1.3, d=0.2)),
    sc("Dois bombeiam sangue pras brânquias e o terceiro pro resto do corpo.", "deep_ocean",
       pr("lightwaves", 540, 800, 1.2, a="none", behind=True), pr("hearts3", 540, 800, 2.1), pr("octopus", 540, 1480, 0.7, d=0.4)),
    sc("E o mais louco: quando o polvo nada, o coração que manda sangue pro corpo simplesmente para de bater!", "deep_ocean",
       pr("bubbles", 540, 1500, 1.0, a="none"), pr("octopus", 300, 1350, 0.9, a="drive", to=[760, 1050], swim=True), pr("hearts3", 540, 520, 1.1, d=1.6, stop=True)),
    sc("Além disso, o sangue dele é azul.", "deep_ocean", pr("lightwaves", 540, 860, 1.3, a="none", behind=True), pr("blue_blood", 540, 860, 1.4)),
    sc("Nos siga aqui para mais curiosidades.", split=split(BED(smile=True),
       layer("deep_ocean", pr("bubbles", 540, 1300, 1.0, a="none"), pr("octopus", 540, 1000, 0.9, a="none"), focus=1000), frm=0.0, to=0.5, at=0.1)),
  ])

EP["ep42"] = dict(slug="everest-crescendo", **BASE,
  caption="O Monte Everest está CRESCENDO agora mesmo 🏔️ Alguns milímetros por ano, empurrado por duas placas gigantes. #curiosidades #everest #ciencia #vocesabia #natureza",
  scenes=[
    sc("O Monte Everest não tá parado onde você vê nas fotos…", "night_window", char=ch("think", 540, look=-0.6)),
    sc("ele tá crescendo agora mesmo.", split=split(WINDOW(),
       layer("snowy_night", pr("peak", 760, 1480, 0.85, a="none"), pr("sparkles", 760, 900, 0.8, a="none", n=8, w=500, h=500), focus=1100))),
    sc("Por baixo da terra, duas placas gigantes continuam se empurrando uma contra a outra,", "snowy_night", pr("tectonic", 540, 960, 1.0, a="none", dur=10)),
    sc("levantando a montanha alguns milímetros todo ano.", "snowy_night", pr("tectonic", 540, 960, 1.0, a="none", dur=4), pr("sparkles", 540, 450, 1.0, a="none", n=8, w=600, h=300)),
    sc("Parece pouco, né?", "night_window", char=ch("shrug", 540, look=0)),
    sc("Mas ao longo de milhares de anos, isso muda completamente o tamanho e a paisagem do lugar.", "snowy_night",
       pr("peak", 540, 1500, 1.15, a="none"), pr("calendar_flip", 820, 640, 0.7, d=0.6), pr("sparkles", 540, 900, 1.0, a="none")),
    sc("Nos siga aqui para mais curiosidades.", split=split(WINDOW("cheer", 0),
       layer("snowy_night", pr("peak", 760, 1480, 0.85, a="none"), focus=1100), frm=0.0, to=0.5, at=0.1)),
  ])

EP["ep43"] = dict(slug="mel-nao-estraga", **BASE,
  caption="O mel puro praticamente NÃO estraga 🍯 Já acharam potes com milhares de anos em tumbas antigas! #curiosidades #mel #historia #vocesabia #ciencia",
  scenes=[
    sc("Se você esquecer um pote de mel puro bem fechado no armário por anos…", "warm_kitchen",
       pr("honey", 720, 1150, 1.0, d=0.5), char=ch("think", 280, look=0.8)),
    sc("ele provavelmente ainda vai tá bom.", split=split(
       layer("warm_kitchen", pr("honey", 720, 1150, 1.0, a="none"), char=ch("think", 280, look=0.8), focus=1250),
       layer("golden_temple", pr("sparkles", 540, 900, 1.0, a="none"), focus=1000))),
    sc("Arqueólogos já acharam potes de mel com milhares de anos em tumbas antigas que ainda podiam ser consumidos.", "golden_temple",
       pr("jar_ancient", 540, 1320, 1.0), pr("sparkles", 540, 1100, 1.0, a="none", n=14)),
    sc("Isso acontece porque o mel tem pouquíssima água", "warm_kitchen",
       pr("honey", 540, 1000, 1.5), pr("drop", 830, 640, 0.45, d=0.6), pr("cross", 900, 580, 0.35, d=0.9)),
    sc("e é naturalmente ácido, o que dificulta a vida de bactérias que estragam a comida.", "warm_kitchen",
       pr("honey", 540, 1000, 1.4, a="none"), pr("shield", 830, 620, 0.55, d=0.5), pr("sparkles", 540, 1000, 1.0, a="none", n=10, w=600, h=600)),
    sc("Nos siga aqui para mais curiosidades.", split=split(
       layer("warm_kitchen", pr("honey", 720, 1150, 1.0, a="none"), char=ch("cheer", 280), focus=1250),
       layer("golden_temple", pr("jar_ancient", 540, 1320, 0.9, a="none"), focus=1050), frm=0.0, to=0.5, at=0.1)),
  ])

EP["ep44"] = dict(slug="lontras-de-maos-dadas", **BASE,
  caption="As lontras-marinhas dormem DE MÃOS DADAS 🦦🤝🦦 pra correnteza não separar o grupo. #curiosidades #lontra #natureza #animais #fofura",
  scenes=[
    sc("Tem um detalhe fofo na natureza que parece roteiro de filme.", "cozy_bedroom", pr("sleeper", 540, 1350, 1.3, a="none", smile=True)),
    sc("As lontras-marinhas costumam dormir boiando na água…", split=split(BED(),
       layer("night_sea", pr("otters", 540, 1150, 0.8, d=0.9), focus=1000))),
    sc("e muitas vezes seguram as patinhas umas das outras.", "night_sea",
       pr("otters", 540, 1200, 1.15, a="none"), pr("heart", 540, 860, 0.35, d=0.5, float=True)),
    sc("Elas fazem isso pra correnteza não separar o grupo enquanto todo mundo dorme —", "night_sea",
       pr("otters", 420, 1200, 1.0, a="drive", to=[660, 1200]), pr("lightwaves", 540, 1200, 1.0, a="none", behind=True, color="#8FB0FF")),
    sc("e às vezes se enrolam em algas como se fosse um cinto.", "night_sea", pr("otters", 540, 1200, 1.15, a="none", kelp=True), pr("sparkles", 540, 700, 1.0, a="none", n=8)),
    sc("Nos siga aqui para mais curiosidades.", split=split(BED(smile=True),
       layer("night_sea", pr("otters", 540, 1150, 0.8, a="none"), focus=1000), frm=0.0, to=0.5, at=0.1)),
  ])

EP["ep45"] = dict(slug="venus-dia-maior-que-ano", **BASE,
  caption="Em Vênus, um dia dura MAIS que um ano 🪐☀️ E lá o Sol nasce no oeste! #curiosidades #venus #espaco #astronomia #vocesabia",
  scenes=[
    sc("Em Vênus, um único dia é mais longo que um ano inteiro.", split=split(WINDOW(),
       layer("deep_space", pr("venus", 540, 960, 1.1, d=1.0, spin=3), focus=960), at=0.9)),
    sc("Isso acontece porque o planeta gira super devagar no próprio eixo —", "deep_space", pr("venus", 540, 900, 1.5, a="none", spin=2)),
    sc("leva mais tempo pra completar uma volta em si mesmo do que pra dar a volta no Sol.", "deep_space", pr("orbit", 540, 960, 1.25, a="none", speed=0.9)),
    sc("Pra completar, ele gira ao contrário da maioria dos planetas,", "deep_space",
       pr("lightwaves", 540, 900, 1.2, a="none", behind=True, color="#FFE7A8"), pr("venus", 540, 900, 1.4, a="none", spin=-14)),
    sc("então lá o Sol nasceria no oeste e se poria no leste.", "deep_space", pr("sunrise_west", 540, 1050, 1.0, a="none")),
    sc("Nos siga aqui para mais curiosidades.", split=split(WINDOW("cheer", 0),
       layer("deep_space", pr("venus", 540, 960, 1.0, a="none", spin=3), focus=960), frm=0.0, to=0.5, at=0.1)),
  ])

if __name__ == "__main__":
    for ep, d in EP.items():
        (HERE / f"{ep}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
    print(len(EP), "episodes")
