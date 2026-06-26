from agent import run_agent


def test_track_order():
    session = {}
    response = run_agent("Track ORD-1002", session)
    assert "Order Tracking" in response


def test_order_details():
    session = {}
    response = run_agent("Show details of ORD-1002", session)
    assert "Order Details" in response


def test_memory():
    session = {}

    run_agent("Track ORD-1002", session)

    response = run_agent("Show its details", session)

    assert "Adidas Shoes" in response


def test_cheaper_alternative():
    session = {}
    response = run_agent("Any cheaper alternative?", session)
    assert "Cheaper Alternative" in response


def test_unknown_query():
    session = {}
    response = run_agent("abcdefxyz", session)
    assert "I Can Help With" in response


def test_arrival():
    session = {}

    run_agent("Track ORD-1002", session)

    response = run_agent("When will it arrive?", session)

    assert "Delivery Estimate" in response