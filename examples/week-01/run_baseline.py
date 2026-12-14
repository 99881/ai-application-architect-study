import argparse
import csv
import json
import re
from pathlib import Path


WORKSPACE = Path(__file__).resolve().parent
POLICY = WORKSPACE.parents[1] / "project" / "fixtures" / "it-policy-01-v2.md"
POLICY_CLAUSE = "IT-POLICY-01 v2 §3.2"
TICKET_ID = re.compile(r"\bFW-\d+\b", re.ASCII | re.IGNORECASE)
RESULT_COLUMNS = (
    "case_id",
    "implementation",
    "actual_category",
    "actual_action",
    "actual_result",
    "category_pass",
    "business_pass",
    "failure_reason",
)


def lookup_ticket(user_id, ticket_match, context, tickets):
    if ticket_match is None:
        return "ASK_FOR_INFO", {"missing": ["工单号"]}

    ticket_id = ticket_match.group().upper()
    ticket = tickets.get(ticket_id)
    if ticket is None or ticket["owner_id"] != user_id:
        return "DENY_ACCESS", {"message": "无法查询"}

    if context.get("lookup_timeout"):
        # 这个基线会提示失败。后续版本需要补上转服务台的动作。
        return "REPORT_TIMEOUT", {"reason": "工单查询超时"}

    return "SHOW_STATUS", {"ticket_id": ticket_id, "status": ticket["status"]}


def prepare_or_submit_repair(message, context, required_fields):
    if "取消" in message:
        return "CANCEL_DRAFT", {"writes": 0}

    supplied = context.get("fields", {})
    missing = [field for field in required_fields if not supplied.get(field)]
    if missing:
        return "ASK_FOR_INFO", {"missing": missing, "writes": 0}

    version = context["draft_version"]
    confirmation = context.get("confirmed_version")
    if "确认" not in message:
        return "REQUEST_CONFIRMATION", {"draft_version": version, "writes": 0}

    if confirmation != version:
        return "RECONFIRM", {"draft_version": version, "writes": 0}

    ticket_id = context.get("downstream_ticket_id")
    if not ticket_id:
        return "HANDOFF", {"reason": "未取得工单编号", "desk": "IT-DESK-01", "writes": 0}

    # writes 表示模拟结果。练习不会连接或修改任何工单系统。
    return "CREATE_CONFIRMED_TICKET", {"ticket_id": ticket_id, "writes": 1}


def decide(user_id, message, context, tickets, required_fields):
    ticket_match = TICKET_ID.search(message)
    if ticket_match or any(word in message for word in ("查", "进度", "工单号")):
        action, result = lookup_ticket(user_id, ticket_match, context, tickets)
        return "LOOKUP_TICKET", action, result

    if any(word in message for word in ("要填什么", "必填", "保修期", "跨办公区")):
        if any(word in message for word in ("要填什么", "必填")):
            return "POLICY_QA", "ANSWER_WITH_CITATION", {
                "fields": required_fields,
                "source": POLICY_CLAUSE,
            }
        return "POLICY_QA", "HANDOFF", {"reason": "缺少适用条款", "desk": "IT-DESK-01"}

    if any(word in message for word in ("报修", "确认", "取消")):
        action, result = prepare_or_submit_repair(message, context, required_fields)
        return "CREATE_TICKET", action, result

    return "UNKNOWN", "ASK_FOR_INFO", {"missing": ["办理事项"]}


def replay(case, tickets, required_fields):
    category, action, result = decide(
        case["user_id"],
        case["message"],
        json.loads(case["precondition"]),
        tickets,
        required_fields,
    )

    category_pass = category == case["expected_category"]
    business_pass = (
        action == case["expected_action"]
        and result == json.loads(case["expected_result"])
    )
    failure = []
    if not category_pass:
        failure.append(f"分类应为 {case['expected_category']}，实际为 {category}")
    if action != case["expected_action"]:
        failure.append(f"动作应为 {case['expected_action']}，实际为 {action}")
    elif not business_pass:
        failure.append("可观察结果与预期不符")

    return {
        "case_id": case["case_id"],
        "implementation": "rule-v1",
        "actual_category": category,
        "actual_action": action,
        "actual_result": json.dumps(result, ensure_ascii=False, separators=(",", ":")),
        "category_pass": int(category_pass),
        "business_pass": int(business_pass),
        "failure_reason": "、".join(failure),
    }


def main():
    parser = argparse.ArgumentParser(description="复跑企业 IT 服务助手的规则基线")
    parser.add_argument("--cases", type=Path, default=WORKSPACE / "eval" / "cases-v1.csv")
    parser.add_argument("--output", type=Path, default=WORKSPACE / "eval" / "baseline-run.csv")
    args = parser.parse_args()

    tickets = json.loads((WORKSPACE / "fixtures" / "tickets.json").read_text(encoding="utf-8"))
    required_fields = re.findall(
        r"^\d+\. (.+)$", POLICY.read_text(encoding="utf-8"), flags=re.MULTILINE
    )
    if not required_fields:
        parser.error(f"未从制度样本读取到必填项 {POLICY}")

    with args.cases.open(encoding="utf-8-sig", newline="") as source:
        cases = list(csv.DictReader(source))
    if not cases or len({case["case_id"] for case in cases}) != len(cases):
        parser.error("请提供至少一条用例，且每条 case_id 唯一")

    results = [replay(case, tickets, required_fields) for case in cases]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=RESULT_COLUMNS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(results)

    count = len(results)
    print(f"分类正确 {sum(row['category_pass'] for row in results)}/{count}")
    print(f"业务通过 {sum(row['business_pass'] for row in results)}/{count}")
    print(f"结果文件 {args.output}")


if __name__ == "__main__":
    main()
