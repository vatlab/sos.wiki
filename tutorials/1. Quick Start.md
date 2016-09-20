A SoS script consists of one or more scripts, comments and optional SoS directives. In its simplest form, a sos script is simply a series of scripts that can be executed sequentially by different intepreters.

Let us assume that you are a bioinformaticist needed to compare the expression levels between two samples. After reading some online tutorials, you ended up with some working commands

```bash
# index reference genome
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index
# align reads to the reference genome
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate --readFilesIn control.fasta \
    --quantMode GeneCounts --outFileNamePrefix aligned/control
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate --readFilesIn mutated.fasta \
    --quantMode GeneCounts --outFileNamePrefix aligned/mutated
```

The first command builds an index of the reference genome in prepration for the latter steps, the second command aligns reads from the first sample to the reference genome, and the third command aligns reads from the second sample to the reference genome. Do not panic if you do not know what these commands are doing, this is just an example.

These commands generate, among other files, two files named ``aligned/control.out.tab`` and ``aligned/mutated.out.tab`` with expression counts of all genes. You then wrote a [R](https://www.r-project.org/) script to analyze the results, something like

```R
control.count <- read.table('aligned/control.out.tab')
mutated.count <- read.table('aligned/mutated.out.tab')
# normalize, compare, output etc, ignored.
pdf('myfigure.pdf')
# plot results
dev.off()
```

# Organize your scripts as a SoS script
The project completed successfully and you needed to archive the scripts for later reference. Instead of having two files lying around with perhaps another ``README`` file to describe what you have done, you can write a single SoS script named ``myanalysis.sos`` with content

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.

[1]
# index reference genome
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align reads to the reference genome
run:
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate  --readFilesIn control.fasta \
    --quantMode GeneCounts --outFileNamePrefix aligned/control
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate --readFilesIn mutated.fasta \
    --quantMode GeneCounts --outFileNamePrefix aligned/mutated

[3]
# compare expression values
R:
control.count <- read.table('aligned/control.out.tab')
mutated.count <- read.table('aligned/mutated.out.tab')
# normalize, compare, output etc, ignored.
pdf('myfigure.pdf')
# plot results
dev.off()

```

You can execute two shell scripts and a R script defined in this SoS script sequentially by running command

```bash
sos run myanalysis.sos
```

or simply

```bash
myanalysis.sos
```

if you give `myanalyis.sos` executable permission (`chmod +x myanalysis.sos`).

# Make the script work for other input files
After a while, before you almost forgot about this analysis, you needed to analyze another pair of samples. You could copy ``myanalysis.sos`` to ``myanalysis2.sos``, change filenames and run it, but an easier way is to change your SoS file to accommodate other input files. This can be done by
defining a command line argument and passing files name to a **SoS variable**:

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.

# Two input files in .fasta formats. The first one for control sample
# and the second one for mutated sample.
parameter: fasta_files=['control.fasta', 'mutated.fasta']

[1]
# index reference genome
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align reads to the reference genome
run:
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate \
    --readFilesIn ${fasta_files[0]} --quantMode GeneCounts \
    --outFileNamePrefix aligned/control
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate \
    --readFilesIn ${fasta_files[1]} --quantMode GeneCounts \
    --outFileNamePrefix aligned/mutated

[3]
# compare expression values
R:
control.count <- read.table('aligned/control.out.tab')
mutated.count <- read.table('aligned/mutated.out.tab')
# normalize, compare, output etc, ignored.
pdf('myfigure.pdf')
# plot results
dev.off()
```

A command line argument `fasta_files` is defined in with `parameter` 
keyword. With this definition, you can pass two filenames to
variable `fasta_files` from command line

```bash
sos run myanalysis.sos --fasta_files control1.fasta control2.fasta
```

`${fasta_files[0]}` and `${fasta_files[1]}` in command `STAR --genomeDir
...` are replaced with their values before the commands are executed.

# Ignore steps that do not need to be rerun

Although the SoS script now accepts command line arguments, it is still no more than a compilation of scripts and you immediately realized that it is a waste of time to execute the first command each time. To solve this problem, you can convert the SoS script to a real workflow by telling SoS the input and output of each step:

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.

# Two input files in .fasta formats. The first one for control sample
# and the second one for mutated sample.
parameter: fasta_files=['control.fasta', 'mutated.fasta']

[1]
# create a index for reference genome
output: 'STAR_index/chrName.txt'
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align the reads to the reference genome
input:    fasta_files
depends:  'STAR_index/chrName.txt'
output:   ['aligned/control.out.tab', 'aligned/mutated.out.tab']
run:
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate  --readFilesIn ${input[0]}  \
    --quantMode GeneCounts --outFileNamePrefix aligned/control
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate --readFilesIn ${input[1]}  \
    --quantMode GeneCounts --outFileNamePrefix aligned/mutated

[3]
# compare expression values
output: 'myfigure.pdf'
R:
control.count <- read.table('${input[0]}')
mutated.count <- read.table('${input[1]}')
# normalize, compare, output etc, ignored.
pdf('${output}')
# plot results
dev.off()
```

Here we

- Use **output directive** to specify the expected output of all steps2.
- Use **input directive** to specify the input of step 2. Step 1 by default has no input and input for step 3 by default is the output of step 2, its previous step.
- Use **depends directive** to let step 2 depend on the output of step 1.
- Use `${input[0]}` and `${input[1]}` in step 2 and 3 because these steps now have properly-defined `input`. This variable is defined by step input as the input file of the step.

With such information, when you run the same command

```bash
sos run myanalysis.sos --input control1.fasta control2.fasta
```

SoS will ignore step 1 if this step has been run with output `STAR_index/chrName.txt`. The same happens to step 2 and 3 so all steps will be ignored if you run the script repeatedly with the same input and processing scripts. SoS uses **runtime signature** for each step and will re-run the step if and only if the content or filename of input, output files or the processing scripts are changed.

# Execute steps in parallel
SoS allows execution of workflows in parallel. Although the three steps of this example have to be
executed sequentially, the second step runs the `STAR` command twice on two input files, and can
be executed in parallel. You can tell this to SoS by modifying the script as follows

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.

# Two input files in .fasta formats. The first one for control sample
# and the second one for mutated sample.
parameter: fasta_files=['control.fasta', 'mutated.fasta']

[1]
# create a index for reference genome
output: 'STAR_index/chrName.txt'
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align the reads to the reference genome
sample_type = ['control', 'mutated']
input:    fasta_files, group_by='single', paired_with='sample_type'
depends:  'STAR_index/chrName.txt'
output:   ['aligned/control.out.tab', 'aligned/mutated.out.tab']
run:      concurrent=True
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate  --readFilesIn ${_input!q}  \
    --quantMode GeneCounts --outFileNamePrefix aligned/${_sample_type}

[3]
# compare expression values
output: 'myfigure.pdf'
R:
control.count <- read.table(${input[0]})
mutated.count <- read.table(${input[1]})
# normalize, compare, output etc, ignored.
pdf('${output}')
# plot results
dev.off()
```

Here we

1. Use option `group_by='single'` to pass input one by one to action. The action will be executed twice with `_input` set to the first and second input file respectively.
2. Define a variable `sample_type` and pair it with input files (option `paired_with`). This will generate a variable `_sample_type` for each input file so `_sample_type` will be `control` for the first input file, and `mutated` for the second.
3. Use `${_input!q}` instead of `${_input}` in the script. This is a small trick to shell-quote filenames so that filenames with spaces and other special characters can be properly quoted in shell commands.

Now, if you execute the script with option `-j 2` (2 concurrent processes),

```bash
sos run myanalysis.sos --input control1.fasta control2.fasta -j 2
```

the second step would be run in parallel.

# Writing in Makefile style

Makefile style rules can be very useful in that you do not have to specify the order of execution, just the steps required for certain tasks. SoS' unique design allows both forward- and makefile-style specification of workflows. For example, you can rewrite the first step of the workflow as:

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.
# Two input files in .fasta formats. The first one for control sample
# and the second one for mutated sample.
parameter: fasta_files=['control.fasta', 'mutated.fasta']

[build_index: provides='START_index/chrName.txt']
# create a index for reference genome
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align the reads to the reference genome
sample_type = ['control', 'mutated']
input:    fasta_files, group_by='single', paired_with='sample_type'
depends:  'STAR_index/chrName.txt'
output:   ['aligned/control.out.tab', 'aligned/mutated.out.tab']
run:      concurrent=True
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate  --readFilesIn ${_input!q}  \
    --quantMode GeneCounts --outFileNamePrefix aligned/${_sample_type}

[3]
# compare expression values
output: 'myfigure.pdf'
R:
control.count <- read.table(${input[0]})
mutated.count <- read.table(${input[1]})
# normalize, compare, output etc, ignored.
pdf('${output}')
# plot results
dev.off()
```

Here the `build_index` step is called an auxiliary step, which will only be called when it `provides` a target that is required (but does not exist) by another step. The workflow will execute similarly, but `build_index` will only be called the first time when `START_index/chrName.txt` does not exist.

# Generating reports for your analysis

You can intertwine reports with data analysis so that you can generate reports during the execution of workflow (instead of collecting results and write a report afterwards). All you need to do is to write your report after `'! '`, and using function `report` if needed.

```
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This script aligns raw reads of a control and a mutated sample
# to the reference genome and compare the expression values
# of the samples at genes A, B and C.

# Two input files in .fasta formats. The first one for control sample
# and the second one for mutated sample.
parameter: fasta_files=['control.fasta', 'mutated.fasta']

report:
Author: Your Name
Date: ${time.strftime("%d/%m/%Y")}

[1]
# create a index for reference genome
output: 'STAR_index/chrName.txt'
run:
STAR --runMode genomeGenerate --genomeFastaFile human38.fasta --genomeDir STAR_index

[2]
# align the reads to the reference genome
sample_type = ['control', 'mutated']
input:    fasta_files, group_by='single', paired_with='sample_type'
depends:  'STAR_index/chrName.txt'
output:   ['aligned/control.out.tab', 'aligned/mutated.out.tab']
run:      concurrent=True
STAR --genomeDir STAR_index --outSAMtype BAM SortedByCoordinate  --readFilesIn ${_input!q}  \
    --quantMode GeneCounts --outFileNamePrefix aligned/${_sample_type}

report('# Alignment summary')
report(from_file='Log.final.out')

[3]
# compare expression values
output: 'myfigure.pdf'
R:
control.count <- read.table(${input[0]})
mutated.count <- read.table(${input[1]})
# normalize, compare, output etc, ignored.
pdf('${output}')
# plot results
dev.off()

report:
  # Expression count
  ```
  ![Caption](${output}) 
  ```

[4]
Rmarkdown(output='report.html')
```

After the execution of this workflow, you would get a report file with content similar to

```
Author: Your Name
Date: 5/1/2016
# Alignment summary
```
... content of Log.final.out ...
```
# Expression count
![Caption](myfigure.pdf) 
```

and a nice-looking summary report `report.html` generated from this markdown file.


We have showed you five versions of the same SoS script, each using more features of SoS. This actually demonstrates one of the advantages of the SoS system, namely you can start using SoS in minutes without knowing any of its advanced features, and gradually improve your script if needed.