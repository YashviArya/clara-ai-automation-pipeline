import os
import json
import logging

from extractor import extract_account_info
from validator import validate_memo
from agent_generator import generate_agent
from updater import update_memo
from changelog import generate_changelog
from config import DATASET_DEMO, DATASET_ONBOARD, OUTPUT_DIR
from metrics import record_processed, record_skipped, record_error, get_metrics


# ---------------- LOGGING CONFIG ----------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)


# ---------------- UTIL FUNCTIONS ----------------

def save_json(path, data):

    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def already_processed(account_id):

    """Check if v2 already exists (idempotency check)"""

    path = f"{OUTPUT_DIR}/{account_id}/v2/memo.json"
    return os.path.exists(path)


# ---------------- MAIN PIPELINE ----------------

def run_pipeline():

    demo_files = sorted(os.listdir(DATASET_DEMO))
    onboarding_files = sorted(os.listdir(DATASET_ONBOARD))

    for i, file in enumerate(demo_files):

        account_id = f"acc_{i+1}"

        try:

            logging.info(f"Processing account {account_id}")

            # ---------- idempotency check ----------

            if already_processed(account_id):
                logging.info(f"{account_id} already processed — skipping")
                record_skipped()
                continue

            # ---------- read demo transcript ----------

            with open(f"{DATASET_DEMO}/{file}", encoding="utf-8") as f:
                demo_text = f.read()

            logging.info("Extracting demo information")

            memo = extract_account_info(demo_text)
            memo["account_id"] = account_id

            # ---------- validation ----------

            memo = validate_memo(memo)

            # ---------- generate v1 agent ----------

            logging.info("Generating agent v1")

            agent_v1 = generate_agent(memo, "v1")

            save_json(f"{OUTPUT_DIR}/{account_id}/v1/memo.json", memo)
            save_json(f"{OUTPUT_DIR}/{account_id}/v1/agent_spec.json", agent_v1)

            # ---------- onboarding update ----------

            logging.info("Applying onboarding updates")

            with open(f"{DATASET_ONBOARD}/{onboarding_files[i]}", encoding="utf-8") as f:
                onboarding_text = f.read()

            updated_memo = update_memo(memo.copy(), onboarding_text)

            # ---------- generate v2 agent ----------

            logging.info("Generating agent v2")

            agent_v2 = generate_agent(updated_memo, "v2")

            save_json(f"{OUTPUT_DIR}/{account_id}/v2/memo.json", updated_memo)
            save_json(f"{OUTPUT_DIR}/{account_id}/v2/agent_spec.json", agent_v2)

            # ---------- changelog ----------

            logging.info("Generating changelog")

            changes = generate_changelog(memo, updated_memo)

            save_json(f"{OUTPUT_DIR}/{account_id}/changes.json", changes)

            record_processed()

            logging.info(f"{account_id} processing completed")

        except Exception as e:

            logging.error(f"Error processing {account_id}: {e}")
            record_error()


    # ---------- pipeline summary ----------

    logging.info("Pipeline finished")
    logging.info(f"Metrics: {get_metrics()}")


# ---------------- RUN ----------------

if __name__ == "__main__":
    run_pipeline()