import pytest


login_test_data=[
    pytest.param(
        "",
        "",
        # marks=pytest.mark.xfail,
        id="L_001_Blank_Email_Password"
    ),
    # pytest.param(
    #     "Priya@gmail",
    #     "12",
    #     marks=pytest.mark.skip,
    #     id="L_002_Partial_Email_Password"
    # ),
    # pytest.param(
    #     "@gmail.com",
    #     "$#%^&",
    #     id="L_003_Partial_Email_Specific_Pass"
    # ),
    pytest.param(
        "Priya@gmail.com",
        "12345",
        id="L_004_Both_Value"
    ),


]