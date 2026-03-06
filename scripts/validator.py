from config import REQUIRED_FIELDS

def validate_memo(memo):

    for field in REQUIRED_FIELDS:

        if not memo.get(field):

            memo["questions_or_unknowns"].append(
                f"{field} not specified in transcript"
            )

    return memo