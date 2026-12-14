""" CLI entry point for the RAG system."""
import fire

class RagCLI:
    """Command-line interface for RAG pipeline."""
    def index(self, max_chunk_size: int = 2000) -> None:
        """Index data/raw/ into data/processed/."""
        print("index: not implement yet")

    def search(self, query:str , k:int = 10) -> None:
        """Print the top-k source for a single query."""
        if not query or not query.strip():
            print("Error: query is empty.")
            return
        if k <= 0:
            print("Error: k must be a positive integer.")
            return
        print("search: not implemented yet")

    def search_dataset(
            self,
            dataset_path: str,
            k:int= 10,
            sava_directory: str = "data/output/search_results",
    ) -> None:
        """Search a whole dataset and save StudentSearchResults."""
        print("search_dataset: not implemented yet")
    def answer(self,query: str,k: int= 10) -> None:
        """Answer a single query."""
        print("answer: not implemented yet")
    def answer_dataset(
            self,
            student_search_results_path:str,
            save_directory:str = "data/outpuy/search_results_and_answer",
    ) -> None:
        """Generate answers for a dataset of search results."""
        print("answer_dataset: not implemented yet")
    def evalute(
            self,
            student_search_results_path: str,
            dataset_path: str,
            k: int = 5, 
    ) -> None:
        """Compute our own recall@k (for personal testing)."""
        print("evaluate: not implemented yet")
def main() -> None:
        """Run the Fire CLI."""
        fire.Fire(RagCLI)

if __name__ == "__main__":
        main()