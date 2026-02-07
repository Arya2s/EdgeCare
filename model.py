import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

MODEL_ID = "google/medgemma-1.5-4b-it"

def load_model():
    tokenizer = AutoTokenizer.from_pretrained(
    MODEL_ID,
    local_files_only=True
)

    model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID,
    local_files_only=True,
    torch_dtype=torch.float32,
    device_map="auto",
    low_cpu_mem_usage=True
)

    return tokenizer, model
