"""Count 14B-CoT replies longer than a token limit, and how many of them are correct.

Run after the study (14 December 2026), at the first author's request; it is not part of the registered analysis.

Purpose: bounds how much of the tracing gain the higher output limit (16,384 instead of
4,096 tokens) can account for. Only a reply longer than 4,096 tokens could have been cut
off under the answer-only limit, so the correct replies among them bound that share.

Runs locally only. It prints counts and key names, never item or reply text.
Needs the `transformers` package for the Qwen2.5 tokenizer (downloaded on first use).

Command used for the paper (half A of holdout v2, 14B-CoT), from the outputs folder:
    python count_long_replies.py count transcripts_14B-CoT_v2a.jsonl --reply-field response
        --id-field row_id --correct-file per_item_14B-CoT_v2a.jsonl
        --correct-file-field exact_match
Result: 986 replies; longest 6,994 tokens; 11 exceed 4,096 tokens and all 11 are correct;
exact match 773 (78.4%); upper bound on the limit's share: 1.1 points of 55.8.

Step 1 (inspect structure, prints key names and types only):
    python -I count_long_replies.py keys <file.jsonl>

Step 2 (count):
    python -I count_long_replies.py count <replies.jsonl> --reply-field FIELD
        [--correct-field FIELD] [--id-field FIELD]
        [--correct-file per_item.jsonl --correct-file-field FIELD]
        [--limit 4096] [--tokenizer Qwen/Qwen2.5-14B-Instruct]

Nested fields use dots, e.g. --reply-field response.text
If correctness lives in another file, give --id-field (present in both files),
--correct-file and --correct-file-field.
"""
import argparse
import json
import sys


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def get_field(row, dotted):
    cur = row
    for part in dotted.split("."):
        if isinstance(cur, list):
            cur = cur[int(part)]
        else:
            cur = cur[part]
    return cur


def describe(obj, prefix="", depth=0, out=None):
    if out is None:
        out = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            name = f"{prefix}.{k}" if prefix else k
            out.append(f"{'  ' * depth}{name}: {type(v).__name__}"
                       + (f" (len {len(v)})" if isinstance(v, (list, str)) else ""))
            if isinstance(v, (dict, list)) and depth < 3:
                describe(v, name, depth + 1, out)
    elif isinstance(obj, list) and obj:
        describe(obj[0], f"{prefix}.0", depth, out)
    return out


def truthy(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return v > 0
    if isinstance(v, str):
        return v.strip().lower() in {"true", "1", "yes", "correct"}
    return bool(v)


def cmd_keys(args):
    rows = 0
    first = None
    for row in read_jsonl(args.file):
        rows += 1
        if first is None:
            first = row
    print(f"rows: {rows}")
    if first is not None:
        print("\n".join(describe(first)))


def cmd_count(args):
    from transformers import AutoTokenizer
    tok = AutoTokenizer.from_pretrained(args.tokenizer)

    external = None
    if args.correct_file:
        if not (args.id_field and args.correct_file_field):
            sys.exit("--correct-file needs --id-field and --correct-file-field")
        external = {}
        for row in read_jsonl(args.correct_file):
            external[str(get_field(row, args.id_field))] = truthy(get_field(row, args.correct_file_field))

    total = correct_total = over = over_correct = missing = 0
    max_len = 0
    for row in read_jsonl(args.replies):
        reply = get_field(row, args.reply_field)
        if not isinstance(reply, str):
            reply = json.dumps(reply, ensure_ascii=False)
        n = len(tok.encode(reply, add_special_tokens=False))
        max_len = max(max_len, n)

        if external is not None:
            key = str(get_field(row, args.id_field))
            if key not in external:
                missing += 1
                continue
            ok = external[key]
        elif args.correct_field:
            ok = truthy(get_field(row, args.correct_field))
        else:
            ok = None

        total += 1
        if ok:
            correct_total += 1
        if n > args.limit:
            over += 1
            if ok:
                over_correct += 1

    print(f"replies counted:           {total}")
    if missing:
        print(f"replies without a match:   {missing}")
    print(f"longest reply (tokens):    {max_len}")
    print(f"replies > {args.limit} tokens:    {over}")
    if args.correct_field or external is not None:
        print(f"correct overall:           {correct_total} ({100 * correct_total / total:.1f}%)")
        print(f"correct and > {args.limit}:       {over_correct}")
        print(f"upper bound on the limit's share of accuracy: "
              f"{100 * over_correct / total:.1f} points")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("keys")
    k.add_argument("file")
    c = sub.add_parser("count")
    c.add_argument("replies")
    c.add_argument("--reply-field", required=True)
    c.add_argument("--correct-field")
    c.add_argument("--id-field")
    c.add_argument("--correct-file")
    c.add_argument("--correct-file-field")
    c.add_argument("--limit", type=int, default=4096)
    c.add_argument("--tokenizer", default="Qwen/Qwen2.5-14B-Instruct")
    args = p.parse_args()
    cmd_keys(args) if args.cmd == "keys" else cmd_count(args)


if __name__ == "__main__":
    main()
