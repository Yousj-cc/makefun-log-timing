# Build transcript

Task: Smallest Log Timing Extractor (make.fun).

First draft read stdin and summed floats (81 bytes). Reading the kit rules showed the grader uses `/input/<id>.in` to `/output/<id>.out`, values are 1-30 digits immediately before `ms`, and the answer is an exact decimal integer, so the draft would have scored zero.

Final approach: glob the single file in `/input`, extract every `took=<1-30 digits>ms` value with a regular expression, sum as exact integers, write the total to the matching file in `/output` (171 bytes).

Verified locally against the kit public examples: ex1=12, ex2=35, ex3=0, p1=47, p2 matches the reference exactly.
