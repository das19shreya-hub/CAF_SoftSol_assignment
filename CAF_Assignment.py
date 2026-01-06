import pandas as pd

def normalize_company_name(company_name):
    """
    This function takes a company name as input
    and returns a standardized company name.
    """

    # Handle missing (None) values
    if company_name is None:
        return "Invalid Entry"

    # Convert to string and remove extra spaces
    company_name = str(company_name).strip()

    # Handle empty string
    if company_name == "":
        return "Invalid Entry"

    # Case-insensitive check for CAF company
    if "caf" in company_name.lower():
        return "CAF SoftSol India Pvt Ltd"

    # Return original name if not CAF
    return company_name


if __name__ == "__main__":
    # Read Excel file
    df = pd.read_excel("employee_data.xlsx")

    # Normalize company names
    df["Company Name"] = df["Company Name"].apply(normalize_company_name)

    # Save updated Excel file
    df.to_excel("updated_employee_data.xlsx", index=False)

    print("Company names normalized successfully.")