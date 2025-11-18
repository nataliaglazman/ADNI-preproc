Node: reg_aladdin (niftyreg)
============================


 Hierarchy : registration.reg_aladdin
 Exec ID : reg_aladdin


Original Inputs
---------------


* aff_direct_flag : <undefined>
* aff_file : <undefined>
* args : <undefined>
* cog_flag : <undefined>
* environ : {'OMP_NUM_THREADS': '1'}
* flo_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2/002_S_0413.nii.gz
* flo_low_val : <undefined>
* flo_up_val : <undefined>
* fmask_file : <undefined>
* gpuid_val : <undefined>
* i_val : <undefined>
* in_aff_file : <undefined>
* ln_val : <undefined>
* lp_val : <undefined>
* maxit_val : <undefined>
* nac_flag : True
* nosym_flag : <undefined>
* omp_core_val : 1
* platform_val : 1
* ref_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/mni/icbm_avg_152_t1_tal_lin.nii
* ref_low_val : <undefined>
* ref_up_val : <undefined>
* res_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2_reg/002_S_0413.nii.gz
* rig_only_flag : True
* rmask_file : <undefined>
* smoo_f_val : <undefined>
* smoo_r_val : <undefined>
* v_val : <undefined>
* verbosity_off_flag : <undefined>


Execution Inputs
----------------


* aff_direct_flag : <undefined>
* aff_file : <undefined>
* args : <undefined>
* cog_flag : <undefined>
* environ : {'OMP_NUM_THREADS': '1'}
* flo_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2/002_S_0413.nii.gz
* flo_low_val : <undefined>
* flo_up_val : <undefined>
* fmask_file : <undefined>
* gpuid_val : <undefined>
* i_val : <undefined>
* in_aff_file : <undefined>
* ln_val : <undefined>
* lp_val : <undefined>
* maxit_val : <undefined>
* nac_flag : True
* nosym_flag : <undefined>
* omp_core_val : 1
* platform_val : 1
* ref_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/mni/icbm_avg_152_t1_tal_lin.nii
* ref_low_val : <undefined>
* ref_up_val : <undefined>
* res_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2_reg/002_S_0413.nii.gz
* rig_only_flag : True
* rmask_file : <undefined>
* smoo_f_val : <undefined>
* smoo_r_val : <undefined>
* v_val : <undefined>
* verbosity_off_flag : <undefined>


Execution Outputs
-----------------


* aff_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/registration/reg_aladdin/002_S_0413_aff.txt
* avg_output : /home/ng24/mri_preproc/ADNI-preproc/ADNI/registration/reg_aladdin/002_S_0413_aff.txt /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2/002_S_0413.nii.gz
* res_file : /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2_reg/002_S_0413.nii.gz


Runtime info
------------


* cmdline : reg_aladin -aff 002_S_0413_aff.txt -flo /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2/002_S_0413.nii.gz -nac -omp 1 -platf 1 -ref /home/ng24/mri_preproc/ADNI-preproc/ADNI/mni/icbm_avg_152_t1_tal_lin.nii -res /home/ng24/mri_preproc/ADNI-preproc/ADNI/t2_reg/002_S_0413.nii.gz -rigOnly
* duration : 4.591198
* hostname : sie114-u-pc
* prev_wd : /home/ng24/mri_preproc/ADNI-preproc
* working_dir : /home/ng24/mri_preproc/ADNI-preproc/ADNI/registration/reg_aladdin


Terminal output
~~~~~~~~~~~~~~~


 


Terminal - standard output
~~~~~~~~~~~~~~~~~~~~~~~~~~


 


Terminal - standard error
~~~~~~~~~~~~~~~~~~~~~~~~~


 


Environment
~~~~~~~~~~~


* BUNDLED_DEBUGPY_PATH : /home/ng24/.vscode/extensions/ms-python.debugpy-2025.14.1-linux-x64/bundled/libs/debugpy
* CHROME_DESKTOP : code.desktop
* COLORTERM : truecolor
* CONDA_DEFAULT_ENV : base
* CONDA_EXE : /home/ng24/miniconda3/bin/conda
* CONDA_PREFIX : /home/ng24/miniconda3
* CONDA_PROMPT_MODIFIER : (base) 
* CONDA_PYTHON_EXE : /home/ng24/miniconda3/bin/python
* CONDA_SHLVL : 1
* DBUS_SESSION_BUS_ADDRESS : unix:path=/run/user/9972/bus
* DESKTOP_SESSION : ubuntu
* DISPLAY : :1
* FSLDIR : /home/ng24/fsl
* FSLMULTIFILEQUIT : TRUE
* FSLOUTPUTTYPE : NIFTI_GZ
* FSLTCLSH : /bin/fsltclsh
* FSLWISH : /bin/fslwish
* FSL_LOAD_NIFTI_EXTENSIONS : 0
* FSL_SKIP_GLOBAL : 0
* GDK_BACKEND : x11
* GDMSESSION : ubuntu
* GIO_LAUNCHED_DESKTOP_FILE : /usr/share/applications/code.desktop
* GIO_LAUNCHED_DESKTOP_FILE_PID : 1236374
* GIT_ASKPASS : /usr/share/code/resources/app/extensions/git/dist/askpass.sh
* GJS_DEBUG_OUTPUT : stderr
* GJS_DEBUG_TOPICS : JS ERROR;JS LOG
* GNOME_DESKTOP_SESSION_ID : this-is-deprecated
* GNOME_SHELL_SESSION_MODE : ubuntu
* GPG_AGENT_INFO : /run/user/9972/gnupg/S.gpg-agent:0:1
* GTK_IM_MODULE : ibus
* GTK_MODULES : gail:atk-bridge
* HOME : /home/ng24
* INVOCATION_ID : 6a7c8da74283407bb73e71f22b398153
* JOURNAL_STREAM : 8:122727
* KMP_DUPLICATE_LIB_OK : True
* KRB5CCNAME : FILE:/tmp/krb5cc_9972_KPuxXW
* LANG : en_GB.UTF-8
* LANGUAGE : en_GB:en
* LESSCLOSE : /usr/bin/lesspipe %s %s
* LESSOPEN : | /usr/bin/lesspipe %s
* LOGNAME : ng24
* LS_COLORS : rs=0:di=01;34:ln=01;36:mh=00:pi=40;33:so=01;35:do=01;35:bd=40;33;01:cd=40;33;01:or=40;31;01:mi=00:su=37;41:sg=30;43:ca=30;41:tw=30;42:ow=34;42:st=37;44:ex=01;32:*.tar=01;31:*.tgz=01;31:*.arc=01;31:*.arj=01;31:*.taz=01;31:*.lha=01;31:*.lz4=01;31:*.lzh=01;31:*.lzma=01;31:*.tlz=01;31:*.txz=01;31:*.tzo=01;31:*.t7z=01;31:*.zip=01;31:*.z=01;31:*.dz=01;31:*.gz=01;31:*.lrz=01;31:*.lz=01;31:*.lzo=01;31:*.xz=01;31:*.zst=01;31:*.tzst=01;31:*.bz2=01;31:*.bz=01;31:*.tbz=01;31:*.tbz2=01;31:*.tz=01;31:*.deb=01;31:*.rpm=01;31:*.jar=01;31:*.war=01;31:*.ear=01;31:*.sar=01;31:*.rar=01;31:*.alz=01;31:*.ace=01;31:*.zoo=01;31:*.cpio=01;31:*.7z=01;31:*.rz=01;31:*.cab=01;31:*.wim=01;31:*.swm=01;31:*.dwm=01;31:*.esd=01;31:*.jpg=01;35:*.jpeg=01;35:*.mjpg=01;35:*.mjpeg=01;35:*.gif=01;35:*.bmp=01;35:*.pbm=01;35:*.pgm=01;35:*.ppm=01;35:*.tga=01;35:*.xbm=01;35:*.xpm=01;35:*.tif=01;35:*.tiff=01;35:*.png=01;35:*.svg=01;35:*.svgz=01;35:*.mng=01;35:*.pcx=01;35:*.mov=01;35:*.mpg=01;35:*.mpeg=01;35:*.m2v=01;35:*.mkv=01;35:*.webm=01;35:*.webp=01;35:*.ogm=01;35:*.mp4=01;35:*.m4v=01;35:*.mp4v=01;35:*.vob=01;35:*.qt=01;35:*.nuv=01;35:*.wmv=01;35:*.asf=01;35:*.rm=01;35:*.rmvb=01;35:*.flc=01;35:*.avi=01;35:*.fli=01;35:*.flv=01;35:*.gl=01;35:*.dl=01;35:*.xcf=01;35:*.xwd=01;35:*.yuv=01;35:*.cgm=01;35:*.emf=01;35:*.ogv=01;35:*.ogx=01;35:*.aac=00;36:*.au=00;36:*.flac=00;36:*.m4a=00;36:*.mid=00;36:*.midi=00;36:*.mka=00;36:*.mp3=00;36:*.mpc=00;36:*.ogg=00;36:*.ra=00;36:*.wav=00;36:*.oga=00;36:*.opus=00;36:*.spx=00;36:*.xspf=00;36:
* MANAGERPID : 7291
* OMP_NUM_THREADS : 1
* ORIGINAL_XDG_CURRENT_DESKTOP : ubuntu:GNOME
* PATH : /home/ng24/fsl/bin:/home/ng24/.local/bin:/home/ng24/miniconda3/bin:/home/ng24/miniconda3/condabin:/home/ng24/.local/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin:/snap/bin:/home/ng24/.vscode/extensions/ms-python.debugpy-2025.14.1-linux-x64/bundled/scripts/noConfigScripts:/home/ng24/.config/Code/User/globalStorage/github.copilot-chat/debugCommand
* PWD : /home/ng24/mri_preproc/ADNI-preproc
* PYDEVD_DISABLE_FILE_VALIDATION : 1
* PYTHONSTARTUP : /home/ng24/.config/Code/User/workspaceStorage/c49e1b733d84635967f3bd696546f747/ms-python.python/pythonrc.py
* PYTHON_BASIC_REPL : 1
* QT_ACCESSIBILITY : 1
* QT_IM_MODULE : ibus
* SESSION_MANAGER : local/sie114-u-pc:@/tmp/.ICE-unix/7646,unix/sie114-u-pc:/tmp/.ICE-unix/7646
* SHELL : /bin/bash
* SHLVL : 1
* SSH_AGENT_LAUNCHER : gnome-keyring
* SSH_AUTH_SOCK : /run/user/9972/keyring/ssh
* SYSTEMD_EXEC_PID : 7669
* TERM : xterm-256color
* TERM_PROGRAM : vscode
* TERM_PROGRAM_VERSION : 1.105.1
* USER : ng24
* USERNAME : ng24
* VSCODE_DEBUGPY_ADAPTER_ENDPOINTS : /home/ng24/.vscode/extensions/ms-python.debugpy-2025.14.1-linux-x64/.noConfigDebugAdapterEndpoints/endpoint-69e9e12a2f8962be.txt
* VSCODE_GIT_ASKPASS_EXTRA_ARGS : 
* VSCODE_GIT_ASKPASS_MAIN : /usr/share/code/resources/app/extensions/git/dist/askpass-main.js
* VSCODE_GIT_ASKPASS_NODE : /usr/share/code/code
* VSCODE_GIT_IPC_HANDLE : /run/user/9972/vscode-git-a7f5574e5d.sock
* VSCODE_PYTHON_AUTOACTIVATE_GUARD : 1
* WINDOWPATH : 2
* XAUTHORITY : /run/user/9972/gdm/Xauthority
* XDG_CONFIG_DIRS : /etc/xdg/xdg-ubuntu:/etc/xdg
* XDG_CURRENT_DESKTOP : Unity
* XDG_DATA_DIRS : /usr/share/ubuntu:/usr/share/gnome:/usr/local/share/:/usr/share/:/var/lib/snapd/desktop
* XDG_MENU_PREFIX : gnome-
* XDG_RUNTIME_DIR : /run/user/9972
* XDG_SESSION_CLASS : user
* XDG_SESSION_DESKTOP : ubuntu
* XDG_SESSION_TYPE : x11
* XMODIFIERS : @im=ibus
* _ : /bin/python3

