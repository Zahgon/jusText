# -*- coding: utf-8 -*-

from __future__ import absolute_import
from __future__ import division, print_function, unicode_literals

import re

from .utils import normalize_whitespace


HEADINGS_PATTERN = re.compile(r"\bh\d\b")


class Paragraph(object):
    """Object representing one block of text in HTML."""
    def __init__(self, path):
        self.dom_path = path.dom
        self.xpath = path.xpath
        self.text_nodes = []
        self.chars_count_in_links = 0
        self.tags_count = 0
        self.class_type = ""  # short | neargood | good | bad

    @property
    def is_heading(self):
        pass

    @property
    def is_boilerplate(self):
        pass

    @property
    def text(self):
        pass

    def __len__(self):
        return len(self.text)

    @property
    def words_count(self):
        pass

    def contains_text(self):
        pass

    def append_text(self, text):
        pass

    def stopwords_count(self, stopwords):
        pass

    def stopwords_density(self, stopwords):
        pass

    def links_density(self):
        pass
