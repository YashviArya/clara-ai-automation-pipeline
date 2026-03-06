def generate_changelog(old, new):

    changes = []

    for k in new:

        if old.get(k) != new.get(k):

            changes.append({
                "field": k,
                "old": old.get(k),
                "new": new.get(k)
            })

    return changes