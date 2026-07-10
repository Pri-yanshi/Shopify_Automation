import pytest

search_data=[
    pytest.param(
        "",
        id="S_001_blank_Product"
    ),
    pytest.param(
        "abcdxyz",
        id="S_002_Invalid_Product"
    ),

    pytest.param(
        "shirt",
        id="S_003_valid_Search"
    ),

    pytest.param(
        "SHIRT",
        id="S_004_Uppercase_Search"
    ),

    pytest.param(
        "!@#$%^&*",
        id="S_005_Special_Characters"
    )
]