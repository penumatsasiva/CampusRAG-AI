from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

from src.config import DATA_DIR

def load_pdfs(paths=None):
    docs=[]
    if paths is None:
        paths=list(DATA_DIR.glob("*.pdf"))
    for path in paths:
        path=Path(path)
        loaded=PyPDFLoader(str(path)).load()
        for d in loaded:
            d.metadata["source"] = path.name
            d.metadata["page"] = int(d.metadata.get("page", 0)) + 1
        docs.extend(loaded)
    return docs


if __name__ == "__main__":
    paths = list(DATA_DIR.glob("*.pdf"))
    load_pdfs(paths)
