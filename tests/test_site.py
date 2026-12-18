#!/usr/bin/env python3
"""Dependency-free regression checks for the NAKEBUSEN static homepage."""
from html.parser import HTMLParser
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/"index.html").read_text(encoding="utf-8")
CSS=(ROOT/"assets/css/site.css").read_text(encoding="utf-8")
class Parser(HTMLParser):
 def __init__(self):
  super().__init__();self.ids=[];self.hrefs=[];self.h1=0;self.scripts=0;self.forms=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if "id" in a:self.ids.append(a["id"])
  if tag=="a" and "href" in a:self.hrefs.append(a["href"])
  if tag=="h1":self.h1+=1
  if tag=="script":self.scripts+=1
  if tag=="form":self.forms+=1
class SiteTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.p=Parser();cls.p.feed(HTML)
 def test_static_bilingual_semantics(self):
  self.assertIn('<html lang="en">',HTML);self.assertEqual(1,self.p.h1)
  self.assertEqual(0,self.p.scripts);self.assertEqual(0,self.p.forms)
  self.assertIn('id="language-en"',HTML);self.assertIn('id="language-sw"',HTML)
  self.assertIn('class="skip-link"',HTML);self.assertIn('lang="sw"',HTML)
  self.assertEqual(len(self.p.ids),len(set(self.p.ids)))
 def test_three_fixed_price_services(self):
  self.assertEqual(3,HTML.count('<article class="service-row">'))
  for x in ("Retouch &amp; Styling","Sisterlocs Retie","Artificial Locs Installation","KES <strong>700</strong>","KES <strong>1,500</strong>","KES <strong>3,500</strong>","finished mid-back length","Required installation materials are included."):self.assertIn(x,HTML)
 def test_payment_safeguards(self):
  for x in ("3511456","FELIX LWOVA","Never share your PIN","Payment does not book or confirm an appointment","An enquiry is not a booking"):self.assertIn(x,HTML)
 def test_contacts_and_locality(self):
  for x in ("+254 719 635 415","mela9ine@proton.me","Beside King's Square","wAYL1wGaq2jzgAtz7","Eldoret Town","Uasin Gishu County"):self.assertIn(x,HTML)
 def test_internal_links_resolve(self):
  for href in self.p.hrefs:
   if href.startswith("#"):self.assertIn(href[1:],self.p.ids,href)
 def test_accessibility_responsive_and_glass_fallbacks(self):
  for x in ("focus-visible","min-height:2.75rem","prefers-reduced-motion:reduce","prefers-reduced-transparency:reduce","forced-colors:active","@media(max-width:420px)","backdrop-filter:blur"):self.assertIn(x,CSS)
  self.assertIn('name="viewport"',HTML)
 def test_no_remote_dependencies(self):
  for x in ("fonts.googleapis.com","@import","googletagmanager","google-analytics"):self.assertNotIn(x,CSS.lower()+HTML.lower())
if __name__=="__main__":unittest.main(verbosity=2)
