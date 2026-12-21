# Report: version dev_1.0_20-12-26
Bugs: <br>
    Math header command: <br>
    condition: <br>
        
    when users inputs: ops 1+1+1 -> outputs None -> needs to break "1+1+1" into "1", "+", "1", "+", "1" parts

    it is solved by:
    adding a subcommand: "--no-space" which then filters the unsorted text blob and breaks down each component into a few pieces by DataPreprocessing.sortBlock() function that takes these string of unsorted blob then breaks them down.
    