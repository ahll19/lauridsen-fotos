"""Mail to the owner about a client gallery."""

import logging

from django.conf import settings
from django.core.mail import EmailMessage
from django.utils import translation
from django.utils.translation import gettext as _

logger = logging.getLogger(__name__)


def notify_owner_of_selection(gallery):
    """
    Tell the owner which photographs a client confirmed. Returns whether it was sent.

    Written in the site's own language whatever language the client reads the gallery in.
    The selection is already stored when this runs, so a failed mail loses nothing: the
    admin shows the same list.
    """
    with translation.override(settings.LANGUAGE_CODE):
        names = [photo.filename for photo in gallery.selected_photos()]
        # Labels are fetched outside the f-strings: xgettext does not look inside them.
        gallery_label, client_label, chosen_label = _("Gallery:"), _("Client:"), _("Chosen:")
        included_label, extra_label = _("Included:"), _("More than included:")
        lines = [
            f"{gallery_label} {gallery.label}",
            f"{client_label} {gallery.client_name or '—'}",
            f"{chosen_label} {len(names)}",
        ]
        if gallery.included_count is not None:
            lines.append(f"{included_label} {gallery.included_count}")
            lines.append(f"{extra_label} {gallery.extra_count(len(names))}")
        lines += ["", _("Note from the client:"), gallery.selection_note or "—", ""]
        lines += names
        message = EmailMessage(
            subject=_("Photographs chosen: %(label)s") % {"label": gallery.label},
            body="\n".join(lines),
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.OWNER_EMAIL],
        )
    try:
        message.send()
    except Exception:
        logger.exception("Gallery %s: the selection mail could not be sent", gallery.slug)
        return False
    return True
