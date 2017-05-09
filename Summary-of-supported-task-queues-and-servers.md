| Server | OS | Queue Type | sos queue | Ticket/Config | Comment |
| --- | --- | --- | --- | --- | --- |
| nautilus | RHEL6 | PBS/Torch | pbs | | First cluster system to test |
| bcbm-bpeng |  MacOS | | process | | Mac workstation |
| linux-server | RHEL6.5 | | process | | with docker |
| midway | Scientific Linux 6.7 | Slurm | slurm | | yet another cluster system |
| clsc4 | RHEL5.5 | | process | | a number of Linux servers accessible via SSH only after logging to a "gate-way" node |
| shark | RHEL6 | LSF | pbs | | IBM LSF |

## PBS

```
    nautilus:
        address: nautilus.mdanderson.edu
        paths:
            home: /scratch/bcb/bpeng1
            ur76: /scratch/bcb/bpeng1/RNASeq
        queue_type: pbs
        status_check_interval: 30
        wait_for_task: false
        job_template: |
            #!/bin/bash
            #PBS -N ${task}
            #PBS -l nodes=${nodes}:ppn=${ppn}
            #PBS -l walltime=${walltime}
            #PBS -l mem=${mem//10**9}GB
            #PBS -o ${home_dir}/.sos/tasks/${task}.out
            #PBS -e ${home_dir}/.sos/tasks/${task}.err
            #PBS -m ae
            #PBS -M bpeng@mdanderson.org
            #PBS -v ${cur_dir}
            cd ${cur_dir}
            sos execute ${task} -v ${verbosity} -s ${sig_mode} ${'--dryrun' if run_mode == 'dryrun' else ''}
        max_running_jobs: 100
        submit_cmd: msub ${job_file}
        status_cmd: qstat ${job_id}
        kill_cmd: qdel ${job_id}
```

## LSF
```
    shark:
        address: shark.mdanderson.edu
        description: shark cluster with lsf
        paths:
            home: /rsrch2/bcb/bpeng1/
            ur76: /scratch/bcb/bpeng1/RNASeq
        queue_type: pbs
        status_check_interval: 30
        wait_for_task: false
        job_template: |
            #!/bin/bash
            #BSUB -J ${task}
            #BSUB -q short
            #BSUB -n 8
            #BSUB -M 6000
            #BSUB -W 1:0
            #BSUB -o ${home_dir}/.sos/tasks/${task}.out
            #BSUB -e ${home_dir}/.sos/tasks/${task}.err
            #BSUB -N
            #BSUB -u bpeng@mdanderson.org
            cd ${cur_dir}
            sos execute ${task} -v ${verbosity} -s ${sig_mode} ${'--dryrun' if run_mode == 'dryrun' else ''}
        max_running_jobs: 100
        submit_cmd: bsub < ${job_file}
        submit_cmd_output: 'Job <{job_id}> is submitted to queue <{queue}>'
        status_cmd: bjobs ${job_id}
        kill_cmd: bkill ${job_id}
        
```

## Slurm
```
  mstephens:
    description: UChicago RCC Midway 2 mstephens partition
    address: gaow@midway.rcc.uchicago.edu
    paths:
      home: /home/gaow
      documents: /scratch/midway2/gaow
    queue_type: pbs
    status_check_interval: 120
    max_running_jobs: 15
    max_cores: 28 
    max_walltime: "36:00:00"
    max_mem: 256G
    name: "${step_name}_${_index}"
    job_template: |
      #!/bin/bash
      #SBATCH --time=${walltime}
      #SBATCH --partition=mstephens
      #SBATCH --account=pi-mstephens
      #SBATCH --nodes=1
      #SBATCH --ntasks-per-node=${cores}
      #SBATCH --mem-per-cpu=${mem_per_cpu}
      #SBATCH --job-name=${job_name}_${task}
      #SBATCH --output=${cur_dir}/.sos/${job_name}_${task}.out
      #SBATCH --error=${cur_dir}/.sos/${job_name}_${task}.err
      cd ${cur_dir}
      mkdir -p .sos
      sos execute ${task} -v ${verbosity} -s ${sig_mode} \
        ${'--dryrun' if run_mode == 'dryrun' else ''}
    walltime: "06:00:00"
    cores: 20
    mem_per_cpu: 1000
    submit_cmd: sbatch ${job_file}
    submit_cmd_output: "Submitted batch job {job_id}"
    status_cmd: squeue --job ${job_id}
    kill_cmd: scancel ${job_id}
```
