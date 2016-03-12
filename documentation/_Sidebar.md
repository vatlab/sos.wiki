**[Wiki Home](https://github.com/bpeng2000/SOS/wiki)**

Format-Specification# Table of Contents
- [File header](Format-Specification#file-header)
    - [shebang and file format lines](Format-Specification#shebang-and-file-format-lines)
    - [Script and workflow descriptions](Format-Specification#script-and-workflow-descriptions)
- [Literals and variables](Format-Specification#literals-and-variables)
    - [String literal](Format-Specification#string-literal)
    - [Other literals](Format-Specification#other-literals)
    - [SoS variables](Format-Specification#sos-variables)
    - [Expressions with SoS variables](Format-Specification#expressions-with-sos-variables)
    - [String interpolation](Format-Specification#string-interpolation)
        - [Conversion and format specification](Format-Specification#conversion-and-format-specification)
        - [Alternative sigil](Format-Specification#alternative-sigil)
        - [Nested interpolation](Format-Specification#nested-interpolation)
- [Global variables](Format-Specification#global-variables)
- [Command line options](Format-Specification#command-line-options)
    - [Command line arguments with default values](Format-Specification#command-line-arguments-with-default-values)
    - [Required command line arguments](Format-Specification#required-command-line-arguments)
    - [bool input values](Format-Specification#bool-input-values)
- [Workflow definitions](Format-Specification#workflow-definitions)
    - [Define a single workflow](Format-Specification#define-a-single-workflow)
    - [Define multiple workflows](Format-Specification#define-multiple-workflows)
    - [Shared steps between workflows](Format-Specification#shared-steps-between-workflows)
- [Workflow step](Format-Specification#workflow-step)
    - [step options](Format-Specification#step-options)
    - [Description of step](Format-Specification#description-of-step)
    - [Runtime variables (TBD)](Format-Specification#runtime-variables-tbd)
    - [Input files (`input` directive)](Format-Specification#input-files-input-directive)
    - [Input options](Format-Specification#input-options)
        - [Passing input files all at once (default)](Format-Specification#passing-input-files-all-at-once-default)
        - [Passing files of allowed type (option `filetype`)](Format-Specification#passing-files-of-allowed-type-option-filetype)
        - [Passing files in groups (option `group_by`)](Format-Specification#passing-files-in-groups-option-group_by)
        - [Attaching variables to input filenames (option `labels`, TBD)](Format-Specification#attaching-variables-to-input-filenames-option-labels-tbd)
        - [Looping through values of a SoS variable (option `for_each`, TBD)](Format-Specification#looping-through-values-of-a-sos-variable-option-for_each-tbd)
        - [Conditional skip of a step (option `skip`)](Format-Specification#conditional-skip-of-a-step-option-skip)
        - [Dynamically determined input files (option `dynamic`)](Format-Specification#dynamically-determined-input-files-option-dynamic)
    - [Output files (`output` directive)](Format-Specification#output-files-output-directive)
    - [Output options](Format-Specification#output-options)
        - [Dynamically determined output files (option `dynamic`)](Format-Specification#dynamically-determined-output-files-option-dynamic)
    - [Dependent files (`depends` directive and options)](Format-Specification#dependent-files-depends-directive-and-options)
    - [step actions](Format-Specification#step-actions)
- [Auxiliary workflow steps and makefile style dependency rules](Format-Specification#auxiliary-workflow-steps-and-makefile-style-dependency-rules)
- [Execution of workflows](Format-Specification#execution-of-workflows)

Although most items are optional, a typical SoS script has the following format:

```python
Format-Specification#!/usr/bin/env sos-runner
Format-Specification#fileformat=SOS1.0
Format-Specification#
Format-Specification# Other overall comments such as
Format-Specification#    License
Format-Specification#    change log
Format-Specification#

Format-Specification# Description of the workflows defined in
Format-Specification# script

Format-Specification# workflow1
Format-Specification# Description of workflow1

Format-Specification# workflow2
Format-Specification# Description of workflow2
Format-Specification#

Format-Specification# global variables
var1=value1
var2=value2
...

[parameters]
Format-Specification# comment 1
par1=default1

Format-Specification# comment 2
par2=default2

[step1: options]
Format-Specification# description 1
var3=value3
input:
depends:
output:

action code


[step2: options]
var4=value4
input:
depends:
output:

action code
```

Format-Specification#Format-Specification# File header
Format-Specification#Format-Specification#Format-Specification# shebang and file format lines

A SoS script usually starts with lines

```python
Format-Specification#!/usr/bin/env sos-runner
Format-Specification#fileformat=SOS1.0
```

The first line allows the script to be executed by command `sos-runner` if it is executed as
an executable script. The second line tells SoS the format of the script. The `Format-Specification#fileformat`
line does not have to be the first or second line but should be in the first comment block.
SOS format 1.0 is assumed if no format line is present.

Other lines in the first comment block are ignored. If you are a vi/vim user, it can be a good
idea to add

```python
Format-Specification# vim: set filetype=python: set expandtab : ts=4:
```

so that vim can highlight your script as a Python script.

Format-Specification#Format-Specification#Format-Specification# Script and workflow descriptions

Comment blocks after the shabang and format lines and before any workflow description and
SoS statement are considered description of the entire SoS script.

Comment blocks after a comment line with only workflow name and before any SoS statement
are considered workflow descriptions. Workflow descriptions can be put at the front
of the script or between sections.

For example, the following SoS scripts defines three workflows with script description and
descriptions of the first two workflows in the front, and the description of the last workflow
before `workflow3` is defined.

```python
Format-Specification#fileformat=SOS1.0

Format-Specification# overall description
Format-Specification# ...

Format-Specification# overall description
Format-Specification# ...

Format-Specification# workflow1
Format-Specification# description of workflow 1
Format-Specification# ...
Format-Specification# ...

Format-Specification# still belong to workflow 1
Format-Specification# ...

Format-Specification# workflow2
Format-Specification# description of workflow 2
Format-Specification# ...

Format-Specification# still description of workflow 2

[workflow1_1]
[workflow2_1]

Format-Specification# ignored comment because it does not start with workflow name
[workflow2_1]

Format-Specification# workflow3
Format-Specification# description
[workflow3_0]

Format-Specification# ignored comment
[workflow3_10]
```

Format-Specification#Format-Specification# Literals and variables

SoS uses [Python](http://www.python.org) syntax for literals and variables with some minor modifications.
Although **any types of Python objects can be used in SoS**, the most commonly used ones are strings and lists.

Format-Specification#Format-Specification#Format-Specification# String literal

* Strings are quoted text. You can use `' '`, `" "`, `''' '''`, and `""" """` to quote your text. Different quotation styles allows you to quote string with another string quotation character (e.g. `"Letter 'a'"`).
* Backslash can be used to enter special characters (e.g. '\n'). Instead of using python raw string prefix (e.g. `r'raw\n'`), **SoS automatically treats string quoted by `' '` and `''' '''` as raw strings**. If you are uncertain what this means, always use single quotation marks.

Multi-line string literal should be quoted by triple quotes, for example,

```python
script = '''
Format-Specification# a complete script
for a in [a, b, c]:
   process s
'''
```

Format-Specification#Format-Specification#Format-Specification# Other literals

All other literals follow standard Python syntax so please read some python tutorials (e.g. [the official tutorial](https://docs.python.org/2/tutorial/introduction.htmlFormat-Specification#using-python-as-a-calculator) if you would like to learn more about them. The most frequently used literals in SoS is list of strings, which has format

```python
['a', 'b']
```

where comma separated strings are enclosed by `[` and `]`. Items in a list can be accessed by their indexes (starting from 0) or slices.

Format-Specification#Format-Specification#Format-Specification# SoS variables

SoS variables are case-sensitive python variables associated with the execution of SoS scripts. They can be of any Python types and be defined almost anywhere in a SoS script.

For example

```python
resource_path = '/path/to/resource'
sample_names = ['sample1', 'sample2']
```

defines two variables `resource_path` (a string) and `sample_names` (a list).

Variable assignment can expand several lines as long as there is no syntax error and no ambiguity. For example,

```python
name_map = {
'A': 'aaa',
'B': 'bbb'
}
```

is allowed.

Format-Specification#Format-Specification#Format-Specification# Expressions with SoS variables

Any python expressions involving any SoS variables and defined functions can be used in SoS scripts. For example

* `input[0]` gets the first input file
* `bamfiles[1:]` returns all but the first item in list `bamfiles`
* `os.path.basename(input[0])` get the base name of input file
* `[x for x in input if '_R1_' in x]` returns all files with `_R1_` in its names
* `{x:os.path.basename(x) for x in input_files}` returns a dictionary with filenames as keys and basename of filenames as values.
* `output_dir + '/' + input[0] + '.bai'` return a file under `output_dir` with `.bai` appended to filename.
* `os.path.getsize(input[0])` return size of specified file
* `os.path.getsize(input[0]) > 0` return `True`
* `os.environ['MY_VAR']` return the value of environment `MY_VAR`.
* `glob.glob('*.txt')` return a list of files with extension `.txt` under the current directory.

Note that SoS makes available modules `glob`, `os`, `sys`, and more modules can be imported with workflow action.

Format-Specification#Format-Specification#Format-Specification# String interpolation

On top of python string manipulation functions and similar to recently introduced (Python 3.6) format string, SoS uses string interpolation to replace variables and expressions within a string with their values. For example

```python
ref_genome = '${resource_path}/hg19/refGenome.fasta'
title = 'Sample ${sample_names[0]} results'
all_names = 'Samples ${sample_names}'
```

Here the value of variable `resource_path` and expression `sample_names[0]` are replaced with their values when they are quoted between `${` and `}` in a string literal.
Depending on the return type of the expression

* String representations (`repr(obj)`) are returned for objects in simple Python types (e.g. string, True, False, None, numeric numbers)
* For objects with an iterator interface (e.g. Python `list`, `tuple`, `dict`, `set`), SoS join the string representation of each item by a space or comma as specified by formatter `!,` (see later). For example,

  * list of strings will be automatically converted to a string by joining strings with a space or comma. (e.g. `${sample_names}` will be expanded to `sample1 sample2` if `sample_names=['sample1', 'sample2']`),
  * dictionary of strings will be automatically converted to a string by joining dictionary keys with no guarantee on the order of values (e.g. `${names!,}` will be expanded to `A,B` or `B,A` if `names={'A':'sample1', 'B':'sample2'}`).

You can continue to use Python string functions such as

```python
ref_genome = resource_path + '/hg19/refGenome.fasta'
title = 'Result for the first sample {} is invalid'.format(sample_names[0])
```

but string interpolation is recommended for multi-line scripts because it is easier to read. Note that string interpolation can only be used in string literals so usages such as

```python
action='run'
${action}('command')
```

are not allowed.

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Conversion and format specification

SoS interpolation also support all string format specification as in the [Python string format specifier](https://docs.python.org/2/library/string.htmlFormat-Specification#formatspec),
that is to say, you can use `: specifier` at the end of the expression to control the format of the output. For example `'${1/3. :.2f}'` would produce `0.33`
instead of its long representation `0.3333333333333333`.

SoS also supports string conversion as specified in [Python string format specifier](https://docs.python.org/2/library/string.htmlFormat-Specification#formatspec).
For example, the `!r` conversion return a properly quoted string so `${'string'!r}` would be `'string'` instead of `string`. This
is very useful because instead of using `"${input}"` in cases such as

```python
R('''
read.csv("${input}")
''')
```

You can do

```python
R('''
read.csv(${input!r})
''')
```

because input file can in theory (although rare) contains quotation marks. So if `input=['filename".txt']`,
`read.csv("${input}")` would be interpolated to `read.csv("filename".txt")` and fail,
and `read.csv(${input:r})` would be interpolated to `read.csv('filename".txt')` and run correctly.

SoS supports a special `!q` (quoted) conversion that converts filenames to proper filenames that can be used in
shell command. For example, if the name of your input file contains space, e.g. `input=['result/Bon Jovi.txt']`,

```python
run('cat ${input}`)
```

would fail because file `result/Bon` does not exist.

```python
run('cat ${input!q}`)
```

works because the command would be translated to shell-recognizable format such as `cat 'result/Bon Jovi.txt'`
or `cat result/Bon\ Jovi.txt`.

SoS also supports a `,` conversion flag that can be appended to `!r`, `!q`, `!s` or just `!`. This tells SoS to join items of sequences by comma instead of a space. For example

```python
files=['AB.txt', 'C D.txt']
fname = '${files!q,}'            Format-Specification# AB.txt,C\D.txt or AB.txt,'C D.txt'
numbers=[1, 2, 4, 5]
nname = '${numbers!,}'           Format-Specification# 1,2,4,5
```

will produce `fname='AB.txt,C\D.txt'` and `nname='1,2,4,5'`. The latter can be useful, for example, if you would like to pass a variable to a R script (e.g. `name=c(${numbers!,})`).

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Alternative sigil

Because a SoS script can include scripts in different languages with different sigils (special characters used to enclose expression), **SoS allows the use of different sigils** in the script. Whereas the default sigil (`${ }`) has to be used for global variables, other sigils can be used for different sections of the script. For example

```python
[step_10: sigil=`%( )`]
title = 'Sample %(sample_names[0]) results'

run('''
for file in *.fastq
do
    echo Processing ${file} ...
    echo %(title)
done
''')
```

uses a different sigil style because the embedded shell script uses `${ }`. In this example `${file}` keeps its meaning in the shell script while `%(sample_names[0])` and `%(title)` are replaced by SoS to their values.


Format-Specification#Format-Specification#Format-Specification#Format-Specification# Nested interpolation

SoS supports nested interpolation, for example

```python
'${input[${index}]}'
```

would evalulate `${index}` first and evaluate `${input[?]}` where `?` is the result of `${index}`.

SoS will not interpolate a nested expression if it causes an error. For example, if `sigil='[ ]'`, SoS will
not interpolate `[1]` in `"[['a', 'b', 'c'][1]]"` because `['a', 'b', 'c']1` is not a valid expression.
It will instead keep `[1]`, evaluate `['a', 'b', 'c'][1]` and return `b` as the final result. It is
of course much better to change to a different sigil than confusing yourself with such expressions.

Format-Specification#Format-Specification# Global variables

Before the definition of any section (in the format of `[section_name: options]`, you can define arbitary number of global variables.
These are usually constant string variables such as version and date of the script and pathes to various resources.

In addition to user-defined global variables, SoS defines the following variables before any variables are defined

* `workflow_name` (constant string): name of the workflow being executed
* `sos_version` (constant string): version of sos
* `home` (constant string): home directory
* `workdir` (string): full path to the current working directory

The variables are evaluated in the order at which they are defined so variables used by others must be defined beforehand. For example

```python
resource_path = '~/.resource'
ref_genome = '${resource_path}/hg19/reference'
```

is acceptable but

```python
ref_genome = '${resource_path}/hg19/reference'
resource_path = '~/.resource'
```

is not.

Format-Specification#Format-Specification# Command line options

Format-Specification#Format-Specification#Format-Specification# Command line arguments with default values

SoS looks for a `[parameters]` section for command line options and their default arguments. The format of each variable is

```
Format-Specification# comment
var_name=default_value
```

The default value can be number, string, list of string, or expressions that return these types. Other types can be used but there is no guarantee that they can be converted from command line arguments sucessfully. For example

```
Format-Specification# path to tool gatk
gatk_path='~/bin/GATK'
```

defines a variable `gatk_path` with default value `'~/bin/GATK'`.

```
Format-Specification# A list of sample names
sample_names=[]
```

defines a variable `sample_name` with default value `[]`. And

```
Format-Specification# A list of sample names
gatk_path=config('gatk_path', config_file='~/.sos_config')
```

calls a pre-defined Python function `config` to get the value of `gatk_path` from a configuration file.

The comments before variable definition are meaningful because they will appear in the help message of the script (`sos show script`).
The default values not only determines the values of variable when they are not specified from command line, but also determines the type of input these parameters accept.

For example, with the above definitions for command arguments `--gatk_path` and `sample_names`, you can pass values to these variables from command line,

```bash
sos run myscript.sos --gatk_path /path/to/gatk --sample_names A1 A2 A3
```

A list will be passed to `sample_names` even if only a single value is provided (e.g. `sample_names=['A1']` for `--sample_name A1`).
Attempts to pass more than one values (a list) to `gatk_path` (e.g. `--gatk_path /path1 /path2`) will trigger an error.

Format-Specification#Format-Specification#Format-Specification# Required command line arguments

In cases where there is no suitable default values and/or command line arguments are mandatary, you can list the type of arguments (e.g. `int`, `bool`, `str`, `list` (of strings only)) in place of default values. For example, if an integer parameter `cutoff` is required, you can define it as

```python
Format-Specification# cutoff value
cutoff = int
```

This will force the users to provide an integer to this parameter. You can do the same for lists but SoS assumes that you need a list of strings. For example, the following definition

```python
Format-Specification# input bam files
bam_files = list
```

request a list of strings from command line. SoS will return a list even if only one value is provided.

Format-Specification#Format-Specification#Format-Specification# bool input values

If you request a boolean parameter through default value (`True` or `False`) or type (`bool`), you can specify the parameter using values `yes`, `true`, `t`, `1` (case insensitive) for `True` and `no`, `false`, `f`, `0` for `False` from command line. That is to say, you can set parameter `scale` defined as follows

```python
scale = False
```

to `True` by passing `--scale true` or `--scale yes`.

Format-Specification#Format-Specification# Workflow definitions

A SoS script can specify one or more workflows. Each workflow consists of one or more numbered steps. The numbers (should be non-negative) specify the **logical order** by which the steps are executed, but a later step might be executed before the completion of previous steps if it does not depend on the output of these steps.

Format-Specification#Format-Specification#Format-Specification# Define a single workflow

A single pipeline can be specified without a name in a SoS script. For example, the following sections specify a pipeline with four steps `5`, `10`, `20`, and `100`.
As you can see, the workflow steps can be specified in any order and do not have to be consecutive (which is actually preferred because it allows easy insertion of extra steps).

```
[5]
[20]
[10]
[100]

```

Workflows specified in this way is the `default` step and actually called `default` in SoS output. If you want to give it a meaningful name, you can specify the steps as

```
[mapping_5]
[mapping_20]
[mapping_10]
[mapping_100]
```

Because the SoS script defines only one workflow (`mapping`), you do not have to specify the name of workflow from SoS command

```bash
sos run myscript.sos --input input1.fasta
```

Unnumbered workflow steps such as `parameters` have their own uses and are not part of a workflow.

Format-Specification#Format-Specification#Format-Specification# Define multiple workflows

A SoS script can define multiple workflows. For example, the following sections of SoS script defines two workflows named ``mouse`` and ``human``.

```
[mouse_10]
[mouse_20]
[mouse_30]
[human_10]
[human_20]
[human_30]
```

You will have to specify which workflow to execute from the command line, e.g.

```bash
sos run myscript mouse --input input1.fasta
```

If you would like to define a ``default`` and a named workflow, you can define them as

```
[10]
[20]
[30]
[test_10]
[test_20]
[test_30]
```

The `default` workflow will be executed by default using command

```bash
sos run myscript.sos --input input1.fasta
```

The `test` workflow will be executed if its name is specified from the command line

```bash
sos run myscript.sos test --input input1.fasta
```

Format-Specification#Format-Specification#Format-Specification# Shared steps between workflows

The most common motivation of defining multiple workflows in a single SoS script is that they share certain processing steps. If this is the case, you can define sections such as

```
[mouse_10,human_10]
[mouse_20]
[human_20]
[mouse_30,human_30]
```

or

```
[*_10]
[mouse_20]
[human_20]
[*_30]
```

or

```
[*_10]
[mouse_20,human_20]
[fly_20]
[*_30,fly_50]
[fly_40]
```

In the last case, step defined by `[*_30,fly_40]` will be expanded to ``mouse_30``, ``human_30``, ``fly_30``, and ``fly_50`` and will be executed twice for the `fly` workflow. Note that
workflow steps can use variable `workflow_name` to act (slightly) differently for different workflows. For example,

```python
[mouse_20,human_20]
reference = mouse_reference if workflow_name == 'mouse' else human_reference

input: fasta_files
depends: reference

run('''... ${reference}... ''')
```

Here the expression `mouse_reference if workflow_name == 'mouse' else human_reference` returns `mouse_reference` if the workflow `mouse` is executed, and `human_reference` otherwise.

Format-Specification#Format-Specification# Workflow step

Although no item is required for a SoS step, a complete SoS step can have the following form

```
[name_step: option1, option2, ...]
Format-Specification#
Format-Specification# description of the step
Format-Specification#

step_variable=value

input:    input files, opt1=value1, opt2=value2
depends:  dependent files
output:	  output files, opt1=value1, opt2=value2

step_action

```

Format-Specification#Format-Specification#Format-Specification# step options

**Step options** are specified after step name and controls how the step will be executed. SoS provides the following options

* **`skip`**: the whole step will be skipped as if it is not defined at all in the script. This option provides a quick method to disable a step.
* **`nonconcurrent`**: if the step action will be repeated (using input options `group_by` or `for_each`), the loop actions are assumed to be parallel executable. If for some reason this assumption is wrong, you can set option `nonconcurrent` to let the actions execute sequentially.
* **`blocking`**: the step can only be executed by one instance of SoS. All other SoS instances will wait until one instance complete this step. This option should be used for actions such as the creation of index and downloading of resources.
* **`sigil`**: alternative sigil of the step, which should be a string with space. E.g. `sigil='[ ]'` allows the use of expressions such as
  `[input]` in this step.
* **`target`**: target filename that will trigger an [auxillary step](Format-SpecificationFormat-Specification#auxiliary-workflow-steps-and-makefile-style-dependency-rules).
* **`input_alias`**: this option creates a variable with all input files of the step that allows them to be referred by later steps. The value of this option should be a quoted string (e.g. input_alias='raw_reads'). **TBD: should this variable be defined before or after the `input` directive? This makes a huge difference because `input` can filter even override what are passed to the step.**
* **`output_alias`**: this option creates a variable with all output files of ths step that allows them to be referred by later steps. The value of this option should be a quoted string (e.g. outpu_alias='aligned').

Format-Specification#Format-Specification#Format-Specification# Description of step
The first comment block after the section head (`[]`) is the description of the section and will be displayed in the output of command `sos show script`.


Format-Specification#Format-Specification#Format-Specification# Runtime variables (TBD)

**Variables can be defined before or after step directives (`input`, `output`, etc) but cannot be defined between them**. Variables defined before directives
are evalulated before step directives are interpreted. Variables defined after directives are considered part of the step action. More specifically,

* Before entering the step:
  * **`step_index`** (string) is defined automatically as the index of the current step
  * **`step_input`** (list of strings): output from the last completed step, or `[]` for the first step.

* Before step directives are interpreted:
  * **step variables** are interpreted in preparation for the step. It is possible to redefine `step_input` here.

* The `input` directive generates the following (temporary) variables:
  * **`input`** (list of strings): selected input files. Depending on input options, step action might be executed multiple times with different set of `input` files.
  * **file label variables** (list of strings): Labels of files in `input` if `labels` option is defined.
  * **loop variables** (string): value of loop variables if `for_each` option is defined

* The `output` directive generates the following (temporary) variable:
  * **`step_output`** (list of strings): output from the step

* The `depends` directive generates the following (temporary) variable:
  * **`step_depends`** (list of strings): dependent files

* **variables defined in step action** will be evaluated, possibley repeatedly with the execution of action step.

Format-Specification#Format-Specification#Format-Specification# Input files (`input` directive)

The input of SoS step follows the following rules:

* **the input of a SoS step is by default the output of the previous step**, which is `[]` for the first step.
* **directive `input`**, which could be **a list** of filenames (string literal, variables, or expressions that return filenames).  Wildcard characters (`*` and `?`) are always expanded. Nested lists are flattened.

Examples of input specification are as follows:

```
input: []

input:
    'file1.fasta', 'file2.fasta'

input:
    'file*.fasta', 'filename with space.fasta'

input:
    'file*.txt',
    'directory/file2.txt'

input:
    aligned_reads

input:
    aligned_reads, reference_genome

input:
    aligned_reads[2:]

input:
    'data/*.fastq'

input:
    '*/GXT*.fastq'

input:
    func(parameter)
```

It is worth noting that

* The first examples shows that the step does not need any input file (so it does not depend on any other step).
* It does not matter if `aligned_reads` and `reference_genome` are strings or lists of strings because SoS will flatten nested lists to a single list of filenames.
* `input` directive tries to expand filenames with wildcard characters (`*` and `?`). This can be very useful for workflows that, for example, regularly scan a directory and process unprocessed files. However, because the value of this step depends on availability of files, the output of `sos show script` and the execution path will be unpredictable, and even wrong if there is no available file during the execution of `sos show script`. Option `dynamic` is required for such input files if they are meant to be determined at runtime.

Format-Specification#Format-Specification#Format-Specification# Input options

The input options of a SoS step control how input files are passed to the step action. They should be keyword arguments appended to list of input files.

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Passing input files all at once (default)

This is the default action for a SoS step. That is to say, action in the following step will get all
`input_files` as its input (variable `input`) to step action.

```
[step]
input:
    input_files

run('echo ${input}')

```

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Passing files of allowed type (option `filetype`)

Emission options are appended to input file list as comma separated lists. A python parameter syntax is required.

Option `filetype` accepts one or more filetypes or a lambda function. For example,

```
[step]
input:
	input_files, filetype='*.fastq'
```

passes only files with extension `*.fastq`.

```
[step]
input:
	input_files,
	filetype=['*.fastq', '*.fastq.gz']

```

passes only files with extension `.fastq` or `.fastq.gz`. Under the hood SoS treats the pattern as Unix shell-stype wildcard pattern (with `*`, `?`, `[seq]` and `[!seq]`, see [doc](https://docs.python.org/2/library/fnmatch.htmlFormat-Specification#module-fnmatch) for details) so

* **`filetype='.txt'` does not match `file.txt`**
* `filetype='*.fastq*'` matches `a.fastq`, `a.fastq.gz` and `a.fastq.zip`
* `filetype='[!_]*.txt'` matches `file1.txt` but not `_file1.txt`

If you need more refined control over the selection of files, you can use lambda functions (a bit python knowledge is required). For example,

```
[step]
input:
	input_files,
	filetype=lambda x: open(x).readline().startswith('Format-Specification#Format-Specification#fileformat=VCF4.1')

```

passes only files with the first line starting with string `Format-Specification#Format-Specification#fileformat=VCF4.1``.

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Passing files in groups (option `group_by`)

Option `group_by` pass input files in groups. For example,

```
[step]
input:
	'file1', 'file2', 'file3', 'file4',
	group_by='single'

run('echo ${input}')

```

will execute `run('echo ${input}')` four times, with `input` set to `['file1']`, `['file2']`, `['file3']` and `['file4']` respectively.

Other values of `group_by` includes

* `'pairwise'`: yields two groups `['file1', 'file2']`, `['file2', 'file3']`, and `['file3', 'file4']`.
* `'combinations'`: yields six groups `['file1', 'file2']`, `['file1', 'file3']`,  `['file1', 'file4']`, `['file2', 'file3']`, `['file2', 'file4']` and `['file3', 'file4']`.
* ``pairs``: yields `['file1', 'file3']` and `['file2', 'file4']`. It basically split the input files in half and match files in the first half with files in the second half.

for four input files. Obviously, the output of the `pairs` cases depends on the order of files. If you need to pair files in any particular order, you can control it in input. For example

```
[step]
input:
	sorted([x for x in fastq_files if '_R1_' in x]),
	sorted([x for x in fastq_files if '_R2_' in x]),
	group_by='pairs'

run('echo ${input}')

```

will take all input files and sort them by `_R1_` and `_R2_` and by filename. For example, four files
`FEB_R1_1.txt FEB_R2_2.txt FEB_R1_2.txt FEB_R2_1.txt` will be sorted as
`FEB_R1_1.txt FEB_R1_2.txt FEB_R2_1.txt FEB_R2_2.txt` and be sent to step
action in two groups `['FEB_R1_1.txt', 'FEB_R2_1.txt']` and `['FEB_R1_2.txt', 'FEB_R2_2.txt']`.

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Attaching variables to input filenames (option `labels`, TBD)

There are cases where the command line options or output directories depends on input filename. SoS allows you to label each filename with one or more variables so that they can be used accordingly. For example, if you have input files `bam_files` with values

```python
bam_files = ['case/A1.bam', 'case/A2.bam', 'ctrl/A1.bam', 'ctrl/A2.bam']
```

You might want to define some derived variables such as

```python
mutated = [x.split('/')[0] for x in bam_files]
sample_name = [os.path.basename(x).split('.')[0] for x in bam_files]
```

with values

```python
mutated = ['case', 'case', 'ctrl', 'ctrl']
sample_name = ['A1', 'A2', 'A1', 'A2']
```

Then, if you are processing these files individually, or in pairs, you can attach values of these derived variables as follows:


```python
[step]
input:
	bam_files,
	group_by='pairs', labels=['mutated', 'sample_name']

run('process ${input} with variables ${_mutated} and ${_sample_name}')

```

Here `bam_files` will be passed in pairs with file labels set to variables with `_` prefixed to their names. More specifically,

* Group1: `input = ['case/A1.bam', 'ctrl/A1.bam']`, `_mutated=['case', 'ctrl']`, `_sample_name=['A1', 'A1']`
* Group2: `input = ['case/A2.bam', 'ctrl/A2.bam']`, `_mutated=['case', 'ctrl']`, `_sample_name=['A2', 'A2']`

This is equivalent to

```python
[step]
input:
	bam_files,
	group_by='pairs'

_mutated = [x.split('/')[0] for x in input]
_sample_name = [os.path.basename(x).split('.')[0] for x in input]

run('process ${input} with variables ${_mutated} and ${_sample_name}')

```

but it is cleaner because you do not have to do this each time when `bam_files` is used.


Format-Specification#Format-Specification#Format-Specification#Format-Specification# Looping through values of a SoS variable (option `for_each`, TBD)

Option `for_each` allows you to repeat step actions for each value of a variable. For example, if

```python
method=['method1', 'method2']
```

You can repeat the analysis with each method using

```
[step]
input:
	bam_files,
	for_each='method'

run('Analyze ${input} with method ${_method}')
```

The step action will be executed twice with value of parameter `_method` set to `'method1'` and `'method2'` respectively.

Nested loops are also allowed. For example, if

```python
method=['method1', 'method2']
parameters=['-5', '-9']
```

You can execute

```
[step]
input:
	bam_files,
	for_each=['method', 'parameter']

run('Analyze ${input} with method ${_method} and parameter ${_parameter}')
```

with parameters

* `_methods='method1', _parameter='-5'`
* `_methods='method1', _parameter='-9'`
* `_methods='method2', _parameter='-5'`
* `_methods='method2', _parameter='-9'`

If you would like to loop the action with several parameters, you can put them into the same level using

```
[step]
input:
	bam_files,
	for_each='method,parameter'

run('Analyze ${input} with method ${_method} and parameter ${_parameter}')
```

The action will then be executed twice with parameters

* `_methods='method1', _parameter='-5'`
* `_methods='method2', _parameter='-9'`

Finally, option `for_each` assumes that the steps can be executed independently and concurrently and will
try to execute the actions in parallel if the script is executed in parallel mode (option `-j`). If for some
reason this assumption is wrong and the step needs to be executed sequentially, you should use the
`nonconcurrent` section option to execute loop actions sequentially.


Format-Specification#Format-Specification#Format-Specification#Format-Specification# Conditional skip of a step (option `skip`)

Option `skip=True` will make SoS skip the execution of the current step. Using `skip=True` is not very useful so this option is often used with a SoS variable. For example

```python
[10: output_alias='fasta_files']
input:
	fasta_files,
	skip=len(fasta_failes) == 1

output: 'merged.fasta'

run('command to merge multiple fasta files.')
```

Here the `skip` option gets the value of `True` if there is only one input file. The command to merge multiple input files would then be skipped.

This example also shows a trick on providing consistent input for later steps. When there is only one file in `fasta_files`, the step will be ignored so
`fasta_files` is unchanged. If there are multiple files in `fasta_files`, the step will be executed and generates a new fasta file
called `merged.fasta`. The step option `output_alias='fasta_files'` will save output to vaiable `fasta_files` so that the following
steps will always get `fasta_files` with a single file.


Format-Specification#Format-Specification#Format-Specification#Format-Specification# Dynamically determined input files (option `dynamic`)

In order to determine the best execution strategy, SoS evaluates all expressions for all steps before the execution of a workflow to figure
out input and output of steps. This works most of the time but sometimes the input of a step can only be determined at runtime. For example,
if you would like your workflow to automatically scan an input directory and process all fasta files under it, or if a previous step produces
files that cannot be determined beforehand, you can specify input files as follows,

```python
input: 'input/*.fasta'
```

The problem is that no file or a wrong set files might exist during the plannng stage so SoS might skip this step or start the step
with a wrong set of files. To address this problem, you can declare the input of this step as `**dynamic**` by passing option
`dynamic=True` to it,

```python
input: 'input/*.fasta', dynamic=True
```

This tells SoS that the input of this step can only be determined at runtime and will execute the step only after all its previous
steps have been completed.


Format-Specification#Format-Specification#Format-Specification# Output files (`output` directive)

Output files of a step can be specified by item `output`. Whereas `input` is a directive to overide or
change SoS provided variable `step_input` to produce one or more variable `input`, the `output` is a
directive to specify `step_output` which should be `[]` if no output is generated (or of interest). For example,

```python
[10]
input:
	fasta_files

depends:
	reference_seq

output:
	'output/aligned.bam'

```

The `output` and `input` directives are usually specified independently. However, if the output is derived from
groups of input files, it can be easier for `output` to be derived from `input` files. For example, the following
step accepts one or more bam files and index them using command `samtools index`. The input files are passed one
by one so generate multiple `output` files (`'${input}.bai'`). The output of this step is then the collection of
all such output files.

```python
[10]
input:
	bamfiles, group_by='single'

output:
	'${input}.bai'

run('''samtools index ${input} ''')

```

Note that label and loop variables (options `labels` and `for_each`) can also be used, and

```python
output: '${input}.bai'
```

is equivalent, but preferred to

```python
output: [x + '.bai' for x in bamfiles]
```
for this particular example.

Format-Specification#Format-Specification#Format-Specification# Output options

Similar to `input`, directive `output` also accept output options as `key=value` pair after the output files.

Format-Specification#Format-Specification#Format-Specification#Format-Specification# Dynamically determined output files (option `dynamic`)

Similar to the cases with [dynamic input files](Format-Specification#dynamically-determined-input-files-option-dynamic), the
output of some steps could also not be determined beforehand. For example, with

```python
output: 'results/*.bam'
```

SoS might think this step does not produce any output if there is currently no `*.bam` file under directory
`results`. Subsequent steps that depend on this output might also fail. To address this problem, you can
declare the output of this step as `**dynamic**` by adding option `dynamic=True` to the output files,

```python
output: 'results/*.bam', dynamic=True
```

This effectively makes the output of this step (`step_output`) and any step that depends on it dynamic
and be treated differently during the planning of the workflow.


Format-Specification#Format-Specification#Format-Specification# Dependent files (`depends` directive and options)

This item specifies files that are required for the step. Although not required, it is a good practice to list resource files and other dependency files for a particular step. For example

```python
[10]
input:
	fasta_files

depends:
	reference_seq

```

Similar to directive `output`, dependent files can also be defined after `input` directive and consist of
dependent files determined from loop variables. Option `dynamic` is also available for `depends` directive.

The following figure summarizes the effect of `input`
and `output` directives and input options `group_by` and `for_each` on the flow
of input and output files and related variables.

[[/media/step_options.jpg]]

Format-Specification#Format-Specification#Format-Specification# step actions

Step action should be defined **after** step directives. SoS considers any line before the next section head (`[]`) or the end of file as the action of the step.
**Any python statements and SoS variables can be used**.

For example, a step coud define action

```python
run('command1')
run('command2')
```

to execute multiple commands, and define extra pipeline variables

```python
basename = [os.path.basename(x) for x in input]
run('command1 with ${basename}')
```

use condition

```python
if action1() != 0:
    action2()
```

or loop

```python
for k, v in locals().items:
    print('{}={!r}'.format(k,v))
```

to print out all SoS variables or perform some actions repeatedly. **SoS interpret action statements one by one using modified python syntax** (interpolation and raw string rules) so whereas

```python
a = '${b + c}'
run(' command with ${a} ')
```

works,

```python
for _method in ('m1', 'm2'):
    run(' command with ${_method} ')
```

will not because Python does not perform string interpolation within the loop. You can instead do

```python
for _method in ('m1', 'm2'):
    run(' command with {}'.format(_method))
```

though.

Please refer to [step actions](Workflow-Actions) for SoS defined functions.

Format-Specification#Format-Specification# Auxiliary workflow steps and makefile style dependency rules

Auxiliary steps are special steps that are used only when a target is needed but not available. Such steps are defined in the format of

```python
[step_name_without_index : target=pattern]

step_input = expression involving step_output

input:
depends:
action()

```

where

* Step name does not have an index.
* An option `target` specifies that pattern of files that triggers the step.
* There is no `output` directive.
* `step_input` should be explicitly calculated from a SoS provided `step_output`

For example,

```python
[index_bam : target='*.bam.bai']
Format-Specification#
Format-Specification# index bam file if its index is needed

Format-Specification# input file should be filename.bam if the output is filename.bam.bai
step_input = [x[:-4] for x in step_output]

input: group_by='single'

Format-Specification# create ${input}.bai from ${input}
run('samtools index ${input}')

```

defines a step called `index_bam`. When a file with extension `*.bam.bai` is required but does not exist,
for example when the following step

```python
[align_100]

depends: input[0] + '.bai'
...

```

is executed with input `['A1.bam']`, SoS will check if there is an auxillary step to produce it and
call that step with `step_output=['A1.bam.bai']` but no `step_input`. In this example the `index_bam` step
will figure out what the input files are needed (`step_input=...`) and execute the step as a regular SoS step
if files specified by `step_input` exist, and execute other auxiliary steps to produce required files otherwise.

You might have already realized that an auxiliary step is a makefile style step and you can use this technique to build complete
workflows in a way similar to [snakemake](https://bitbucket.org/johanneskoester/snakemake). That is to say, you can define multiple
auxiliary steps (rules in snakemake's term) and let SoS determine what steps to execute depending on what workflow target to produce.
You can even mix the forward, input-oriented style with backward, output-oriented style in SoS. However, **auxiliary steps are
designed to be helper steps that could be called multiple times during the execution of a workflow**. If you are strongly inclined
to the makefile-like rule-based workflow system, make or snakemake should be better because they are specifically designed around
that paradigm.


Format-Specification#Format-Specification# Execution of workflows

Logically speaking, for a given script and pipeline, SoS will

* Evaluate global variables in the order that they are specified (defined before the first section)
* Evaluate parameters with either command line input or their default values
* Evaluate the rest of steps in numeric order

Actual execution order depends on step actions, input output directives of SoS steps, and option `-j`.
In the sequential execution mode (by default),
all steps are executed one by one with auxillary steps called when necessary. If a script is written without any step option and
input and output files, it will be executed sequentially even in parallel execution mode (with `-j` option).

If the steps are described with necessary input and output information, steps in SoS workflows can be executed in parallel. The
following figure illustrates the impact input/output directive on the execution order of workflows. Note that a step with
unknown `input` (no `input` at present step and no `output` at previous step) can only be executed after all its previous steps
are completed can become bottlenecks of the workflow.

[[/media/workflow.jpg]]\n\n