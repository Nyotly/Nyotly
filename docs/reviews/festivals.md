# Festival designs (first ten): independent culture and quality review

Reviewed 22 December 2026 by an independent reviewer (an AI, not a priest, scholar or community elder). 10 designs. Every `config.js` was read in full and every picture sheet was looked at. The opening scenes of seven designs were also enlarged (lohri, uttarayan, diwali, holika-dahan, dandiya, dussehra; for garba the cover).

**How dates were checked.** Drik Panchang (New Delhi) and Prokerala, plus the other sources named in the table. Tithis, sunset and the sun's entry into Makar were also calculated with an astronomy library (`ephem`).

**Source keys.** DP = drikpanchang.com · PK = prokerala.com · HT = hindutone.com (quotes Drik Panchang) · calc = our own calculation. "(snippet)" = seen only in a search result, page not opened.

| Design | Culture | Design | Verdict | Notes and sources |
|---|---|---|---|---|
| lohri | 91 | 91 | PASS after fix | Thu 14 Jan 2027 (DP, PK). Other sites list Wed 13 Jan, the usual date in many Punjabi homes (see below). Gurmukhi is right. Rewri, moongphali, popcorn, saag and rau di kheer are right. Fixed: "one step back" from a bonfire was too close; now three big steps, dupattas tied, children with a grown-up. |
| makar-sankranti | 95 | 92 | PASS | Fri 15 Jan (DP, PK); the sun enters Makar about 21:04 on 14 Jan (calc). Rashi order Vrishchik, Dhanu, Makar, Kumbh, Meen is right. तिळगूळ घ्या, गोड गोड बोला is right. Black clothes, halwyache dagine, sugad, vaan: right for Maharashtra. |
| uttarayan | 92 | 91 | PASS after fix | Thu 14 Jan, the fixed Gujarat date; Vasi Uttarayan on the 15th. Not checked against a 2027 Gujarat list. Fixed: the rival kite that gets cut was green with a white crescent, beside a mosque's minarets, and could be read as a slight; it is now violet with stripes. Fixed: tukkals now have LED lights and go up at 19:00, after the birds are home (sunset 18:14, calc); "cotton manja" is now "plain cotton string", because manja usually means coated string. |
| diwali | 94 | 92 | PASS | Fri 29 Oct (DP, PK). Amavasya ends about 19:05 (HT snippet; calc 19:08), sunset in Satara 18:04, so the 18:30 to 19:05 puja is right. No moon in the sky: right. Faral and akash kandil are right. "Scroll down" sits on the parapet of the cover. |
| holi | 94 | 92 | PASS | Mon 22 Mar (DP snippet, HT). Herbal colours, "ask first", tika for elders: good. Gujiya, kanji vada and dahi bade suit Lucknow. |
| holika-dahan | 93 | 91 | PASS after fix | Sun 21 Mar (DP snippet, HT). Jaipur evening muhurat 18:38 to 21:00 (HT), so the fire at 18:55 is right. Fixed: the text said the story comes before the fire, but the programme has it after. Chalk ring and cotton clothes are good safety wording. |
| rang-panchami | 95 | 91 | PASS | Sat 27 Mar (DP, PK); Panchami 26 Mar 12:43 to 27 Mar 13:33 (DP). रंगपंचमीच्या हार्दिक शुभेच्छा is right. Rahad, misal, halgi, puran poli with katachi amti: right for Nashik. |
| garba | 94 | 90 | PASS | Third night Sat 2 Oct: Tritiya at sunrise (calc); Navami 8 Oct and Dussehra 9 Oct (DP). જય અંબે is right. Turns anticlockwise, no sticks: right. After the turn the rings are crowded, and "Scroll down" touches the garbo on the cover. |
| dandiya | 93 | 91 | PASS | Same night. દાંડિયા રાસ and જય માતાજી are right. Aarti before raas is right. The calendar links on the cover sit over the rings but can be read. |
| dussehra | 92 | 91 | PASS after fix | Sat 9 Oct (DP, PK). Ten heads, arrow to the navel, Kumbhkaran and Meghnad: right. Fixed: "at sunset" did not agree with the 19:00 programme (sunset 17:44, calc); now "after sunset". |

Average: culture 93.3, design 91.2. None on hold.

After the fixes `scripts/art/check.cjs` passed for lohri, uttarayan, holika-dahan and dussehra. The other six were not changed and were not run again.

## Where a person from the community should still look

1. **Lohri date:** 13 or 14 January. Drik Panchang and Prokerala say 14, but many Punjabi homes always keep the 13th. A family from Punjab should choose the demo date.
2. **Holika Dahan and Bhadra:** Bhadra lasts until 05:14 on 22 March (HT). The published evening muhurat falls inside it. Some priests may prefer the early morning time (05:14 to 06:29 in Jaipur). A Jaipur priest should confirm.
3. **Holika Dahan customs:** in some families a new bride does not watch the first fire. The invitation does not mention it.
4. **Uttarayan:** somebody from the old city of Ahmedabad should look at the terrace, the minarets and the wording on string and tukkals. Check the current state rules on string and lanterns.
5. **Haldi-kunku:** the demo welcomes "all the women". Some families still follow the older custom of inviting married women only.
6. **Dussehra:** all the effigies have dark faces. This is common in effigies, but one person from the community should say if it feels right. Ravan is also honoured in some places.
7. **Navratri food:** fafda jalebi and dabeli are not fasting food. The demos also offer fasting food; a Gujarati host should confirm the menu.
8. **Holi thandai:** a host may want to say that it has no bhang.
9. **All mother-tongue lines** (Hindi, Marathi, Gujarati, Punjabi): one native reader each, on a real phone. The Gujarati display fonts are very decorative.
