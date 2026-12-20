# Report: version dev_1.0_20-12-26
Bugs:
    OPS header command:
    condition:
        when users inputs: ops 1+1+1 -> outputs None -> needs to break "1+1+1" into "1", "+", "1", "+", "1"