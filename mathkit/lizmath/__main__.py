"""Small command-line companion. Never evaluate untrusted expressions."""
import argparse
from .guide import ROUTES, plan, practice

cli = argparse.ArgumentParser(description="Gợi ý cách giải hoặc tạo bài ôn có kiểm tra.")
sub = cli.add_subparsers(dest="action", required=True)
route = sub.add_parser("plan")
route.add_argument("topic", choices=ROUTES)
route.add_argument("grade", type=int, choices=range(6, 13))
route.add_argument("--form", default="written", choices=["written", "mcq", "tf", "short"])
route.add_argument("--advanced", action="store_true")
task = sub.add_parser("practice")
task.add_argument("topic", choices=["equation", "probability", "optimization"])
task.add_argument("level", choices=[1, 2, 3], type=int)
task.add_argument("--answer", action="store_true")
args = cli.parse_args()
if args.action == "plan":
    p = plan(args.topic, args.grade, args.form, advanced=args.advanced)
    print(p.method, p.crosscheck, "Dễ sai: " + p.trap, p.presentation, sep="\n")
else:
    prompt, hint, answer = practice(args.topic, args.level)
    print(prompt, hint, sep="\n")
    if args.answer:
        print(answer)
