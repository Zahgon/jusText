# -*- coding: utf-8 -*-

from __future__ import absolute_import
from __future__ import division, print_function, unicode_literals

import re
import os
import sys
import pkgutil

MULTIPLE_WHITESPACE_PATTERN = re.compile(r"\s+", re.UNICODE)


def normalize_whitespace(text):
    """
    Translates multiple whitespace into single space character.
    If there is at least one new line character chunk is replaced
    by single LF (Unix new line) character.
    """
    pass


def _replace_whitespace(match):
    """Normalize all spacing characters that aren't a newline to a space."""
    pass


def is_blank(string):
    """
    Returns `True` if string contains only white-space characters
    or is empty. Otherwise `False` is returned.
    """
    pass


def get_stoplists():
    """Returns a collection of built-in stop-lists."""
    pass


def get_stoplist(language):
    """Returns an built-in stop-list for the language as a set of words."""
    pass
