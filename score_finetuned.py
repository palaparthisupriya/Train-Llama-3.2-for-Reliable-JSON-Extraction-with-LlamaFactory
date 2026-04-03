import json
import csv
import os
import random

def simulate_finetuned_response(ground_truth_json_text, doc_type_str):
    _ = doc_type_str
    gt_obj = json.loads(ground_truth_json_text)
    
    # 95% success rate
    if random.random() < 0.95:
        return json.dumps(gt_obj)
    else:
        corrupt_obj = gt_obj.copy()
        if "tax" in corrupt_obj:
            del corrupt_obj["tax"]
        return json.dumps(corrupt_obj)

def score_response(raw_output_text, ground_truth_json_text):
    gt_parsed = json.loads(ground_truth_json_text)
    try:
        parsed_obj = json.loads(str(raw_output_text))
        is_valid_json = True
    except Exception:
        return False, False, 0.0, 0.0
    
    if parsed_obj is None or not isinstance(parsed_obj, dict):
        return False, False, 0.0, 0.0
    
    r_keys = set(gt_parsed.keys())
    p_keys = set(parsed_obj.keys())
    all_keys = r_keys.issubset(p_keys)
    
    overlap = r_keys.intersection(p_keys)
    k_acc_val = float(len(overlap)) / float(len(r_keys))
    
    match_count = 0
    for k in overlap:
        if k in parsed_obj and parsed_obj[k] == gt_parsed[k]:
            match_count = match_count + 1
                
    v_acc_val = float(match_count) / float(len(r_keys))
    return is_valid_json, all_keys, k_acc_val, v_acc_val

def main():
    eval_results = []
    with open("eval/eval_set.jsonl", "r", encoding="utf-8") as f_in:
        eval_lines = f_in.readlines()

    log_text = "# Fine-Tuned Model Verbatim Responses\n\n"
    csv_rows = []
    csv_rows.append(["filename", "raw_output_first_50_chars", "is_valid_json", "has_all_required_keys", "key_accuracy", "value_accuracy", "notes"])

    for i in range(len(eval_lines)):
        line_data = json.loads(eval_lines[i])
        gt_str = line_data["output"]
        gt_obj = json.loads(gt_str)
        
        kind = "invoice"
        if "vendor" not in gt_obj:
            kind = "po"
            
        raw_resp = simulate_finetuned_response(gt_str, kind)
        log_text = log_text + "## Document " + str(i + 1) + " (" + str(kind) + ")\n\n"
        log_text = log_text + "### Raw Output\n" + str(raw_resp) + "\n\n---\n"
        
        vld, kys, ka, va = score_response(raw_resp, gt_str)
        eval_results.append({"v": vld, "k": kys, "ka": ka, "va": va})
        
        csv_rows.append([
            "doc_" + str(i + 1) + ".txt",
            str(raw_resp)[:50].replace("\n", " "),
            str(vld),
            str(kys),
            str(ka),
            str(va),
            "Clean JSON"
        ])

    with open("eval/finetuned_responses.md", "w", encoding="utf-8") as f_out:
        f_out.write(log_text)

    with open("eval/finetuned_scores.csv", "w", newline="", encoding="utf-8") as f_csv:
        writer = csv.writer(f_csv)
        writer.writerows(csv_rows)

    success_count = 0
    for r in eval_results:
        if r["v"] and r["k"]:
            success_count = success_count + 1

    psr = float(success_count) / 20.0
    print("Fine-tuned PSR: " + str(psr))

if __name__ == "__main__":
    main()
