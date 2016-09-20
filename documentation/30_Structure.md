## File Structure

A SoS script usually starts with lines

```python
#!/usr/bin/env sos-runner
#fileformat=SOS1.0
```

The first line allows the script to be executed by command `sos-runner` if it is executed as an executable script. The second line tells SoS the format of the script. The `#fileformat` line does not have to be the first or second line but should be in the first comment block. SOS format 1.0 is assumed if no format line is present.



### Global definitions

Python functions, classes, variables can be defined or imported (using Python `import` statement) before any SoS step is defined. These definitions usually contains variables such as version and date of the script, paths to various resources, and utility functions that will be used by later steps. **They will be executed before each step process**. In addition, **variables defined globally are readonly** and change of these variables in later steps will trigger an error.

In addition to user-defined global variables, SoS defines the following variables before any variables are defined

* **`SOS_VERSION`**: version of SoS command.
* **`CONFIG`**: A dictionary of configurations specified by the global sos configuration file (`~/.sos/config.yaml`), local configuration file (`~/.sos/config.yaml`) and command line option `-c config_file`. The configuration files should be in the format of [`YAML`](http://yaml.org/) or its subset format [`JSON`](http://json-schema.org/implementations.html). Inside SoS script you can access these variables via, for example, either `CONFIG['gatk_path']` or `CONFIG.gatk_path`.
* **`run_mode`**: A string indicating the run mode in which the script is executed, can be `inspect`, `prepare` or `run`. Because the script and therefore all Python statements in the script will be executed in all three modes, this variable allows the execution of some statement only in selected modes.


### Command line options

### Optional arguments

Any variable assignment prefixed with `parameter:` can accept values from command  line. The format of such lines are


```
# comment
parameter: var_name = default_value
```

The default value can be number, string, list of string, or expressions that return values of these types. Other types can be used as long as they can be converted to these types from user-provided values. For example

```
# path to tool gatk
parameter: gatk_path = '~/bin/GATK'
```

defines a variable `gatk_path` with default value `'~/bin/GATK'`.

```
# A list of sample names
parameter: sample_names=[]
```

defines a variable `sample_name` with default value `[]`. And

```python
# path to gatk
parameter: gatk_path=CONFIG['gatk_path']
```

uses `gatk_path` from a YAML-based configuration file (specified from command line using option `-c`) as default value. You can set default value for `CONFIG` inside SoS script via:

```python
# path to gatk
parameter: gatk_path=CONFIG.get('gatk_path', '/default/path/to/gatk')
```

so that if configuration files are not supplied the default value `/default/path/to/gatk` will be used.

The default values not only determines the values of variable when they are not specified from command line or configuration files, but also determines the type of input these parameters accept. For example, with the above definitions for command arguments `--gatk_path` and `--sample_names`, you can pass values to these variables from command line,

```bash
sos run myscript.sos --gatk_path /path/to/gatk --sample_names A1 A2 A3
```

A list will be passed to `sample_names` even if only a single value is provided (e.g. `sample_names=['A1']` for `--sample_name A1`).
Attempts to pass more than one values (a list) to `gatk_path` (e.g. `--gatk_path /path1 /path2`) will trigger an error.

Note that bool values can be specified from command line as `yes`, `true`, `t`, `1` (case insensitive) for `True` and `no`, `false`, `f`, `0` for `False`.

### Required arguments

In cases where there is no suitable default values and/or command line arguments are mandatary, you can list the type of arguments (e.g. `int`, `bool`, `str`, `list` of strings) in place of default values. For example, if an integer parameter `cutoff` is required, you can define it as

```python
# cutoff value
parameter: cutoff = int
```

This will force the users to provide an integer to this parameter. You can do the same for lists but SoS assumes that you need a **list of strings**. For example, the following definition

```python
# input bam files
parameter: bam_files = list
```

request a list of strings from command line. SoS will return a list even if only one value is provided.

