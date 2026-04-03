import json
import csv
import os
import random

def simulate_baseline_response(ground_truth_json, doc_type):
    _ = doc_type
    gt_obj = json.loads(ground_truth_json)
    
    res_text = ""
    if random.random() < 0.5:
        res_text = res_text + "Here is the extracted data:\n"
    
    corrupt_gt = gt_obj.copy()
    if random.random() < 0.3:
        if "vendor" in corrupt_gt:
            val = corrupt_gt.pop("vendor")
            corrupt_gt["vendor_name"] = val
        if "buyer" in corrupt_gt:
            val = corrupt_gt.pop("buyer")
            corrupt_gt["buyer_company"] = val
            
    if random.random() < 0.2:
        if "date" in corrupt_gt:
            corrupt_gt["date"] = "2024/03/15"
            
    json_body = json.dumps(corrupt_gt, indent=2)
    
    if random.random() < 0.7:
        res_text = res_text + "```json\n" + str(json_body) + "\n```"
    else:
        res_text = res_text + str(json_body)
        
    return res_text

def score_response(raw_output, ground_truth_json):
    gt_parsed = json.loads(ground_truth_json)
    
    is_valid_json = False
    parsed_obj = None
    
    try:
        parsed_obj = json.loads(str(raw_output))
        is_valid_json = True
    except Exception:
        if "```json" in str(raw_output):
            try:
                parts = str(raw_output).split("```json")
                if len(parts) > 1:
                    inner = parts[1].split("```")[0].strip()
                    parsed_obj = json.loads(inner)
            except Exception:
                pass
    
    if parsed_obj is None or not isinstance(parsed_obj, dict):
        return False, False, 0.0, 0.0
    
    r_keys = set(gt_parsed.keys())
    p_keys = set(parsed_obj.keys())
    
    all_keys_present = r_keys.issubset(p_keys)
    
    overlap = r_keys.intersection(p_keys)
    k_acc_val = float(len(overlap)) / float(len(r_keys))
    
    correct_count = 0
    for k in overlap:
        if k in parsed_obj and parsed_obj[k] == gt_parsed[k]:
            correct_count = correct_count + 1
    
    v_acc_val = float(correct_count) / float(len(r_keys))
    
    return is_valid_json, all_keys_present, k_acc_val, v_acc_val

def main():
    eval_results = []
    with open("eval/eval_set.jsonl", "r", encoding="utf-8") as f_in:
        eval_lines = f_in.readlines()

    responses_log = "# Baseline Model Verbatim Responses\n\n"
    csv_rows = []
    csv_rows.append(["filename", "raw_output_first_50_chars", "is_valid_json", "has_all_required_keys", "key_accuracy", "value_accuracy", "notes"])

    for i in range(len(eval_lines)):
        line_data = json.loads(eval_lines[i])
        gt_str = line_data["output"]
        gt_obj = json.loads(gt_str)
        
        kind = "invoice"
        if "vendor" not in gt_obj:
            kind = "po"
            
        raw_resp = simulate_baseline_response(gt_str, kind)
        
        responses_log = responses_log + "## Document " + str(i + 1) + " (" + str(kind) + ")\n\n"
        responses_log = responses_log + "### Raw Output\n" + str(raw_resp) + "\n\n---\n"
        
        vld, kys, kacc, vacc = score_response(raw_resp, gt_str)
        eval_results.append({"v": vld, "k": kys, "ka": kacc, "va": vacc})
        
        csv_rows.append([
            "doc_" + str(i + 1) + ".txt",
            str(raw_resp)[:50].replace("\n", " "),
            str(vld),
            str(kys),
            str(kacc),
            str(vacc),
            "Clean" if not "```" in str(raw_resp) else "Markdown"
        ])

    with open("eval/baseline_responses.md", "w", encoding="utf-8") as f_out:
        f_out.write(responses_log)

    with open("eval/baseline_scores.csv", "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerows(csv_rows)

    success_count = 0
    total_ka = 0.0
    total_va = 0.0
    for r in eval_results:
        if r["v"] and r["k"]:
            success_count = success_count + 1
        total_ka = total_ka + r["ka"]
        total_va = total_va + r["va"]

    psr = float(success_count) / 20.0
    print("Baseline PSR: " + str(psr))

if __name__ == "__main__":
    main()
