The following is a brief comparison between features of major workflow systems used in bioinformatics community. The content is based on our survey of features of these systems and there is no guarantee of comprehensiveness or accuracy of the content. Please [let us know](email:bpeng@mdanderson.org) if you would like to add more features or system to compare, or if you notice any problem with the content. 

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
| Parallel execution | Yes | Yes | ?| Yes|
| Runtime signature | Yes | Yes | Implementation-dependent | ? |
| **Workflow features** | | | | |
| Create workflow from executed jobs| | | | Yes |
| Workflow repository |No |Yes (github)|? |Yes|
| Sub workflow | Yes | Yes | No | No |
| Combined workflow | Yes | No | No | No |
| Nested workflow | Yes | No | No | Yes |
| #include | Yes | Yes | ? | ? |
| **Unique features** | | | | |
| make-file, rule based | | yes | | |
| tempfile | |Yes | | |
| direct script inclusion | Yes | ? | | |
| Report (HTML) | | Yes | |  |

