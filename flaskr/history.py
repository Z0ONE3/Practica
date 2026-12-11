
"""Persistence operations for previous versions of blog posts."""

from .db import get_db


def save_previous_version(post_id, old_title, old_body, new_title, new_body):
    """Store the current post state if its content will change."""

    if old_title == new_title and old_body == new_body:
        return False

    db = get_db()
    db.execute(
        "INSERT INTO post_history (post_id, title, body) VALUES (?, ?, ?)",
        (post_id, old_title, old_body),
    )
    return True


def get_post_history(post_id):
    """Return all saved versions of one post, newest first."""

    return get_db().execute(
        "SELECT id, post_id, title, body, changed_at "
        "FROM post_history WHERE post_id = ? "
        "ORDER BY changed_at DESC, id DESC",
        (post_id,),
    ).fetchall()


def get_post_version(post_id, version_id):
    """Return a version belonging to the requested post."""

    return get_db().execute(
        "SELECT id, post_id, title, body, changed_at "
        "FROM post_history WHERE post_id = ? AND id = ?",
        (post_id, version_id),
    ).fetchone()
