# app.py
from fastapi import FastAPI
from db import SessionLocal
from models import ChangeRequest, TemplateVersion, TestResult
from ai import test_prompt

app = FastAPI()

@app.post("/run_test/{request_id}")
def run_test(request_id: int):
    db = SessionLocal()

    req = db.query(ChangeRequest).get(request_id)
    active = db.query(TemplateVersion)\
               .filter_by(template_id=req.template_id, is_active=True)\
               .first()

    score = test_prompt(active.prompt, req.new_prompt)
    passed = score > 80

    db.add(TestResult(request_id=request_id, score=score, passed=passed))
    req.status = "Passed" if passed else "Failed"
    db.commit()

    return {"score": score, "passed": passed}


@app.post("/publish/{request_id}")
def publish(request_id: int):
    db = SessionLocal()
    req = db.query(ChangeRequest).get(request_id)

    db.query(TemplateVersion)\
      .filter_by(template_id=req.template_id)\
      .update({"is_active": False})

    db.add(TemplateVersion(
        template_id=req.template_id,
        version=2,
        prompt=req.new_prompt,
        is_active=True
    ))

    req.status = "Published"
    db.commit()
    return {"status": "live"}
