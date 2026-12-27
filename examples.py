"""Original example policies and answers."""

REFERENCE = (
    "Customers can return unopened items within 30 days. "
    "Shipping fees are not refundable. "
    "Refunds are issued to the original payment method."
)

EXAMPLES = [
    {
        "name": "Supported",
        "answer": "Customers can return unopened items within 30 days.",
        "expected": ["supported"],
    },
    {
        "name": "Unsupported",
        "answer": "Customers receive a free gift with every return.",
        "expected": ["not_supported"],
    },
    {
        "name": "Mixed",
        "answer": (
            "Refunds are issued to the original payment method. "
            "Shipping fees are refundable. "
            "Customers can return unopened items within 14 days."
        ),
        "expected": ["supported", "contradicted", "unclear"],
    },
]
