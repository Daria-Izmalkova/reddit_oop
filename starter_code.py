import re


def clean_text(text):
    """Return cleaned text: remove URLs and normalize whitespace."""
    # TODO: remove URLs
    # TODO: normalize whitespace and trim
    pass


class RedditPost:
    """Represent one Reddit post."""

    def __init__(self, text, source):
        # TODO: initialize attributes
        pass

    def clean_text(self):
        # TODO: clean self.text and update self.cleaned
        pass

    def word_count(self):
        # TODO: return word count
        pass

    def character_count(self):
        # TODO: return character count
        pass

    def display(self):
        # TODO: print a summary without exposing full post text
        pass


class RedditDataset:
    """Store and manage RedditPost objects from one source."""

    def __init__(self, source):
        # TODO: initialize source and posts
        pass

    def load_from_file(self, filename):
        # TODO: read one post per non-empty line and create objects
        pass

    def clean_posts(self):
        # TODO: clean, remove empty posts and deduplicate
        pass

    def post_count(self):
        # TODO: return number of posts
        pass

    def average_word_count(self):
        # TODO: return average word count, or 0 for an empty dataset
        pass

    def average_character_count(self):
        # TODO: return average character count, or 0 for an empty dataset
        pass

    def longest_post(self):
        # TODO: return the post with greatest character count, or None
        pass

    def shortest_post(self):
        # TODO: return the post with smallest character count, or None
        pass


class RedditAnalyzer:
    """Compare two RedditDataset objects."""

    def __init__(self, dataset_a, dataset_b):
        # TODO: initialize attributes
        pass

    def compare_post_counts(self):
        # TODO: return counts for both datasets
        pass

    def compare_average_word_count(self):
        # TODO: return averages for both datasets
        pass

    def compare_average_character_count(self):
        # TODO: return averages for both datasets
        pass

    def print_summary(self):
        # TODO: print a concise comparative summary
        pass


if __name__ == "__main__":
    # TODO: load, clean, and compare both datasets.
    # Files should be in the same directory as this script.
    pass
