import pandas as pd
from langchain_core.documents import Document

class DataConverter:
    def __init__(self,file_path:str):
        self.file_path = file_path

    def convert(self):
        df = pd.read_csv(self.file_path, encoding="latin1")[["ProductName", "Review"]]
        df = df.dropna(subset=["Review"])
        df = df.head(450)

        docs = [
            Document(
                page_content=str(row["Review"]),
                metadata={"productName": str(row["ProductName"])},
            )
            for _, row in df.iterrows()
        ]
        return docs