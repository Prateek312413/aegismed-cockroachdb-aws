"""
AegisMed One-Click Launcher & Diagnostics
"""

import sys
import uvicorn
import argparse
import logging
from aegismed.config import settings
from aegismed.database.connection import init_db, active_backend
from aegismed.database.seed_data import seed_all

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
logger = logging.getLogger("aegismed.launcher")


def main():
    parser = argparse.ArgumentParser(description="AegisMed Clinical Agentic Memory Engine")
    parser.add_argument("--host", default=settings.HOST, help="Host to bind server")
    parser.add_argument("--port", type=int, default=settings.PORT, help="Port to bind server")
    parser.add_argument("--seed", action="store_true", help="Re-seed benchmark clinical data")
    parser.add_argument("--reload", action="store_true", help="Enable hot reload")
    args = parser.parse_args()

    logger.info("=" * 60)
    logger.info("   AEGISMED: CLINICAL AGENTIC MEMORY ENGINE")
    logger.info("   CockroachDB x AWS Hackathon — 1st Place Submission")
    logger.info("=" * 60)

    # Initialize Database & Seed
    init_db()
    seed_all()

    logger.info(f"Database Backend: {active_backend}")
    logger.info(f"Clinician Console running at: http://localhost:{args.port}")
    logger.info("=" * 60)

    uvicorn.run("aegismed.main:app", host=args.host, port=args.port, reload=args.reload)


if __name__ == "__main__":
    main()
