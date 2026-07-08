import pytest
import time

# Generate a unique email for every execution
unique_email = f"priyanshi{int(time.time())}@gmail.com"

signup_test_data = [

    # ==========================
    # SU_002 - Successful Registration
    # ==========================
    pytest.param(
        "Priyanshi",
        "Maurya",
        unique_email,
        "Pri@12345",
        id="SU_002_Valid_Registration"
    ),

    # ==========================
    # Scenario 3 - Mandatory Fields
    # ==========================

    pytest.param(
        "",
        "Maurya",
        "test1@gmail.com",
        "Pri@12345",
        id="SU_003_Blank_First_Name"
    ),

    pytest.param(
        "Priyanshi",
        "",
        "test2@gmail.com",
        "Pri@12345",
        id="SU_004_Blank_Last_Name"
    ),

    pytest.param(
        "Priyanshi",
        "Maurya",
        "",
        "Pri@12345",
        id="SU_005_Blank_Email"
    ),

    pytest.param(
        "Priyanshi",
        "Maurya",
        "test3@gmail.com",
        "",
        id="SU_006_Blank_Password"
    ),

    pytest.param(
        "",
        "",
        "",
        "",
        id="SU_007_All_Blank"
    ),

    # ==========================
    # Scenario 4 - Email Validation
    # ==========================
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "abc",
    #     "Pri@12345",
    #     id="SU_008_Invalid_Email_abc"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "abc@gmail",
    #     "Pri@12345",
    #     id="SU_009_Invalid_Email_Domain"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "@gmail.com",
    #     "Pri@12345",
    #     id="SU_010_Invalid_Email_No_Name"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "abc@gmail.com",
    #     "Pri@12345",
    #     id="SU_011_Valid_Email"
    # ),
    #
    # # ==========================
    # # Scenario 5 - Existing Email
    # # ==========================
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "existinguser@gmail.com",
    #     "Pri@12345",
    #     id="SU_012_Existing_Email"
    # ),
    #
    # # ==========================
    # # Scenario 6 - Password Validation
    # # ==========================
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "test4@gmail.com",
    #     "",
    #     id="SU_013_Blank_Password"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "test5@gmail.com",
    #     "123",
    #     id="SU_014_Short_Password"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "test6@gmail.com",
    #     "Password@123",
    #     id="SU_015_Valid_Password"
    # ),
    #
    # # ==========================
    # # Scenario 7 - Field Length Validation
    # # ==========================
    #
    # pytest.param(
    #     "P" * 100,
    #     "Maurya",
    #     "test7@gmail.com",
    #     "Pri@12345",
    #     id="SU_016_Long_First_Name"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "M" * 100,
    #     "test8@gmail.com",
    #     "Pri@12345",
    #     id="SU_017_Long_Last_Name"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     ("a" * 80) + "@gmail.com",
    #     "Pri@12345",
    #     id="SU_018_Long_Email"
    # ),
    #
    # pytest.param(
    #     "Priyanshi",
    #     "Maurya",
    #     "test9@gmail.com",
    #     "P" * 100,
    #     id="SU_019_Long_Password"
    # ),

]