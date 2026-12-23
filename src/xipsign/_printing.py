"""
How an answer's credentials print: each link that opens an envelope or a document to whoever holds
it, and a webhook's secret, shows as `*` where an answer is printed, logged or quoted by a failure.
The member itself still gives it, and so does `to_dict`. templates/credentials.jinja names each.
"""


def unprinted(value: object) -> str:
    """What stands for `value`, a credential, where its answer is printed; `None` stays `None`."""
    return "None" if value is None else "*"
