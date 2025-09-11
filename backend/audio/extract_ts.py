import re
from collections import Counter

class TranscriptProcessor:

    def __init__(self, transcript):
        self.transcript = transcript

    def extract_repetitions(transcript):
        # Extracts repeated words or phrases from a transcript

        # Normalize transcript: lowercase and remove punctuation
        transcript = transcript.lower()
        transcript = re.sub(r'[^\w\s]', '', transcript)

        words = transcript.split()
        n = len(words)
        repetitions = []

        # Check for repeated phrases of length 1 to 3
        for length in range(1, 4):
            for i in range(n - length):
                phrase = ' '.join(words[i:i + length])
                for j in range(i + length, n - length + 1):
                    if ' '.join(words[j:j + length]) == phrase:
                        repetitions.append(phrase)

        # Count occurrences of each repeated phrase
        repetition_counts = Counter(repetitions)
        
        return repetition_counts

    def extract_stutters():
        pass

