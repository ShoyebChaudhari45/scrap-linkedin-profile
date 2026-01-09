import json
from peopledatalabs import PDLPY

# Initialize PDL client
CLIENT = PDLPY(
    api_key="d9173c8d23a0af3fd207f4965238953542ce08b19f89cb4e2018680106b24337"
)

def enrich_from_linkedin(linkedin_url):
    """
    Enrich a person profile using LinkedIn URL (NO scraping, fully compliant).
    """

    params = {
        "profile": linkedin_url
    }

    try:
        response = CLIENT.person.enrichment(**params)

        if response.status_code == 200:
            return response.json()

        elif response.status_code == 404:
            print("Profile not found in PDL database.")
            return None

        else:
            print("Error:", response.status_code)
            print(response.text)
            return None

    except Exception as e:
        print("Exception:", str(e))
        return None


if __name__ == "__main__":

    linkedin_profile_url = "https://in.linkedin.com/in/manasi-kale-mansi2806"

    data = enrich_from_linkedin(linkedin_profile_url)

    if data:
        print("\n====== ENRICHED PROFILE ======")
        print("Name:", data.get("full_name"))
        print("Job Title:", data.get("job_title"))
        print("Company:", data.get("job_company_name"))
        print("Location:", data.get("location_name"))

        print("\nSkills:")
        print(", ".join(data.get("skills", [])[:15]))

        print("\nEmails:")
        for email in data.get("emails", []):
            print("-", email.get("address"))

        print("\nExperience:")
        for exp in data.get("experience", [])[:3]:
            print(f"- {exp.get('title')} at {exp.get('company')}")

        print("\nRaw JSON saved to file.")

        with open("profile_output.json", "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
