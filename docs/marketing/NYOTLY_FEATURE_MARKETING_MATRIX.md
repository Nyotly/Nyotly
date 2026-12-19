# NYOTLY — Feature Marketing Matrix

19 Dec 2026. Evidence for every row is in `NYOTLY_COMPLETE_FEATURE_INVENTORY.md`. Copy on the site may only use rows marked **Approved** or **With limitations** (and then only with the limitation stated or implied).

**Gate for the whole management platform:** one live check by the owner that My Invitations works with a real order (sign in, add a test guest, open their personal link, remove the guest). Until then the new page stays on its branch.

| Feature | Actual implementation | Test status | Marketing status | How to say it (and what never to say) |
|---|---|---|---|---|
| Interactive invitation designs | Live catalogue on `/invitations` (count comes from the database) | Live, checked | Approved to advertise | — |
| Free full preview | `/preview/<design>` for every design | Live | Approved to advertise | — |
| Personalisation | Builder + editor; functions, venues, photos, family, music | Live (developer-tested) | Approved to advertise | "as included in each design" |
| Edit after publishing | Private draft → "Save changes" publishes | Developer-tested | Approved to advertise | Say guests see the update next time they open the link. **Never** "guests are notified" |
| Version history / restore | Restore copies an old version to the draft | Developer-tested | Approved to advertise | Restore does not publish by itself |
| My Invitations sign-in | Mobile number + Order ID, 24 h session, no OTP/password | Developer-tested; sign-in page live | Approved to advertise (after live check) | Keep exactly this method. Never suggest OTP, passwords or accounts |
| Payment receipt | Receipt with Order ID, print/PDF | Developer-tested | Approved to advertise | "Payment receipt". **Never** "GST invoice" or "tax invoice" |
| Helpers with roles | 4 roles, own links, removable | Developer-tested | Approved to advertise | — |
| Guest list (add, groups, VIP, notes) | Up to 3,000 guests | Developer-tested | Approved to advertise | — |
| Import / export | Paste or CSV in, CSV out | Developer-tested | Advertise with limitations | "Paste from Excel or Google Sheets, or upload a CSV". Never "Excel import" alone |
| Family invitations / plus-ones | Party-size allowance per household | Developer-tested | Advertise with limitations | "Invite a family with a set number of people". No named plus-ones |
| Personalised guest links | Signed per-guest link, greets by name, invited functions only, switch off / replace | Developer-tested | Approved to advertise | — |
| Per-guest open status | First open, visits, replied | Developer-tested | Approved to advertise | "Opened" = opened in a browser; previews excluded |
| RSVP yes / no / maybe + guest count | Live on demo (form opened) + server validation | Live + developer-tested | Approved to advertise | — |
| Function-wise RSVP | Setting; per-function answers and counts | Developer-tested | Approved to advertise | "When you turn it on". Needs 2+ functions |
| Meal preferences | 5 fixed options with counts | Developer-tested | Approved to advertise | — |
| Dietary / accessibility / stay / transport | Optional fields | Code-verified | Approved to advertise | "Optional questions you can switch on" |
| Custom questions | Up to 8 | Developer-tested | Approved to advertise | — |
| RSVP deadline | Shown and enforced | Code-verified, shown live | Approved to advertise | — |
| RSVP change history | Kept per reply | Developer-tested | Approved to advertise | — |
| Multiple functions | Up to 16 functions in the editor; function-wise RSVP and check-in cover the first 12 | Live on demo (4 functions) | Approved to advertise | Every live design has an events section; no design-specific claims |
| WhatsApp sharing | Click-to-chat with personal link + template | Code-verified | Advertise with limitations | "WhatsApp opens with the message ready; you press send". **Never** "we send", "automated", "delivered", "read" |
| Message templates & audiences | 5 templates, 6 audiences | Code-verified | Approved to advertise | — |
| Message history | Logs that WhatsApp was opened / text copied | Code-verified | Advertise with limitations | Never call it delivery status |
| Scheduled reminders | Saved, never sent | Code-verified | **Do not advertise yet** | Remove "reminders" as an automatic feature anywhere |
| Automated messages / notifications | None | — | **Needs implementation** | Paid provider required |
| Host RSVP alerts (email/SMS) | Setting only | — | **Needs implementation** | — |
| Visits vs requests vs unique | Server-side, previews/bots excluded | Developer-tested | Approved to advertise | Unique visitors are **estimated** |
| Guest activity & sections seen | Beacons | Code-verified | Approved to advertise | — |
| Insights | Rule-based, labelled estimates | Code-verified | Approved to advertise | Never "AI predictions" |
| QR entry pass | Personal links, printable | Developer-tested | Approved to advertise | — |
| QR / code check-in | BarcodeDetector camera, code, name search | Developer-tested | Advertise with limitations | "Scan, type the pass code or search by name". Camera scan mainly Chrome on Android |
| Function-wise attendance & arrivals | Per function, duplicate-proof | Developer-tested | Approved to advertise | — |
| Coordinator access | Event coordinator role | Developer-tested | Approved to advertise | — |
| Tables | Table names + per-guest table + table plan list | Code-verified | Advertise with limitations | "Assign tables". Never "seating chart" or "drag and drop" |
| Catering report | Per function, meals, CSV | Code-verified | Approved to advertise | — |
| Wishes, guest photos, memories page, archive | Moderated | Code-verified | Approved to advertise | Guest photos via personal links only |
| My Hub favourites / recently viewed | localStorage | Live | Advertise with limitations | "On this device" |
| Customer support | Email, WhatsApp, help centre | Live | Approved to advertise | — |
| Customer numbers, reviews, ratings, "best" | None exist | — | **Do not advertise** | Never invent |

## Existing site copy that needs a small correction

| Where | Current text | Issue | Fix on branch |
|---|---|---|---|
| Home FAQ 05 "Can guests RSVP?" | "You see every response in your editor and can download them as a spreadsheet." | Responses are now in My Invitations | Updated |
| Home FAQ 06 "Can I update details after purchase?" | "Open your private editing link … Guests see the updated invitation straight away" | Now also through My Invitations; guests see it when they next open the link | Updated |
| Home step 04 "Manage" | "Track replies, guests and reminders" | Reminders do not send automatically | Changed to "replies, guests and check-in" |
| `llms.txt` facts | "Price: ₹999 per invitation"; "a private editing link is used"; RSVP seen via private link | Price shown is the first design's; the dashboard is missing | Updated (price range from live data, My Invitations described) |
| Pricing page | "with reminders you send on WhatsApp" | Accurate (you send) | No change |
| Help page | "After purchase you get a private editing link" | True but incomplete | Not changed (outside this page set); listed in remaining work |
