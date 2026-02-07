import torch
from prompts import PROMPT_TEMPLATE

def generate_response(note, tokenizer, model):
    prompt = PROMPT_TEMPLATE.format(note=note)

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
        **inputs,
        max_new_tokens=300,
        do_sample=False,
        eos_token_id=tokenizer.eos_token_id,
        pad_token_id=tokenizer.eos_token_id
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)