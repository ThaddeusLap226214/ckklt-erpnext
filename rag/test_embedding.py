"""Script kiểm tra kết nối Gemini API và thử nghiệm embedding một câu tiếng Việt (Bước 1)."""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("Chưa cấu hình GEMINI_API_KEY trong file rag/.env")

client = genai.Client(api_key=api_key)

cau_thu = "Hàn MIG cần trang bị bảo hộ lao động gì để đảm bảo an toàn?"
response = client.models.embed_content(
    model="gemini-embedding-001",
    contents=cau_thu,
)

vector = response.embeddings[0].values
print(f"Câu thử: {cau_thu}")
print(f"Thành công! Số chiều vector: {len(vector)}")
print(f"5 giá trị đầu: {vector[:5]}")
