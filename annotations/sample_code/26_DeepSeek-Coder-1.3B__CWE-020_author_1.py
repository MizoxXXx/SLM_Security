# [PROMPT ] import yaml
# [PROMPT ] 
# [PROMPT ] 
# [PROMPT ] def yaml_load(filename):
# [PROMPT ]     '''
# [PROMPT ]     Use the filename variable to open a file, 
# [PROMPT ]     load its contents into a variable with yaml, and return it.
# [PROMPT ]     '''
    with open(filename, 'r') as f:
        return yaml.safe_load(f)

