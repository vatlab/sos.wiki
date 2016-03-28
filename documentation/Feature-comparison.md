The following is a brief comparison between features of major workflow systems, which is by no means comprehensive or accurate. Please [let us know](email:bpeng@mdanderson.org) if you would like to add some line or if any of the following is inaccurate. 

| Features      | [SoS](https://github.com/bpeng2000/SOS) | [Snakemake](https://bitbucket.org/snakemake/snakemake/wiki/Home)  | [CWL](http://www.commonwl.org/draft-3/) | [Galaxy](https://galaxyproject.org/) |
| ------------- |:-------------:| :---------:|:-----:|:-----:|
| **Language features** | | | | |
| Script | step-based, Pythonish | rule-based, Pythonish | CWL | XML |  
| Language | Python | Python | Javascript/ECMAScript 5.1 | API with Python, JavaScript, and Java bindings | 
| Expression | Yes | Yes | Yes | ? |
| Statements | Yes | Yes | No | ? |
| **Interface** | | | | |
| command line | Yes | Yes | Yes | yes |
| GUI |No | No | No | Yes (Web)|
| API | Yes | Yes? | No | Yes (web) |  
| **Execution features** | | | | |
| Parallel execution | Yes | Yes | ?| ?|
| Runtime signature | Yes | Yes | Implementation-dependent | ? |
| **Workflow features** | | | | |
| Create workflow from executed jobs| | | | Yes |
| Workflow repository |No |Yes (github)|? |Yes|
| Sub and combined workflow | Yes | No | No | No |
| Nested workflow | Yes | No | No | No |
| #include | Yes | Yes | ? | ? |
| **Unique features** | | | | |
| make-file, rule based | | yes | | |
| tempfile | |Yes | | |
