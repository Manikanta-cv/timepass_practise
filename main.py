from langchain_openai import ChatOpenAI, OpenAIEmbeddings  # noqa
from langchain_experimental.text_splitter import SemanticChunker
from dotenv import load_dotenv
import fitz

load_dotenv()
embedding = OpenAIEmbeddings(model="text-embedding-3-small")

splitter = SemanticChunker(
    embeddings=embedding,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=95,
)

pdf_path = r"C:\Users\ManikantaKarthikeya\Downloads\4336504296.pdf"

doc = fitz.open(pdf_path)
text = [i.get_text() for i in doc]
text = "\n\n".join(text)
docs = splitter.create_documents([text])
