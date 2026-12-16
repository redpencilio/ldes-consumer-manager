import os
CONSUMER_IMAGE = os.getenv("CONSUMER_IMAGE") or "redpencil/ldes-consumer:feature-support-batch-processing-members"
MU_NETWORK = os.getenv("MU_NETWORK")
CONTAINER_LABEL="io.redpencil.ldes-consumer-manager"
COMPOSE_PROJECT = os.getenv("COMPOSE_PROJECT", None)
CRON_PATTERN=os.getenv("CRON_PATTERN", "0 * * * * *")
DEFAULT_REQUESTS_PER_MINUTE = int(os.getenv("DEFAULT_REQUESTS_PER_MINUTE", 150))
DEFAULT_REPLACE_VERSIONS = bool(os.getenv("DEFAULT_REPLACE_VERSIONS", True))
REMOVE_CONTAINERS_ON_DELETE = bool(os.getenv("REMOVE_CONTAINERS_ON_DELETE", False))
DATASET_GRAPH =os.getenv("DATASET_GRAPH", "http://mu.semte.ch/graphs/public")
CONSUMER_STATE_DIR = os.getenv("CONSUMER_STATE_DIR", None)
MEMBER_BATCH_SIZE = int(os.getenv("CONSUMER_BATCH_SIZE", 1))
MEMBER_BATCH_DELAY_MS = int(os.getenv("CONSUMER_BATCH_DELAY_MS", 0))
MEMBER_BATCH_TIMEOUT_MS = int(os.getenv("CONSUMER_BATCH_TIMEOUT_MS", 1000))
