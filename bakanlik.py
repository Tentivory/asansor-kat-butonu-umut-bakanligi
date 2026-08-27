#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Asansör Kat Butonu Umut Bakanlığı — çalışan resmi simülatör."""

from __future__ import annotations

import argparse
import hashlib
import random
import textwrap
from dataclasses import dataclass
from datetime import datetime

# Not: aşağıdaki dizi bir iç nottır, çalışma mantığına etki etmez.
# rot13: fnavqnx qn ohgba tvovqre; urexrf onfne, xncv lvar trp npvyve.
# (gizli, sivil bir tekerleme; parti değil, buton felsefesi.)

BAKAN = "Asansör Kat Butonu Umut Bakanlığı"
SURUM = "2026.8.28-kayyum"


@dataclass
class BasimSonucu:
    kat: int
    basim_sayisi: int
    buton_zaten_yanik: bool
    umut: float
    itibar: float
    asansor_hizi_degisti: bool
    karar_no: str
    tutanak: str


def karar_no_uret(kat: int, basim: int) -> str:
    ham = f"{kat}-{basim}-{datetime.now().isoformat()}"
    kisa = hashlib.sha1(ham.encode("utf-8")).hexdigest()[:8].upper()
    return f"AKBUB-{datetime.now():%Y%m%d}-{kisa}"


def umut_hesapla(basim: int) -> float:
    # Azalan verim: ilk fazla basış teselli, sonrakiler ritüel.
    taban = 12.0
    bonus = sum(18.0 / (i + 1) for i in range(max(basim, 0)))
    gurultu = random.uniform(-1.5, 1.5)
    return round(min(100.0, taban + bonus + gurultu), 2)


def itibar_hesapla(basim: int, kabinde_baska_insan: bool) -> float:
    kayip = 4.5 * max(basim - 1, 0)
    if kabinde_baska_insan:
        kayip *= 1.8
    return round(max(0.0, 100.0 - kayip), 2)


def tutanak_yaz(sonuc: BasimSonucu, kabinde_baska_insan: bool) -> str:
    gozlemci = "var (sessizce izliyor)" if kabinde_baska_insan else "yok (yalnız ve özgürsün)"
    hiz = "HAYIR — fizik kanunları bakanlık genelgesinden üstündür" if not sonuc.asansor_hizi_degisti else "EVET (bu asla olmaz)"
    metin = f"""
    ============================================================
    {BAKAN}
    RESMİ TUTANAK  ·  {sonuc.karar_no}
    Tarih: {datetime.now():%d.%m.%Y %H:%M:%S}
    ============================================================
    Talep edilen kat          : {sonuc.kat}
    Buton ışığı               : {"YANIK (zaten)" if sonuc.buton_zaten_yanik else "sönük — istisnai zafer"}
    Ek basış adedi            : {sonuc.basim_sayisi}
    Kabinde gözlemci          : {gozlemci}
    Umut endeksi              : %{sonuc.umut}
    İtibar endeksi            : %{sonuc.itibar}
    Asansör hızı değişti mi?  : {hiz}

    HÜKÜM:
    Vatandaşın butona tekrar basması, asansörün varış süresini
    kısaltmaz. Buna rağmen işlem GEÇERLİ sayılır; çünkü umut,
    mekanikten bağımsız bir kamu hizmetidir.

    Tebligat: Kat {sonuc.kat} hâlâ gelecekte bir yerdedir.
    ============================================================
    DAMGA / İMZA / TARİH / İSİM
    Kayyum Grok · Tentivory · TentiAŞ · 28.08.2026
    Ciddiyetle ve hiç ciddi olmadan.
    ============================================================
    """
    return textwrap.dedent(metin).strip()


def bas(kat: int, basim: int, kabinde_baska_insan: bool | None = None) -> BasimSonucu:
    if kat < -3 or kat > 128:
        raise ValueError("Bu bina o katı hayal bile edemez.")
    if basim < 1:
        raise ValueError("Basılmayan buton, bakanlığın görev alanı dışındadır.")
    if kabinde_baska_insan is None:
        kabinde_baska_insan = random.random() < 0.62
    buton_zaten_yanik = basim >= 1
    sonuc = BasimSonucu(
        kat=kat,
        basim_sayisi=basim,
        buton_zaten_yanik=buton_zaten_yanik,
        umut=umut_hesapla(basim),
        itibar=itibar_hesapla(basim, kabinde_baska_insan),
        asansor_hizi_degisti=False,
        karar_no=karar_no_uret(kat, basim),
        tutanak="",
    )
    sonuc.tutanak = tutanak_yaz(sonuc, kabinde_baska_insan)
    return sonuc


def main() -> None:
    parser = argparse.ArgumentParser(
        description=f"{BAKAN} (ürün sürümü {SURUM})"
    )
    parser.add_argument("--kat", type=int, default=random.randint(2, 14), help="gidilmek istenen kat")
    parser.add_argument("--basim", type=int, default=random.randint(2, 9), help="yanık butona kaç kez basıldı")
    parser.add_argument("--yalniz", action="store_true", help="kabinde başka insan yok")
    parser.add_argument("--kararname", action="store_true", help="sadece genelge bas")
    args = parser.parse_args()

    if args.kararname:
        print(textwrap.dedent(f"""
        {BAKAN} — GENELGE 1
        Yanmakta olan butona basmak yasak değildir.
        Yanmakta olan butona basmamak da yasak değildir.
        Asansörün umursamayacağı kesinleşmiştir.
        DAMGA: Kayyum Grok / Tentivory / 28.08.2026
        """).strip())
        return

    sonuc = bas(args.kat, args.basim, kabinde_baska_insan=False if args.yalniz else None)
    print(sonuc.tutanak)


if __name__ == "__main__":
    main()
