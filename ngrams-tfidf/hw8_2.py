class TextTracker:
    """
    Store short text snippets under one topic.

    Class variable:
        tracker_count: counts how many TextTracker objects have been created
    Instance variables:
        topic: the name of this tracker
        snippets: a list of snippet strings stored in this tracker
    """

    tracker_count = 0

    def __init__(self, topic):
       self.topic = topic
       self.snippets = []
       TextTracker.tracker_count += 1

    def add_snippet(self, snippet):
        self.snippets.append(snippet)

    def get_total_words(self):
        total_words = 0
        for snippet in self.snippets:
            words = snippet.split(" ")
            total_words += len(words)
        return total_words

    def __len__(self):
        """
        Return the number of snippets stored in this tracker.
        """
        # TODO: complete the method
        return len(self.snippets)

    def __str__(self):
        """
        Return a summary string in the exact format:
        "{topic}: {len(self)} snippets, {self.get_total_words()} words"
        """
        # TODO: complete the method
        return f"{self.topic}: {len(self)} snippets, {self.get_total_words()} words"

    def __add__(self, snippet):
        """
        Return a new TextTracker object with the same topic and all of the
        current snippets, plus one new snippet.

        The original object should not change.
        """
        # TODO: complete the method
        new_tracker = TextTracker(self.topic)
        new_tracker.snippets = self.snippets.copy()
        new_tracker.add_snippet(snippet)
        return new_tracker


if __name__ == "__main__":
    print("*** Testing TextTracker ***")
    tracker = TextTracker("Lecture 8")
    print(tracker)

    tracker.add_snippet("python classes")
    tracker.add_snippet("special methods")
    print(len(tracker))
    print(tracker.get_total_words())
    print(tracker)

    new_tracker = tracker + "build objects"
    print(tracker)
    print(new_tracker)
    print(TextTracker.tracker_count)

    tracker.topic = "Lecture 8 Review"
    print(tracker)
