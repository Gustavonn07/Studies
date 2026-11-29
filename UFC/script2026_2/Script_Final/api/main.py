import io
import traceback

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pyhanko.pdf_utils.reader import PdfFileReader
from pyhanko.sign.validation import validate_pdf_signature
from signify.authenticode.signed_file import SignedPEFile

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def detect_format(data: bytes) -> str | None:
    if data.startswith(b"%PDF"):
        return "pdf"
    if data.startswith(b"MZ"):
        return "pe"
    return None


def summarize_pdf_signature(sig) -> dict:
    status = validate_pdf_signature(sig)
    cert = status.signing_cert
    signed_at = status.signer_reported_dt

    return {
        "fieldName": sig.field_name,
        "signer": cert.subject.human_friendly,
        "issuer": cert.issuer.human_friendly,
        "serialNumber": str(cert.serial_number),
        "certValidFrom": cert.not_valid_before.isoformat(),
        "certValidUntil": cert.not_valid_after.isoformat(),
        "signedAt": signed_at.isoformat() if signed_at else None,
        "hashAlgorithm": status.md_algorithm,
        "intact": status.intact,
        "valid": status.valid,
        "trusted": status.trusted,
        "coverage": status.coverage.name if status.coverage else None,
        "summary": status.summary(),
    }


def analyze_pdf(data: bytes) -> list[dict]:
    reader = PdfFileReader(io.BytesIO(data))
    return [summarize_pdf_signature(s) for s in reader.embedded_signatures]


def analyze_pe(data: bytes) -> list[dict]:
    pe = SignedPEFile(io.BytesIO(data))
    result, error = pe.explain_verify()
    ok = error is None
    summary = "OK" if ok else str(error)

    signatures = []
    for index, signed_data in enumerate(pe.iter_signatures()):
        signer = signed_data.signer_info
        cert = next(
            (c for c in signed_data.certificates if c.serial_number == signer.serial_number),
            None,
        )
        counter = getattr(signer, "countersigner", None)
        signed_at = getattr(counter, "signing_time", None)

        signatures.append({
            "fieldName": f"signature-{index + 1}",
            "signer": str(cert.subject.dn) if cert else "Unknown",
            "issuer": str(signer.issuer.dn),
            "serialNumber": str(signer.serial_number),
            "certValidFrom": cert.valid_from.isoformat() if cert else None,
            "certValidUntil": cert.valid_to.isoformat() if cert else None,
            "signedAt": signed_at.isoformat() if signed_at else None,
            "hashAlgorithm": signer.digest_algorithm.__name__,
            "intact": ok,
            "valid": ok,
            "trusted": ok,
            "coverage": None,
            "summary": summary,
        })
    return signatures


@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...)):
    data = await file.read()
    file_format = detect_format(data)

    if file_format is None:
        raise HTTPException(status_code=400, detail="Unsupported file type (use PDF or PE)")

    try:
        signatures = analyze_pdf(data) if file_format == "pdf" else analyze_pe(data)
    except Exception:
        traceback.print_exc()
        raise HTTPException(status_code=400, detail=f"Could not read {file_format.upper()} file")

    return {
        "fileName": file.filename,
        "format": file_format,
        "signatureCount": len(signatures),
        "signatures": signatures,
    }