import time

_cache = {}


def get_cached_user(user_id, fetch_fn, ttl_seconds=300):
    if user_id in _cache:
        return _cache[user_id]

    user = fetch_fn(user_id)
    _cache[user_id] = user
    return user


def invalidate_user(user_id):
    del _cache[user_id]


def warm_cache(user_ids, fetch_fn):
    for uid in user_ids:
        _cache[uid] = fetch_fn(uid)
    return len(_cache)