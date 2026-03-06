metrics = {
    "accounts_processed": 0,
    "accounts_skipped": 0,
    "errors": 0
}


def record_processed():
    metrics["accounts_processed"] += 1


def record_skipped():
    metrics["accounts_skipped"] += 1


def record_error():
    metrics["errors"] += 1


def get_metrics():
    return metrics