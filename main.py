from google import genai
from utils import get_csv_metadata
from prompt import PROMPT_TEMPLATE

client = genai.Client(api_key="AIzaSyD8_eThWH90nOpoEmr_WN_duQCVWfjPzuo")

user_query = "Show sales vs profit for each product category as a scatter plot and highlight products with negative profit."

dataset_info = get_csv_metadata("data.csv")

prompt = PROMPT_TEMPLATE.format(
    dataset_metadata=dataset_info["columns"],
    dataset_samples=dataset_info["samples"],
    user_query=user_query
)

response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=prompt
)

generated_code = response.text

print(generated_code)
