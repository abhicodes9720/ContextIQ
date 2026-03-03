from fastapi import HTTPException

async def validate_file(file):
    """Validates file type, size, and basic integrity."""
    allowed_extensions = (".pdf", ".docx", ".txt", ".md")
    if not file.filename.lower().endswith(allowed_extensions):
        raise HTTPException(status_code=400, detail="Invalid file type.")

    # Check for empty file (0 bytes)
    await file.seek(0, 2)  # Move pointer to end
    file_size = await file.tell()
    if file_size == 0:
        raise HTTPException(status_code=400, detail="File is empty (0 bytes). Please upload a valid document.")

    await file.seek(0)  # Reset pointer for subsequent file use

    # VERY basic format integrity check (by magic bytes for pdf)
    if file.filename.lower().endswith(".pdf"):
        header = await file.read(4)
        await file.seek(0)
        if header != b'%PDF':
            raise HTTPException(status_code=400, detail="This does not appear to be a valid PDF file.")

    # You can add more integrity checks for other formats here if needed

    return True
