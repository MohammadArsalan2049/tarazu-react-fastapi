"""Tarazu AI - proof build backend.
Legal Metrology / FSSAI packaged-goods compliance checks.
Honest demo: seeded data, simulated scan (select a product), no real OCR yet.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Tarazu AI API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"],
                   allow_methods=["*"], allow_headers=["*"])

# Seeded demo products (illustrative, not real brands)
PRODUCTS = [
    {"id":1,"name":"Demo Atta 5kg","mrp":320,"net_quantity_g":5000,"declared_quantity_g":5000,"unit_sale_price":64.0,"fssai_licence":"10012043001234","manufacturer":"Demo Foods, Nanded","best_before":"2027-06-01"},
    {"id":2,"name":"Demo Rice 1kg","mrp":95,"net_quantity_g":950,"declared_quantity_g":1000,"unit_sale_price":100.0,"fssai_licence":"10012043001235","manufacturer":"Demo Foods, Nanded","best_before":"2027-03-01"},
    {"id":3,"name":"Demo Oil 1L","mrp":180,"net_quantity_g":910,"declared_quantity_g":910,"unit_sale_price":197.8,"fssai_licence":"","manufacturer":"Demo Oils","best_before":"2027-01-15"},
    {"id":4,"name":"Demo Biscuits 200g","mrp":40,"net_quantity_g":200,"declared_quantity_g":200,"unit_sale_price":200.0,"fssai_licence":"10012043001236","manufacturer":"","best_before":"2027-02-01"},
    {"id":5,"name":"Demo Sugar 1kg","mrp":55,"net_quantity_g":1000,"declared_quantity_g":1000,"unit_sale_price":55.0,"fssai_licence":"10012043001237","manufacturer":"Demo Sugar Co","best_before":"2027-08-01"},
    {"id":6,"name":"Demo Tea 250g","mrp":140,"net_quantity_g":225,"declared_quantity_g":250,"unit_sale_price":622.2,"fssai_licence":"10012043001238","manufacturer":"Demo Tea Co","best_before":"2027-05-01"},
    {"id":7,"name":"Demo Soap 100g","mrp":35,"net_quantity_g":100,"declared_quantity_g":100,"unit_sale_price":350.0,"fssai_licence":"NA","manufacturer":"Demo Care","best_before":"2028-01-01"},
    {"id":8,"name":"Demo Milk Powder 400g","mrp":260,"net_quantity_g":400,"declared_quantity_g":400,"unit_sale_price":650.0,"fssai_licence":"10012043001239","manufacturer":"Demo Dairy","best_before":"2027-04-01"},
]

class CheckRequest(BaseModel):
    product_id: int

def rule6_check(p):
    """Legal Metrology (Packaged Commodities) Rule 6: mandatory declarations."""
    issues=[]
    if not p.get("manufacturer"): issues.append("Manufacturer name/address missing (Rule 6)")
    if not p.get("mrp"): issues.append("MRP missing (Rule 6)")
    if not p.get("declared_quantity_g"): issues.append("Net quantity declaration missing (Rule 6)")
    if not p.get("best_before"): issues.append("Best-before date missing")
    return issues

def rule7_check(p):
    """Rule 7-ish: unit sale price / quantity consistency + shrinkflation flag."""
    issues=[]
    if p["net_quantity_g"] < p["declared_quantity_g"]:
        short = p["declared_quantity_g"]-p["net_quantity_g"]
        issues.append(f"Net quantity {short}g short of declared (possible shrinkflation/short weight)")
    expected = round(p["mrp"]/(p["net_quantity_g"]/1000),1) if p["net_quantity_g"] else 0
    if abs(expected-p["unit_sale_price"])>1.0:
        issues.append(f"Unit sale price mismatch: declared {p['unit_sale_price']}/kg, computed {expected}/kg")
    if p.get("fssai_licence") in ("", None):
        issues.append("FSSAI licence number missing (food product)")
    return issues

@app.get("/health")
def health(): return {"status":"ok","products":len(PRODUCTS)}

@app.get("/products")
def list_products(): return PRODUCTS

@app.get("/products/{product_id}")
def get_product(product_id:int):
    for p in PRODUCTS:
        if p["id"]==product_id: return p
    raise HTTPException(404,"product not found")

@app.post("/check")
def check(req:CheckRequest):
    p=get_product(req.product_id)
    r6, r7 = rule6_check(p), rule7_check(p)
    issues=r6+r7
    return {"product":p,"rule6_issues":r6,"rule7_issues":r7,
            "compliant":len(issues)==0,
            "verdict":"COMPLIANT" if not issues else "NEEDS REVIEW"}
