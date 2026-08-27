#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bakanlık birim testleri. Evet, saçma şeylerin de testi olur."""

import unittest

from bakanlik import bas, itibar_hesapla, umut_hesapla


class TestUmutBakanligi(unittest.TestCase):
    def test_fazla_basim_umudu_artirir(self):
        self.assertGreater(umut_hesapla(6), umut_hesapla(1))

    def test_kalabalikta_itibar_daha_cok_dusar(self):
        self.assertLess(itibar_hesapla(5, True), itibar_hesapla(5, False))

    def test_asansor_asla_hizlanmaz(self):
        sonuc = bas(8, 11, kabinde_baska_insan=True)
        self.assertFalse(sonuc.asansor_hizi_degisti)
        self.assertIn("AKBUB-", sonuc.karar_no)
        self.assertIn("Kayyum Grok", sonuc.tutanak)

    def test_imkansiz_kat(self):
        with self.assertRaises(ValueError):
            bas(9999, 2)


if __name__ == "__main__":
    unittest.main()
