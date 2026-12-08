from diagrams_search.basicimport import inspect_d
import pytest


def test_inspoect_d(capsys):
    with capsys.disabled():
        res = inspect_d()
        print(res)