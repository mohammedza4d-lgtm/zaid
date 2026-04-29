# summarizer.py
# AI Summarization for Manufacturing Compliance
# Using Sumy and NLTK

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer  # Latent Semantic Analysis
from sumy.summarizers.lex_rank import LexRankSummarizer
from sumy.summarizers.luhn import LuhnSummarizer

def summarize_document(file_path, summarizer_type="lsa", sentence_count=5):
    """
    Summarizes a text file into a fixed number of sentences.
    
    :param file_path: Path to the text file
    :param summarizer_type: Type of summarizer ('lsa', 'lexrank', 'luhn')
    :param sentence_count: Number of sentences in summary
    :return: List of summarized sentences
    """
    # Parse the document
    parser = PlaintextParser.from_file(file_path, Tokenizer("english"))

    # Choose summarizer
    if summarizer_type == "lsa":
        summarizer = LsaSummarizer()
    elif summarizer_type == "lexrank":
        summarizer = LexRankSummarizer()
    elif summarizer_type == "luhn":
        summarizer = LuhnSummarizer()
    else:
        raise ValueError("Invalid summarizer type. Choose 'lsa', 'lexrank', or 'luhn'.")

    # Generate summary
    summary = summarizer(parser.document, sentence_count)
    return [str(sentence) for sentence in summary]


if __name__ == "__main__":
    # Example usage
    file_path = "manufacturing_policy.txt"  # Replace with your text file
    summary_sentences = summarize_document(file_path, summarizer_type="lsa", sentence_count=5)

    print("\n--- Manufacturing Compliance Summary ---\n")
    for i, sentence in enumerate(summary_sentences, 1):
        print(f"{i}. {sentence}")
