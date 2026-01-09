import openai

def test_prompt(old_prompt, new_prompt):
    prompt = f"""
Compare these two prompts.
Score how similar the outputs would be (0-100).

OLD: {old_prompt}
NEW: {new_prompt}

Return only a number.
"""
    res = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return float(res.choices[0].message.content)
