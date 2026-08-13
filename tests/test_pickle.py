import copy
import pickle


def test_environment(env):
    env = pickle.loads(pickle.dumps(env))
    assert env.from_string("x={{ x }}").render(x=42) == "x=42"


def test_template_copy(env):
    t = env.from_string("x={{ x }}")
    c = copy.copy(t)
    assert c is not t
    assert c.render(x=42) == "x=42"


def test_template_deepcopy(env):
    t = env.from_string("x={{ x }}")
    c = copy.deepcopy(t)
    assert c is not t
    assert c.render(x=42) == "x=42"
