# 0017. A client gallery can ask the client to choose photographs

- **Date**: 2026-11-16
- **Status**: Accepted
- **Affects**: functional_design.md (client galleries); technical_design.md §8

## Context

A client gallery delivered photographs: the client entered the password and downloaded
everything. In practice a shoot often produces more photographs than the agreement covers,
and the client first has to say which ones they want. That was happening by email, with
filenames typed by hand.

Prices are agreed per client, so the site must not show or imply one.

## Decision

A gallery can be switched to a mode where the client chooses. In that mode:

- **Nothing can be downloaded.** The originals and the ZIP answer 404, and the page shows
  the photographs at screen size only, with the same copy deterrents as the public pages.
  Otherwise the choice would decide nothing.
- **The client ticks photographs** and can save a half-made choice. An optional number of
  included photographs is shown, and choosing more shows a neutral notice with no price.
- **Confirming locks the choice** and mails the owner the filenames and an optional note.
  Only the owner can reopen it, from the admin.

The choice is stored on the gallery's photographs, so it is deleted with them when the
gallery expires. The owner's copy is the email.

Delivery afterwards is the owner's decision: switch the mode off, which turns downloads on
for everything in the gallery, or make a new gallery with the finished photographs.

## Consequences

A gallery not in this mode behaves exactly as before.

Screen-size copies are still copies. The mode stops the originals being taken, not a
screenshot.

The page works without JavaScript; the count while ticking is the only thing that needs it.
