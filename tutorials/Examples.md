SoS provides a long list of features. Reading through the long [[format specification|Format-Specification]] can be a boring and even daunting experience. This document tries to address this problem by providing a list of features cross-linked to a number of real-world examples, with links to relevant sections of the format specification. Hopefully this can provide a quick reference to most frequently used features.

## Feature list

* Scripts in SoS script
  * Use of triple quotes [example 1](#example-1-update-sidebars-of-sos-wiki)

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
* For simple SoS scripts like this, you can remove section headers `[1]`, `[2]` and `[3]` and execute everything in one step. You can even execute the python code directly in SoS (remove `python('''` and `''')`). The script would become a Python script with SoS provided function `run`.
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
