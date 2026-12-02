from backend.services.rate_limiter import check_rate_limit
from backend.database.history_service import save_history
from fastapi import Depends
from groq import RateLimitError
from langchain_core.exceptions import OutputParserException
from pydantic import ValidationError
from backend.auth.dependencies import get_current_user
import time
import logging

from fastapi import APIRouter, HTTPException

from backend.api.schemas import (
    ClaimRequest,
    EvaluationRequest
)


router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": "ClaimGuard AI"
    }


@router.post("/verify", dependencies=[Depends(get_current_user)])
def verify(
    request: ClaimRequest,
    user: dict = Depends(get_current_user)
):

    check_rate_limit(f"verify:{user['id']}", 3)

    claim = request.claim.strip()

    if len(claim) < 3:
        raise HTTPException(
            status_code=400,
            detail="Please enter a valid claim"
        )

    start = time.perf_counter()

    try:

        from backend.workflow.graph import verify_claim

        result = verify_claim(claim, user_id=user["id"])

        response = {
            "status": "success",
            "claim": claim,
            "extracted_claims": result.get(
                "extracted_claims", {}
            ),
            "final_verdicts": result.get(
                "final_verdicts", {}
            ),
            "research_attempts": result.get(
                "research_attempts", 0
            ),
            "execution_time": round(
                time.perf_counter() - start, 2
            )
        }

        save_history(user["id"], claim, response)

        return response

    except (OutputParserException, ValidationError):
        logger.warning("AI structured response validation failed")
        raise HTTPException(
            status_code=502,
            detail="AI returned an invalid response. Please try again."
        )

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="Groq API token limit exceeded. Try again later."
        )

    except Exception:

        logger.exception("Claim verification failed")

        raise HTTPException(
            status_code=500,
            detail="Claim verification failed"
        )


@router.post("/evaluate", dependencies=[Depends(get_current_user)])
def evaluate(
    request: EvaluationRequest,
    user: dict = Depends(get_current_user)
):
    check_rate_limit(f"evaluate:{user['id']}", 1)

    try:

        from backend.evaluation.evaluator import run_evaluation

        return run_evaluation(
            limit=request.limit
        )

    except Exception:

        logger.exception("Evaluation failed")

        raise HTTPException(
            status_code=500,
            detail="Evaluation failed"
        )


from fastapi import UploadFile, File
from pathlib import Path
from uuid import uuid4


@router.post("/upload", dependencies=[Depends(get_current_user)])
def upload_document(
    file: UploadFile = File(...),
    user: dict = Depends(get_current_user)
):

    check_rate_limit(f"upload:{user['id']}", 5)

    filename = Path(file.filename or "").name
    extension = Path(filename).suffix.lower()

    if extension not in [".pdf", ".txt"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and TXT files are supported"
        )

    max_size = 10 * 1024 * 1024
    content = file.file.read(max_size + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Empty file"
        )

    if len(content) > max_size:
        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 10 MB"
        )

    from backend.rag.ingest import (
        DOCUMENT_DIR,
        ingest_single_document
    )

    user_dir = DOCUMENT_DIR / f"user_{user['id']}"
    user_dir.mkdir(parents=True, exist_ok=True)

    saved_path = user_dir / f"{uuid4().hex}_{filename}"

    try:

        saved_path.write_bytes(content)

        result = ingest_single_document(saved_path, user["id"])

        return {
            "status": "success",
            "message": "Document uploaded and indexed successfully",
            "original_filename": filename,
            **result
        }

    except ValueError as error:

        saved_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        saved_path.unlink(missing_ok=True)
        logger.exception("Document upload failed")

        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )
