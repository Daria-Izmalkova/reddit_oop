import re
from collections import Counter as C
from nltk.corpus import stopwords

# added a few words that weren't there for some reason
stops = set(stopwords.words('english')) | {'us', 'would', 'im'}


def clean_text(text: str) -> str:
    """Return cleaned text: remove URLs and normalize whitespace."""
    # remove URLs
    clean = re.sub(r'(https://.+?)\s', '', text)
    # remove special characters
    clean = re.sub(r'[\"?.,!(){}[\]*#@<>+\\]', '', clean)
    # some words look-like-this or people write this/that
    clean = re.sub(r'[/-]', ' ', clean)
    # variants of '
    clean = re.sub(r'[’`]', "'", clean)
    # normalize whitespace
    clean = re.sub(r'(?m)\s+', ' ', clean)
    # trim
    clean = clean.strip()
    return clean


def remove_stopwords(text: str) -> list[str]:
    """Removes stopwords, returns a list of lowercase words"""
    words = [word.lower() for word in text.split() if word.lower() not in stops]
    return words


class RedditPost:
    """Represent one Reddit post."""

    def __init__(self, text: str, source: str):
        self.text = text
        self.source = source  # depression or non-depression
        self.cleaned = False

    def clean_text(self):
        self.text = clean_text(self.text)
        self.cleaned = True

    def word_count(self) -> int:
        return len(self.text.split())

    def character_count(self) -> int:
        return len(self.text)

    def display(self) -> None:
        print(f'Post source: {self.source}')
        print(f'Word count: {self.word_count()}')
        print(f'Character count: {self.character_count()}')


class RedditDataset:
    """Store and manage RedditPost objects from one source."""

    def __init__(self, source: str):
        self.source = source
        if source == 'depression':
            filename = 'dp_posts.tsv'
        elif source == 'non-depression':
            filename = 'nondp_posts.tsv'
        else:
            raise ValueError('source can be "depression" or "non-depression"')
        self.posts = self.load_from_file(filename)

    def load_from_file(self, filename: str) -> list[RedditPost]:
        with open(filename, 'r', encoding='utf-8') as f:
            # ignores empty lines
            raw_posts = [RedditPost(line, self.source) for line in f if line.strip()]
        return raw_posts

    def clean_posts(self) -> None:
        """Cleans the texts of the posts, removes duplicates"""
        # clean post text
        for post in self.posts:
            post.clean_text()
        # remove duplicates
        cleaned = []
        non_duplicated = []
        for post in self.posts:
            # first conjunct filters out remaining empty posts
            if post.text and post.text not in non_duplicated:
                non_duplicated.append(post.text)
                cleaned.append(post)
        self.posts = cleaned

    def post_count(self) -> int:
        """returns number of posts"""
        return len(self.posts)

    def average_word_count(self) -> float:
        """returns average word count in posts"""
        if self.posts:
            word_count = []
            for post in self.posts:
                word_count.append(post.word_count())
            return round(sum(word_count) / len(word_count), 3)
        else:
            return 0

    def average_character_count(self) -> float:
        """returns average character count"""
        if self.posts:
            char_count = []
            for post in self.posts:
                char_count.append(post.character_count())
            return round(sum(char_count) / len(char_count), 3)
        else:
            return 0

    def longest_post(self) -> RedditPost or None:
        """Finds and returns the longest post in the dataset, or None if dataset is empty"""
        longest_post = ''
        max_char = 0
        if self.posts:
            for post in self.posts:
                char_count = post.character_count()
                if char_count > max_char:
                    longest_post = post
                    max_char = char_count
            return longest_post
        else:
            return None

    def shortest_post(self):
        """Finds and returns the shortest post in the dataset, or None if dataset is empty"""
        shortest_post = ''
        # just a random big number
        min_char = 1000
        if self.posts:
            for post in self.posts:
                char_count = post.character_count()
                if char_count < min_char:
                    shortest_post = post
                    min_char = char_count
            return shortest_post
        else:
            return None


class RedditAnalyzer:
    """Compare two RedditDataset objects."""

    def __init__(self, dataset_a: RedditDataset, dataset_b: RedditDataset):
        self.a = dataset_a
        self.b = dataset_b

    def compare_post_counts(self) -> str:
        """Returns the number of posts for each dataset"""
        count_a = len(self.a.posts)
        count_b = len(self.b.posts)
        return (f'Number of posts in {self.a.source}: {count_a}'
                f'\nNumber of posts in {self.b.source}: {count_b}')

    def compare_average_word_count(self) -> str:
        """Returns average word count for each dataset"""
        avg_w_a = self.a.average_word_count()
        avg_w_b = self.b.average_word_count()
        return (f'Average word count in {self.a.source}: {avg_w_a}\n'
                f'Average word count in {self.b.source}: {avg_w_b}')

    def compare_average_character_count(self) -> str:
        """Returns average character count for each dataset"""
        avg_ch_a = self.a.average_character_count()
        avg_ch_b = self.b.average_character_count()
        return (f'Average character count in {self.a.source}: {avg_ch_a}\n'
                f'Average character count in {self.b.source}: {avg_ch_b}')

    def print_summary(self) -> None:
        """Prints a summary of stats for the datasets"""
        print(self.compare_post_counts())
        print(self.compare_average_word_count())
        print(self.compare_average_character_count())


class WordFrequencyAnalyzer:
    """Compares two datasets based on their most frequent words"""

    def __init__(self, data1, data2):
        self.a = data1
        self.b = data2
        self.counted = False

    def clean_and_remove_stops(self) -> None:
        """cleans the texts and removes stopwords"""
        for dataset in [self.a, self.b]:
            dataset.words = []
            for post in dataset.posts:
                post.clean_text()
                dataset.words += remove_stopwords(post.text)

    def make_counters(self) -> None:
        self.a.counts = C(self.a.words)
        self.b.counts = C(self.b.words)
        self.counted = True

    def compare_freq_words(self, n: int = 50) -> str:
        """compares the n (default 50) most frequent words in the datasets.
        reports words in common and words unique to each dataset"""
        if not self.counted:
            self.make_counters()
        a_mc = [word for word, count in self.a.counts.most_common(n)]
        b_mc = [word for word, count in self.b.counts.most_common(n)]
        common_words = set(a_mc) & set(b_mc)
        a_not_b = set(a_mc) - set(b_mc)
        b_not_a = set(b_mc) - set(a_mc)
        return (f'Words common for {self.a.source} and '
                f'{self.b.source} among the {n} most frequent:\n{common_words}\n'
                f'Words in {self.a.source} but not in {self.b.source} among the {n} most frequent:\n{a_not_b}\n'
                f'Words in {self.b.source} but not in {self.a.source} among the {n} most frequent:\n{b_not_a}')

    def write(self) -> None:
        """Writes the words+frequencies into a .tsv file"""
        if not self.counted:
            self.make_counters()
        with open('word_freq.tsv', 'w', encoding='utf-8') as f:
            # column titles
            print(f'{self.a.source} words\t{self.a.source} % count/total\t'
                  f'{self.b.source} words\t{self.b.source} % count/total', file=f)
            # data
            for word_a, word_b in zip(self.a.counts.most_common(), self.b.counts.most_common()):
                print(f'{word_a[0]}\t{(word_a[1] / len(self.a.words)) * 100: .2f}\t'
                      f'{word_b[0]}\t{(word_b[1] / len(self.b.words)) * 100: .2f}', file=f)


def main():
    # initializing the datasets + comparison
    depression = RedditDataset('depression')
    nodepression = RedditDataset('non-depression')
    compare = RedditAnalyzer(depression, nodepression)
    # an example post
    example_post = nodepression.longest_post()
    print('This is the longest non-depression post:')
    example_post.display()
    print()
    # before cleaning
    print('Its text before cleaning:')
    print(example_post.text)
    # after cleaning
    print('Its text after cleaning:')
    example_post.clean_text()
    print(example_post.text)
    print()
    print('Word count and char count have changed:')
    example_post.display()
    print()
    # example output for datasets
    print('Datasets before cleaning: ')
    compare.print_summary()
    depression.clean_posts()
    nodepression.clean_posts()
    print()
    print('After cleaning: ')
    compare.print_summary()
    print()
    # finding and writing the most frequent words
    freq_compare = WordFrequencyAnalyzer(depression, nodepression)
    freq_compare.clean_and_remove_stops()
    print(freq_compare.compare_freq_words(20))
    freq_compare.write()


if __name__ == "__main__":
    main()
