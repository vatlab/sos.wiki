SoS provides a long list of features. Reading through the long [[format specification|Format-Specification]] can be a boring and even daunting experience. This document tries to address this problem by providing a list of features cross-linked to a number of real-world examples, with links to relevant sections of the format specification. Hopefully this can provide a quick reference to most frequently used features.

## Feature list

* Command line argument
  * reading default parameters from a configuration file
  * mandatary argument, [example], [reference]
* String interpolation
  * `${ }` conflicts with included script.
* Input files
  * Pair input files according to file names
* Execution of workflows
  * Running the same steps for different parameters

## Example 1: Update sidebars of SoS Wiki

[[update_toc.sos]]

This is the SoS script that we use to maintain the sidebars of the SoS Wiki. It basically consists of a Python script and a shell script. The python script parses .md files and generate side bars, and the shell script pushes changes to the wiki.

