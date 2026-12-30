from datetime import datetime


class Topic:
    # A class that represents a prayer topic.
    def __init__(self, topic):
        self.topic = topic
        self._created = datetime.now()
        self.filename = "my_prayer_topic.txt"

    @property
    def topic(self):
        return self._topic

    @topic.setter
    def topic(self, value):
        # Make sure value is an instance of type string
        if not isinstance(value, str):
            raise TypeError("topic must be a string")

        # Remove any possible leading and trailing spaces
        value = value.strip()

        # Make sure value is not empty or only whitespace
        if value == "":
            raise ValueError("topic must not be empty or whitespace")

        # Must begin with a letter or underscore
        if value[0].lower() not in "_abcdefghijklmnopqrstuvwxyz":
            raise ValueError("topic must begin with a letter or underscore")

        self._topic = value

    @property
    def created(self):
        return self._created

    @created.setter
    def created(self, value=""):
        raise AttributeError("created is read-only")

    @property
    def year_created(self):
        return self._created.year

    @property
    def month_created(self):
        return self._created.month

    @property
    def day_created(self):
        return self._created.day

    @property
    def time_created(self):
        return self._created.strftime("%H:%M:%S.%f")

    def save_topic(self):
        with open(self.filename, "w") as f:
            f.write(f"{self.topic}\n{self.created}\n")
