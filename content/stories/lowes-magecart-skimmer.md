---
title: "Magecart on lowes.com: a skimmer hidden in Lowe's own CDN file"
slug: lowes-magecart-skimmer
draft: true
status: developing
summary: "A React file on Lowe's own CDN was modified on 2026-12-15 to load a card skimmer on the cart and checkout pages. It was reverted in about nine and a half hours, and a one-year cache header kept infected copies alive in browsers and on some edge servers afterwards."
episodes: []
assigned: 12
cves: []
controls: ["16"]
vendors: ["Lowe's", "Report URI"]
products: ["lowes.com cart and checkout", "React 18.3.1 served from the Lowe's CDN", "WebRTC data channels", "Cloudflare TURN"]
actors: []
disclosure: []
law: ""
open_questions:
  - q: "Has Lowe's or Akamai confirmed the compromise publicly, and how many customers were exposed?"
    raised: 12
    check: "Lowe's corporate statements, Akamai, state breach notifications, and any class action filing in the following weeks."
    closed: null
    answer: ""
    note: "Report URI says it does not know how many customers were affected and reported the file to Lowe's and Akamai on 2026-12-15 18:46 UTC [1]."
  - q: "How was the file on Lowe's own CDN modified: pipeline access, stolen credentials, or something else?"
    raised: 12
    check: "Any Lowe's or Akamai post-incident statement, and whether the same actor's other hits explain the access path [1] [2]."
    closed: null
    answer: ""
    note: "Unknown as of 2026-12-17. Report URI also says it does not know how far the attacker's access extended or whether other Lowe's resources were modified [1]."
  - q: "Who is running this campaign, and will the other affected organisations be named?"
    raised: 12
    check: "Further Report URI posts, and coverage naming other victims [1] [2]."
    closed: null
    answer: ""
    note: "Report URI links more than 80 throwaway loader domains to the same operator and says it is contacting other affected organisations without naming them [1]."
  - q: "Does the UserWay widget compromise on 2026-12-17 and the Optimizely attack on 2026-11-16 belong to the same group?"
    raised: 12
    check: "The RSA key and infrastructure overlap between the posts on the same blog [1]."
    closed: null
    answer: ""
    note: "Every skimmer collected from this operator carries the same RSA public key, which is the comparison to make [1]. Not established for UserWay or Optimizely as of 2026-12-17."
  - q: "Has anyone other than Report URI observed the Lowe's compromise independently?"
    raised: 12
    check: "Security press and any Akamai statement [2]."
    closed: null
    answer: ""
    note: "Secondary coverage exists but traces back to the same post [2]."
verify:
  - "Report URI is the only first-hand source, and its demonstration was its own test order on the live Lowe's checkout. Nobody has replicated it independently. Say so when describing the theft."
  - "PCI DSS v4.0.1 requirement numbers 6.4.3 and 11.6.1 are quoted from the Report URI post. Read the standard before presenting the requirement text on air."
  - "The jsDelivr half of the story comes from secondary coverage, not from the Report URI post, and has not been checked here."
  - "The one-year cache header is the part most likely to be misstated on air: browsers that loaded the file while it was tampered can keep using it for up to a year, and no CDN purge reaches them."
lastmod: 2026-12-17
---

## What happened

On 2026-12-15 at 09:53:27 UTC, a JavaScript file served from Lowe's own CDN,
`www.lowescdn.com/mfe/frw_comm_deps/latest/react@18.3.1.js`, was modified so that
`lowes.com` cart and checkout pages loaded a payment card skimmer. The file was 316
characters longer than the clean copy, and the only change was an added function called
`mhVendorsSearchInit` that injects one more script into the page. [1] The tampered copy was
live for roughly nine and a half hours before it was restored byte for byte to the 2026-12-07
copy at 19:29:34 UTC. [1] Report URI found it because it monitors client-side behaviour, and
it confirmed the theft itself by running a test card through Lowe's live checkout, where the
skimmer fired on the Place Order button and sent the data. [1] The interesting part is where
the stolen data went: not in an HTTP request, but over an encrypted WebRTC data channel, so
nothing appears in the browser's Network tab. [1]

## Timeline

All times UTC. [1]

- **2026-12-07:** the clean copy of `react@18.3.1.js` is on the Lowe's CDN.
- **2026-12-07 04:23:** `topadi.com` is registered.
- **2026-12-14 18:26:** the Lowe's-specific loader is already online on `topadi.com`.
- **2026-12-15 09:53:27:** the file on the Lowe's CDN is modified, per its Last-Modified header.
- **2026-12-15 17:55:** Report URI captures a `lowes.com/cart` load fetching the loader from the modified file.
- **2026-12-15 18:46:** Report URI reports it to Lowe's and Akamai.
- **2026-12-15 19:14:** with a test order and a test card, the skimmer fires and sends.
- **2026-12-15 19:29:34:** the file is restored, byte for byte identical to the 2026-12-07 copy.
- **2026-12-15 23:12 to 2026-12-16 01:25:** some CDN edge servers still serve the infected copy, and a portion of US requests get it until 01:48.
- **2026-12-16 10:29:** the attacker's infrastructure stops serving the Lowe's payload.

## Confirmed

- The file on Lowe's CDN was modified and later restored byte for byte, with the hashes published: tampered `71f3f0c3e7648675194fefa1f02818e4568cbdca6d7542138a7c8174b1a0bbbf`, clean `e51ff17f8f924c283d2c95280f9213c76f738ed131d30649a7d1a073a0e38d48`. [1]
- The added function names and globals are published: `mhVendorsSearchInit` in the React file, `window.quickfetch` and `window.KghRtc` in the loader, `window.__azCardMonitor` and a browser event called `form-encrypted-sent` in the skimmer, and a WebRTC data channel labelled `json` with `iceTransportPolicy: "relay"`. [1]
- The loader domain only returns its script when the Referer is a Lowe's page, and returns an empty 200 otherwise. [1]
- The skimmer targets Lowe's own field names and selectors, reads `cardNumber`, `securityCode` and `expiryDate`, and ignores masked values. [1]
- Report URI demonstrated theft on the live site with a test card, and says it does not know how many customers were affected. [1]
- The file is served with `Cache-Control: max-age=31536000`, so a browser that loaded it while tampered can keep using it for up to a year. [1]
- The same operator is running the same approach against other sites: more than 80 throwaway loader domains, six-letter `.com` names registered in early December through the same registrar and fronted by the same CDN endpoint. [1]

## Vendor-attested

- Report URI's own account of detection, which is also its product pitch: its Script Watch, Data Watch, Integrity Policy, CSP Integrity, JS Time Machine, Connection Allowlist and Threat Intelligence features would each have flagged something in this attack. [1]
- Report URI's advice: look for scripts you did not add in your own static files as well as third-party ones, add `script-src` and `connect-src` to your policy, drop `unsafe-eval` where you can, make sure the reports are actually collected, and put integrity and `crossorigin` attributes on static versioned scripts even those on your own CDN. [1]
- Its cleanup advice is the operationally useful part: if a static file is ever tampered with, purge the CDN and change the URL the pages load it from, because reverting the contents does not reach browsers holding a one-year cached copy. [1]

## Assessed

- Report URI assesses that this was not a third-party dependency problem: the malicious code was embedded in a file hosted on Lowe's own CDN, and it does not know how the file was modified, how far the access extended, or whether other resources were modified. [1]
- It assesses the same attacker is behind a wider campaign: more than 80 loader domains, the same RSA public key embedded in every skimmer it has collected, each written for a different checkout, with other sites reached through their own files and templates and through third-party services. Lowe's is the largest site it has seen where the attacker changed the company's own file. [1]
- The delivery chain it documented: ask `lowes.bigbullmarketing.com/_cf/ice` for a list of TURN relay servers inside an encrypted envelope whose key is hard-coded in the loader, open a WebRTC connection restricted to those relays, exchange details with `lowes.bigbullmarketing.com/_cf/rel`, then receive the skimmer in chunks down a data channel, check its SHA-256, `eval` it and return a receipt. [1]
- The exfiltration it documented: on a click of the Place Order button, build one string of name, address, city, state, postcode, phone, email, card number, CVV and expiry, encrypt it with an RSA public key embedded in the skimmer, send it as `encrypted_form_data`, and close the connection 300 milliseconds later. [1]
- Reporting at a secondary outlet describes the same day's activity against jsDelivr as well, and frames it as one campaign abusing both CDNs. That detail does not come from the Report URI post and has not been checked here. [2]

## Alleged

- Nobody has been named. No group or individual has been attributed, and nobody has claimed the activity. Treat it as an unattributed card-skimming campaign with a distinctive technical signature. [1]

## Hype check

The headline holds and the primaries support the strongest version of it: a Fortune 100 retailer
served a skimmer from its own CDN, for about nine and a half hours, to real checkout pages. [1]
Four things to keep precise. First, one source: Report URI found it, reported it, demonstrated
it and published it, and nobody has replicated the demonstration. [1] [2] Second, "nine and a
half hours" is the time the tampered file was served, and the exposure window is longer on both
ends, since some edge servers served it for hours after the revert and browsers can hold it for
a year. [1] Third, the number of affected customers is unknown, and Lowe's has not published
anything. [1] Fourth, the WebRTC detail is a hiding technique rather than a new class of attack:
the skimmer is ordinary Magecart behaviour, and what hid it was the delivery and the exfiltration
channel. [1] Do not describe it as "undetectable": Report URI's own list of what would have
flagged it, without any prior knowledge of the attacker, is the more useful framing. [1]

## Controls

There is no CIS safeguard scoped to browser-side integrity of a payment page, and this is a case
where naming that is more useful than a strained mapping. The requirements that speak directly to
it are in PCI DSS v4.0.1, quoted here from the Report URI post.

- **PCI DSS v4.0.1 6.4.3 and 11.6.1:** manage every change to scripts on payment pages, and detect changes and tampering on those pages. The compromise was an unauthorised modification to an existing, trusted resource, which is exactly the case those two requirements name: knowing what scripts run on your payment pages is the easy half, and knowing when they change is the half that matters here. Verify the requirement text before quoting it on air. [1]
- **CIS 16.1, Establish and Maintain a Secure Application Development Process:** the change-management half applies, since a file that ships to customers changed without authorisation. Control 16 is scoped to the security life cycle of software you develop, host or acquire, and it does not hold anyone to detecting tampering in the customer's browser, so say that plainly. [1]
- **Subresource Integrity and immutable URLs:** the architectural answer. The CDN already sent `Access-Control-Allow-Origin: *` for the file, so the page could have loaded it with `integrity` and `crossorigin="anonymous"` and refused the modified copy, provided the attacker could not also change the page. Long cache lifetimes for static assets are only safe when the URL changes whenever the contents change. [1]
- **Content Security Policy as a reporting channel, not just a blocker:** `script-src` and `connect-src` with reports going somewhere, because a policy nobody collects reports from cannot tell anyone anything. Report URI's point that this attacker also edits CSP rather than removing it is worth carrying into any segment about policy. [1]
- **NIS2 / ENISA:** not mapped yet.

## On the show

- None yet. Assigned to EP12.

## Corrections

- None yet.

## Sources

1. [Report URI: Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer](https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/). Published 2026-12-16, read 2026-12-17. Tier: vendor research, first-hand, with the theft demonstrated on the live site.
2. [Prime Reports: Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers](https://primereports.org/hackers-abuse-jsdelivr-and-lowes-cdns-to-deploy-webrtc-payment-card-skimmers/). Published 2026-12-17, read 2026-12-17 via the search result summary only, not fetched in full. Tier: reporting (secondary outlet, content traces back to source 1).
