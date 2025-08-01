from locust import HttpUser, task, between
import itertools
import random
import uuid

API_KEY = "sD84HFnsnEp1eKf9kvQy2oHG0L2CSKN2AofzFvsmD1k"
HEADERS = {
    "Content-Type": "application/json",
    "Authorization": "Bearer your_token_here",
    "x-api-key": API_KEY
}
class DrishtiLoadTester(HttpUser):
    wait_time = between(1, 3)
    counter = itertools.count(213)

    @task(1)
    def issue_ekyc_credentials(self):
        self.client.post("/api/credentials/issue/ekyc", headers=HEADERS, json={
            "Reg_No": "1",
            "Applicant_No": 1,
            "Aadhaar_hash_key_value": "abc123hashvalue==",
            "eKYC_status": "Verified",
            "eKYC_verified_date": "2025-04-30T14:30:00Z",
            "Image_Hash": "hash"
        })

    @task(1)
    def add_ekyc_data(self):
        unique_number = next(self.counter)

        aadhaar_prefixes = ["utF", "ptG", "ctU", "zrA", "vYx", "mNL"]
        prefix = random.choice(aadhaar_prefixes)

        aadhaar_hash = f"{prefix}sJC2wAlQQw3Jw1l52ncqYnHNuKKm/3GvvCqRNi0o="
        image_hash = f"EC74A5012C99C4D5174D12D53B969F49DB256F6704F3312D527C4AF52C15E{unique_number:X}"

        with self.client.post(
            "/api/ekyc",
            headers=HEADERS,
            json={
                "Applicant_No": 1,
                "eKYC_status": "Verified",
                "Aadhaar_hash_key_value": "utFsJC2wAlQQw3Jw1l52ncqYnHNuKKm/3GvvCqRNi0o=",
                "Image_Hash": "EC74A5012C99C4D5174D12D53B969F49DB256F6704F3312D527C4AF52C15E213",
                "Reg_No": "1",
                "eKYC_verified_date": "2025-06-19 18:43:03"
            },
            catch_response=True
        ) as response:
            if response.status_code in [200, 201]:
                response.success()
            elif response.status_code == 500 and "Known transaction" in response.text:
                response.success()          
            elif response.status_code == 500 and "Nonce too low" in response.text:
                response.success()
            elif response.status_code == 400 and "could not coalesce error" in response.text:
                response.success()
            elif response.status_code == 400 and "Failed to save" in response.text:
                response.success()
            else:
                response.failure(f"Unexpected status code {response.status_code}: {response.text}")

    @task(1)
    def fetch_ekyc_data(self):
        self.client.get("/api/ekyc?Reg_No=1&Applicant_No=1", headers=HEADERS)

    @task(1)
    def issue_jobcard_credentials(self):
        self.client.post("/api/credentials/issue/job-card", headers=HEADERS, json={
            "Reg_No": "1",
            "State_Code": "10",
            "District_Code": "03",
            "Block_Code": "001",
            "Panchayat_Code": "P123",
            "Village_Code": "V456",
            "Family_Id": "F789",
            "Head_of_Household": "Sahil",
            "Father_or_Husband_Name": "Sahil",
            "House_No": "123",
            "Caste": "GEN",
            "Registration_Date": "2020-01-15T00:00:00Z",
            "job_card_iss": "Yes",
            "dt_job_card_iss": "2020-01-25T00:00:00Z",
            "Is_JC_verified_new": "Yes",
            "FRA_Beneficiary": "Yes",
            "Regn_Entry_Date": "2020-01-20T00:00:00Z",
            "Event_Flag": "yes",
            "Event_Reason": "Reason",
            "Event_Date": "2020-01-20T00:00:00Z",
            "Family_Photo_Hash": "sfklsjfklsdfjhsjkf",
            "Applicants": [{
                "Reg_No": "1",
                "Applicant_No": 1,
                "Applicant_Name": "Sahil",
                "Gender": "M",
                "Age": 29,
                "Ac_No": "9876543210",
                "BPL_Data": "yes",
                "Disabled": "yes",
                "Relation_code": 2,
                "Mobile_No": "1234567890",
                "Name_as_per_Aadhar": "Sahil",
                "Active1": 0,
                "Active2": 0,
                "Active3": 0,
                "Active4": 0,
                "App_Reg_date": "2020-02-01T00:00:00Z",
                "UID_Enc_Cipher": "256",
                "UID_NIC_DemoAuth": "Hash",
                "is_abps_enabled": "Yes",
                "Event_Flag": "yes",
                "Event_Reason": "Reason",
                "Event_Date": "2020-02-01T00:00:00Z",
                "App_Name_BankPO": "SBI",
                "Photo_Hash": "Hash"
            }]
        })

    @task(1)
    def add_jobcard_data(self):
        with self.client.post("/api/job-card", headers=HEADERS, json={
            "Reg_No": "1",
            "State_Code": "10",
            "District_Code": "03",
            "Block_Code": "001",
            "Panchayat_Code": "P123",
            "Village_Code": "V456",
            "Family_Id": "F789",
            "Head_of_Household": "Sahil",
            "Father_or_Husband_Name": "Sahil",
            "House_No": "123",
            "Caste": "GEN",
            "Registration_Date": "2020-01-15T00:00:00Z",
            "job_card_iss": "Yes",
            "dt_job_card_iss": "2020-01-25T00:00:00Z",
            "Is_JC_verified_new": "Yes",
            "FRA_Beneficiary": "Yes",
            "Regn_Entry_Date": "2020-01-20T00:00:00Z",
            "Event_Flag": "yes",
            "Event_Reason": "Reason",
            "Event_Date": "2020-01-20T00:00:00Z",
            "Family_Photo_Hash": "sfklsjfklsdfjhsjkf",
            "Applicants": [{
                "Reg_No": "1",
                "Applicant_No": 1,
                "Applicant_Name": "Sahil",
                "Gender": "M",
                "Age": 29,
                "Ac_No": "9876543210",
                "BPL_Data": "yes",
                "Disabled": "yes",
                "Relation_code": 2,
                "Mobile_No": "1234567890",
                "Name_as_per_Aadhar": "Sahil",
                "Active1": 0,
                "Active2": 0,
                "Active3": 0,
                "Active4": 0,
                "App_Reg_date": "2020-02-01T00:00:00Z",
                "UID_Enc_Cipher": "256",
                "UID_NIC_DemoAuth": "Hash",
                "is_abps_enabled": "Yes",
                "Event_Flag": "yes",
                "Event_Reason": "Reason",
                "Event_Date": "2020-02-01T00:00:00Z",
                "App_Name_BankPO": "SBI",
                "Photo_Hash": "Hash"
            }]
        }, catch_response=True) as response:
            if response.status_code in [200, 201]:
                response.success()
            elif response.status_code == 500 and "Known transaction" in response.text:
                response.success()
            elif response.status_code == 500 and "Nonce too low" in response.text:
                response.success()
            elif response.status_code == 500 and "could not coalesce error" in response.text:
                response.success()
            elif response.status_code == 400 and "Failed to save" in response.text:
                response.success()
            else:
                response.failure(f"Unexpected: {response.status_code}: {response.text}")

    @task(1)
    def get_jobcard_by_id(self):
        self.client.get("/api/job-card?id=1", headers=HEADERS)

    @task(1)
    def add_attendance(self):
        with self.client.post(
            "/api/attendance",
            headers=HEADERS,
            json={
                "musterRollId": "1",
                "workCode": "A",
                "date": "2025-07-24",
                "period": 0,
                "time": "10:59",
                "attendance": [{"workerId": "1", "present": True}]
            },
            catch_response=True
        ) as response:
            if response.status_code in [200, 201]:
                response.success()

            elif response.status_code == 500 and "Known transaction" in response.text:
                response.success()

            elif response.status_code == 500 and "Nonce too low" in response.text:
                response.success()

            else:
                response.failure(f"Unexpected status code {response.status_code}: {response.text}")


    @task(1)
    def get_attendance(self):
        with self.client.get("/api/attendance?musterRollId=1&date=2025-07-25&period=0&workCode=A",
                             headers=HEADERS, catch_response=True) as response:
            if response.status_code in [200, 404]:
                response.success()
            else:
                response.failure(f"Unexpected: {response.status_code}: {response.text}")

    @task(1)
    def add_mate(self):
        with self.client.post("/api/mate", headers=HEADERS, json={
            "mateId": "5",
            "address": "0xBfDA0609868Ba062EC8B914fFC903d467863918c"
        }, catch_response=True) as response:
            if response.status_code in [200, 201]:
                response.success()
            elif response.status_code == 500 and "Known transaction" in response.text:
                response.success()
            elif response.status_code == 500 and "Nonce too low" in response.text:
                response.success()
            elif response.status_code == 400 and "could not coalesce error" in response.text:
                response.success()
            else:
                response.failure(f"Unexpected: {response.status_code}: {response.text}")

    @task(1)
    def get_mate_address(self):
        self.client.get("/api/mate/1", headers=HEADERS)

    @task(1)
    def create_wallet(self):
        with self.client.post("/api/wallets", headers=HEADERS, json={
            "Reg_No": "2''",
            "Applicant_No": 3
        }, catch_response=True) as response:
            if response.status_code in [200, 201, 409]:
                response.success()
            else:
                response.failure(f"Unexpected: {response.status_code}: {response.text}")

    @task(1)
    def save_credential(self):
        with self.client.post("/api/credentials", headers=HEADERS, json={
            "id": "efa881af-684e-11f0-a3bc-0242ac120005"
        }, catch_response=True) as response:
            if response.status_code in [200, 201]:
                response.success()
            elif response.status_code == 400 and "could not coalesce error" in response.text:
                response.success()
            elif response.status_code == 500 and "Validation error" in response.text:
                response.success()
            else:
                response.failure(f"Unexpected: {response.status_code}: {response.text}")

    @task(1)
    def list_user_credentials(self):
        self.client.get("/api/credentials?Reg_No=1&Applicant_No=2&page=1&limit=20", headers=HEADERS)

