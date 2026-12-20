"""Structured (JSON) logs: one line per event, easy to search and chart."""
import json
import logging
import sys
import time
import uuid

logger = logging.getLogger('product')
if not logger.handlers:                          # Streamlit re-imports: add once
    handler = logging.StreamHandler(sys.stdout)  # containers log to stdout
    handler.setFormatter(logging.Formatter('%(message)s'))
    logger.addHandler(handler)
    logger.propagate = False
logger.setLevel(logging.INFO)


def log_event(event, **fields):
    """Write one JSON line. Log counts and lengths, never the question text,
    names, phone numbers or any other personal data."""
    record = {'ts': time.strftime('%Y-%m-%dT%H:%M:%S'), 'event': event,
              'request_id': fields.pop('request_id', uuid.uuid4().hex[:8]),
              **fields}
    logger.info(json.dumps(record, ensure_ascii=False))
    return record
