import argparse
import csv
import os
from time import perf_counter

import httpx

from deepseek_app import MODEL, PROMPTS, TIMEOUT_SECONDS, InvalidModelResponse, classify
from run_baseline import WORKSPACE


def main():
    parser = argparse.ArgumentParser(description="比较规则和 DeepSeek 在同一组用例上的分类")
    parser.add_argument("--prompt", choices=PROMPTS, default="v1")
    args = parser.parse_args()
    api_key = os.environ.get("DEEPSEEK_API_KEY")
    if not api_key:
        parser.error("请设置 DEEPSEEK_API_KEY")

    source_dir = WORKSPACE / "eval"
    with (source_dir / "cases-v1.csv").open(encoding="utf-8", newline="") as source:
        cases = list(csv.DictReader(source))
    with (source_dir / "baseline-v1.csv").open(encoding="utf-8", newline="") as source:
        rule_labels = {row["case_id"]: row["actual_category"] for row in csv.DictReader(source)}

    if not cases or {case["case_id"] for case in cases} != rule_labels.keys():
        parser.error("规则快照和用例编号需要一一对应。请使用仓库的两份参考 CSV。")

    results = []
    with httpx.Client(timeout=TIMEOUT_SECONDS) as client:
        for case in cases:
            started = perf_counter()
            error = ""
            try:
                category = classify(client, api_key, case["message"], args.prompt)
            except InvalidModelResponse as exc:
                category = ""
                error = str(exc)
            except httpx.HTTPStatusError as exc:
                parser.exit(1, f"模型服务返回 HTTP {exc.response.status_code}，请核对配置后重试。\n")
            except httpx.RequestError:
                parser.exit(1, "模型服务暂不可达或请求超时，请检查网络后重试。\n")

            case_id = case["case_id"]
            expected = case["expected_category"]
            rule = rule_labels[case_id]
            results.append({
                "case_id": case_id,
                "expected_category": expected,
                "rule_category": rule,
                "model_category": category,
                "rule_pass": int(rule == expected),
                "model_pass": int(category == expected),
                "latency_ms": round((perf_counter() - started) * 1000),
                "model": MODEL,
                "prompt": args.prompt,
                "error": error,
            })

    output = source_dir / f"model-{args.prompt}.csv"
    with output.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=results[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)

    total = len(results)
    print(f"规则分类正确 {sum(row['rule_pass'] for row in results)}/{total}")
    print(f"DeepSeek 分类正确 {sum(row['model_pass'] for row in results)}/{total}")
    print(f"无效模型输出 {sum(bool(row['error']) for row in results)}/{total}")
    print(f"结果文件 {output}")


if __name__ == "__main__":
    main()
