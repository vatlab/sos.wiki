SoS provides a long list of features. Reading through the long [[format specification|Documentation]] can be a boring and even daunting experience. This document tries to address this problem by providing a list of features cross-linked to a number of real-world examples, with links to relevant sections of the format specification. Hopefully this can provide a quick reference to most frequently used features.


## Feature list

* Scripts in SoS script
  * Use of triple quotes [example 1](#example-1-update-sidebars-of-sos-wiki)
* String interoplation
  * Use of wildcards [example 2](#example-2-use-wildcards-to-derive-output-file-names)
* Use Docker image to process data [example 3](#example-3-use-docker-image-to-process-data)

## Example 1: Update sidebars of SoS Wiki

```python
#!/usr/bin/env sos-runner
#vim: set filetype=python: set expandtab : ts=4:
#fileformat=SOS1.0
#
# Author: Gao Wang

# This script parses all .md files from the SoS wiki and generate directory
# level and summary _Sidebar.md. It then commit and push the changes to the
# SOS wiki.
[1]
# Update contents
run('git pull')

[2]
# Parse .md files and generate _Sidebar.md
python('''
import os, subprocess
import glob
res = {}
for mdfile in glob.glob('*/[!_]*.md'):
    item = os.path.split(mdfile)
    # item[0] is subdir name
    # item[1] is the MD file name: file.md
    # Global navigator
    sidebar = '{}/_Sidebar.md'.format(item[0])
    if item[0].capitalize() not in res:
       res[item[0].capitalize()] = []
       with open(sidebar, 'w') as f:
            f.write("**[Wiki Home](https://github.com/bpeng2000/SOS/wiki)**\n\n")
    title = ' '.join([x.capitalize() for x in item[1][:-3].split('-')])
    res[item[0].capitalize()].append('* [[{}|{}]]'.format(title, item[1][:-3]))
    # Local navigator
    local_res = []
    cmd = 'python markdown_toclify.py {} --github'.format(mdfile)
    for line in subprocess.check_output(cmd, shell = True).decode("utf8").strip().split('\n'):
        line = line.rstrip()
        if not line:
           break
        if line == '# Table of Contents':
           # line = '**[{}]({})**'.format(title, item[1][:-3])
           line = '**{}**'.format(title)
        local_res.append(line.replace('#', item[1][:-3] + '#'))
    if len(local_res) > 1:
       with open(sidebar, 'a') as f:
            for line in local_res:
                f.write(line + '\n')
            f.write('\n')
with open('_Sidebar.md', 'w') as f:
    for key in sorted(res.keys()):
        f.write('\n**' + key + '**\n\n')
        for item in res[key]:
            f.write(item + '\n')
''')

[3]
# Commit and push changes
run('''
git merge --ff-only
git commit _Sidebar.md */_Sidebar.md -m 'Update _Sidebar.md of the SoS wiki'
git push
''')
```
[[update_toc.sos]]

This is the SoS script that we use to maintain the sidebars of the SoS Wiki. It basically consists of a Python script and two shell scripts. The shells scripts update wiki contents and pushes changes back to the wiki; the python script parses .md files and generate side bars.

* The Pythons script contains special characters such as `\n`. The script is quoted in `''' '''` and is executed correctly by Python. This is because SoS treats all strings quoted in `''' '''` as raw strings and pass them literally to underlying interpreters.
* The output of command `sos show update_toc.sos` is

```
$ sos show update_toc.sos
This script parses all .md files from the SoS wiki and generate directory
level and summary _Sidebar.md. It then commit and push the changes to the SOS
wiki.

Available workflows: default

default:
  default_1:          Update contents
  default_2:          Parse .md files and generate _Sidebar.md
  default_3:          Commit and push changes
```

## Example 2: String interpolation

This example demonstrate some features of SoS string interpolation.

```python
#!/usr/bin/env sos-runner
#fileformat=SOS1.0

# This example demonstrates string interpolation# features of SoS

[0]
index     = 1
resources = '~/.sos/resource'
files     = ['fileA.txt', 'file"B".txt', 'file C.txt']

print('${resources}/hg19/refgenome.fasta')
print('Index is ${index+2}')
print('All files ${files}')
print('wc -l ${files[0]:>20}')
print('wc -l ${files[0]!r}')
print('wc -l ${files!r}')
print('wc -l ${files!q}')
print('Second file = ${files[${index}]}')
```
Executing this script will yield

```
$ sos run interpolation.sos 
INFO: Execute default_0: 
INFO: input:   []
~/.sos/resource/hg19/refgenome.fasta
Index is 3
All files fileA.txt file"B".txt file C.txt
wc -l            fileA.txt
wc -l 'fileA.txt'
wc -l 'fileA.txt' 'file"B".txt' 'file C.txt'
wc -l fileA.txt 'file"B".txt' 'file C.txt'
Second file = file"B".txt
INFO: output:  []
```

## Example 3: Use wildcards to derive output file names
```python
#!/usr/bin/env sos-runner
#vim: set filetype=python: set expandtab : ts=4:
#fileformat=SOS1.0
#
# Author: Gao Wang

# The 1st step generates output files based on input parameters (x, y) and specified prefix/suffix.
# The 2nd step takes the output of 1st step as input, derive patterns from these input
# file names, and combined with its own parameters (z) to generate output files with
# more complicated file names

[step_1]
x = [0, 1]
y = [100]
output_prefix = 'A'
output_suffix = 'txt'
input: for_each = ['x', 'y']
output: pattern = '${output_prefix}_${_x}_${_y}.${output_suffix}'
run('''touch ${_output}''')

[step_2]
z = [10, 20]
output_prefix = 'B'
output_suffix = 'txt'
input: pattern = '{base}.{ext}', for_each = 'z'
output: pattern = '${output_prefix}_${_z}_{base}.${output_suffix}'
run('''touch ${_output}''')
```

Note that `${}` and `{}` can both be used for option `pattern`. `${}` will be interpreted as strings, `{}` will be interpreted as wildcard objects.

The resulting output files of command `sos run` for this script are:
```
A_0_100.txt  B_10_A_0_100.txt  B_20_A_0_100.txt
A_1_100.txt  B_10_A_1_100.txt  B_20_A_1_100.txt
```

### Example 3: Use docker image to process data

The following script uses fastqc from `compbio/ngseasy-fastqc` docker container to process input data.
The docker image is specified using runtime option `docker_image`, and the fastqc command is 
executed as usual because the input and output directories are mapped into the docker.

Note that under mac the input and output files must be under `/Users` because docker cannot 
see any files outside of `/Users`. 

```
[fastqc_1]
input: '~/Data/Fastq/*.fastq.gz'
output: '~/Temp'

run:     docker_image='compbio/ngseasy-fastqc:1.0-r001'

	fastqc ${input} -o ${output}
```

